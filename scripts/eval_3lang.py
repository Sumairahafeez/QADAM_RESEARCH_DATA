"""
Three-language model selection: all 25 retrieval methods × {English, Roman Urdu, Urdu} queries.

Benchmark (same construction as Task B, primary "goal+ex" setting):
  intent   = one scenario step; its document = the step goal + ONE exemplar reply,
             indexed in all three forms (en + roman_ur + ur), as the app indexes scenarios
  query    = every OTHER distinct reply of that step (held out), issued separately in
             English, Roman Urdu and Urdu script; gold = the step it was written for
  filtered = Roman Urdu replies that are actually English (detect_form / equal to en) are
             dropped from the Roman set (automatic rule, so it works for any scenario set)

Metrics (single relevant intent per query, K = --k, default 5):
  Accuracy = top-1 correct;  P@K = hits in top K / K;  R@K = gold in top K;
  MRR = mean 1/rank;  nDCG@K = 1/log2(1+rank) if rank <= K else 0

Usage (from research_paper/):
  .venv/Scripts/python -B scripts/eval_3lang.py --tag s113
  .venv/Scripts/python -B scripts/eval_3lang.py --scenario-dir scenarios_300 --tag s300
Writes results/scale/<tag>_metrics.csv, <tag>_best.md, <tag>_per_query.csv
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import re
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

import common as C
import run_taskB as TB

LANGS = (("English", "en"), ("Roman Urdu", "roman_ur"), ("Urdu", "ur"))
OUT = C.RESULTS / "scale"


class SparseCharNgram(C.CharNgram):
    """Same weighting and cosine as common.CharNgram, stored as a sparse matrix so that
    ~3,500 intents × ~60k n-grams fits in memory (the dense version needs ~1.7 GB)."""

    def __init__(self, docs, n_min=3, n_max=5):
        from collections import Counter
        from scipy import sparse

        self.n_min, self.n_max = n_min, n_max
        grams = [self._grams(d) for d in docs]
        self.df = Counter(g for gs in grams for g in set(gs))
        self.N = len(docs)
        self.vocab = {g: i for i, g in enumerate(self.df)}
        self.idf = np.array([math.log((1 + self.N) / (1 + self.df[g])) + 1 for g in self.vocab])
        rows, cols, vals = [], [], []
        for r, gs in enumerate(grams):
            j, v = self._sparse_vec(gs)
            rows += [r] * len(j)
            cols += j
            vals += v
        self.M = sparse.csr_matrix((vals, (rows, cols)), shape=(self.N, len(self.vocab)))

    def _sparse_vec(self, grams):
        from collections import Counter
        j, v = [], []
        for g, c in Counter(grams).items():
            k = self.vocab.get(g)
            if k is not None:
                j.append(k)
                v.append((1 + math.log(c)) * self.idf[k])
        nrm = math.sqrt(sum(x * x for x in v))
        return j, ([x / nrm for x in v] if nrm else v)

    def scores(self, text):
        j, v = self._sparse_vec(self._grams(text))
        if not j:
            return np.zeros(self.N)
        return np.asarray(self.M[:, j] @ np.asarray(v)).ravel()


C.CharNgram = SparseCharNgram  # run_taskB.build_lexical picks this up


def build(scen_dir: Path):
    scen = C.load_dir(scen_dir)
    intents, queries = [], []
    qn = 0
    for sid, s in scen.items():
        for i, st in enumerate(s.steps):
            iid = f"{sid}::{st.id}"
            exemplar = st.suggested_replies[0] if st.suggested_replies else st.example_reply
            intents.append(C.Intent(iid, sid, st.id, i, dict(st.goal), dict(exemplar), ""))
            ex_key = tuple(exemplar.get(f, "") for f in ("roman_ur", "ur", "en"))
            for r in C._distinct_replies(st):
                if tuple(r.get(f, "") for f in ("roman_ur", "ur", "en")) == ex_key:
                    continue  # the exemplar is in the document: not a query
                for lang, form in LANGS:
                    text = (r.get(form) or "").strip()
                    if not text:
                        continue
                    if form == "roman_ur" and (C.detect_form(text) == "en" or
                                               text.casefold() == (r.get("en") or "").strip().casefold()):
                        continue
                    qn += 1
                    queries.append(C.Query(f"Q{qn:06d}", text, lang, iid, sid, "", "standard", "goal+ex"))
    return scen, intents, queries


def extra_lexical(intents):
    """The two Task A-only models, applied to intents: the app's TF-IDF cosine and
    Field BM25 without prefix/typo expansion (backend scripts/eval_search.py, unchanged)."""
    import scripts.eval_search as ES
    n = len(intents)
    pos = {it.intent_id: i for i, it in enumerate(intents)}
    fakes = [TB.fake_scenario(it, "all", "goal+ex", False) for it in intents]
    tfidf = ES.tfidf_cosine(C.ScenarioIndex(fakes, prefix=False, fuzzy=False))
    nopt = C.ScenarioIndex(fakes, prefix=False, fuzzy=False)

    def from_list(fn):
        def score(text):
            s = np.zeros(n)
            for i, d in enumerate(fn(text) or []):
                s[pos[getattr(d, "scenario_id", d)]] = n + 1 - i
            return s
        return score

    return {"TF-IDF cosine": from_list(tfidf),
            "Field BM25 (no prefix/typo) [classical]": TB.app_ranker(nopt, pos, n)}


def methods_for(intents, queries, use_embed):
    m = {k: (fn, True) for k, fn in TB.build_lexical(intents, "all", "goal+ex").items()}
    m.update({k: (fn, True) for k, fn in extra_lexical(intents).items()})
    if use_embed:
        qtexts = sorted({q.text for q in queries})
        m.update({k: (fn, False) for k, fn in TB.build_embedding(intents, "all", "goal+ex", qtexts).items()})
        m["Hybrid RRF: BM25F(app)+mE5-small"] = (TB.rrf(m["BM25F (app)"], m["mE5-small"]), False)
        m["Hybrid RRF: Translit+BM25+mE5-small"] = (TB.rrf(m["Translit+BM25"], m["mE5-small"]), False)
        m["Hybrid RRF: BM25F(app)+MiniLM"] = (TB.rrf(m["BM25F (app)"], m["MiniLM-L12 (multilingual)"]), False)
    return m


def metrics(ranks, k):
    r = np.asarray(ranks, float)
    n = len(r) or 1
    hit = r <= k
    return {
        "Accuracy": float((r == 1).sum() / n),
        f"P@{k}": float(hit.sum() / n / k),
        f"R@{k}": float(hit.sum() / n),
        "MRR": float(np.where(np.isinf(r), 0, 1 / r).sum() / n),
        f"nDCG@{k}": float(np.where(hit, 1 / np.log2(1 + np.where(hit, r, 1)), 0).sum() / n),
    }



# ── Duplicate-intent merging (model-independent rules) ────────────────────────
_CLOSE = re.compile(r"\b(bye|goodbye|close|closing|end|finish|leave|farewell|thank|thanks)\b|"
                    r"(^|_)(close|bye|goodbye|end|finish|leave|thank)", re.I)
_STOP = set("the a an to your you and of for with in on at about politely please".split())


def canonical(scen, intents):
    """Union-find over intents; two intents in DIFFERENT scenarios are merged when
      R1  they have the same step id AND their goals start with the same verb
          (e.g. close_conversation in 53 scenarios; ask_price 'Ask..' but not 'Tell the price'), or
      R2  their English goals are identical after lower-casing, dropping punctuation,
          stop words and character-role words ("Thank the boss/neighbour and say goodbye"), or
      R3  both are the LAST step of their scenario and the step id or goal is a closing act
          (the generator's prompt makes the last step "the participant closing politely").
    Returns (cluster index per intent, rows describing each merged cluster)."""
    roles = {w for s in scen.values() for w in re.findall(r"[a-z]+", s.character.role.lower())}
    parent = list(range(len(intents)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i, j):
        parent[find(i)] = find(j)

    last = {}
    for i, it in enumerate(intents):
        last[it.scenario] = max(last.get(it.scenario, -1), it.step_index)
    keys = defaultdict(list)
    for i, it in enumerate(intents):
        verb = (re.findall(r"[a-z]+", it.goal.get("en", "").lower()) or [""])[0]
        keys[("id", it.step_id, verb)].append(i)
        g = " ".join(w for w in re.findall(r"[a-z]+", it.goal.get("en", "").lower())
                     if w not in _STOP and w not in roles)
        keys[("goal", g)].append(i)
        if it.step_index == last[it.scenario] and (_CLOSE.search(it.step_id) or
                                                   _CLOSE.search(it.goal.get("en", ""))):
            keys[("closing",)].append(i)
    for members in keys.values():
        for j in members[1:]:
            union(members[0], j)
    roots = [find(i) for i in range(len(intents))]
    rid = {r: k for k, r in enumerate(dict.fromkeys(roots))}
    cl = np.array([rid[r] for r in roots])
    groups = defaultdict(list)
    for i, c in enumerate(cl):
        groups[c].append(i)
    rows = [{"cluster": c, "size": len(m),
             "scenarios": len({intents[i].scenario for i in m}),
             "example_goals": " | ".join(dict.fromkeys(intents[i].goal["en"] for i in m))[:400]}
            for c, m in groups.items() if len(m) > 1]
    rows.sort(key=lambda r: -r["size"])
    return cl, rows


# ── Rank matrices: every system is a (queries × intents) int16 matrix, 0 = not retrieved
def rank_matrix(fn, posonly, queries, nd):
    M = np.zeros((len(queries), nd), np.int16)
    for i, q in enumerate(queries):
        r = TB.ranks_desc(fn(q.text), posonly)
        M[i] = np.where(np.isinf(r), 0, r)
    return M


def rrf_matrix(mats, k=TB.RRF_K, chunk=1000):
    """Full ranking under reciprocal-rank fusion (same formula and tie rule as run_taskB.rrf:
    score desc, then intent index; a doc no member retrieves gets score 0 = not retrieved)."""
    nq, nd = mats[0].shape
    out = np.zeros((nq, nd), np.int16)
    for s in range(0, nq, chunk):
        e = min(s + chunk, nq)
        F = np.zeros((e - s, nd))
        for M in mats:
            blk = M[s:e].astype(np.float64)
            F += np.where(blk > 0, 1.0 / (k + blk), 0.0)
        order = np.argsort(-F, axis=1, kind="stable")
        R = np.empty_like(order)
        np.put_along_axis(R, order, np.arange(1, nd + 1)[None, :].repeat(e - s, 0), axis=1)
        out[s:e] = np.where(F > 0, R, 0)
    return out


class Views:
    """Turn a rank matrix into gold ranks for the three evaluation views."""

    def __init__(self, gold, cl, intents, queries):
        self.gold = gold
        self.perm = np.argsort(cl, kind="stable")
        scl = cl[self.perm]
        self.starts = np.flatnonzero(np.r_[True, scl[1:] != scl[:-1]])
        self.gold_cl = np.searchsorted(scl[self.starts], cl[gold])
        by_scen = defaultdict(list)
        for i, it in enumerate(intents):
            by_scen[it.scenario].append(i)
        self.members = [np.array(by_scen[q.scenario]) for q in queries]

    def __call__(self, M, chunk=1000):
        nq = len(self.gold)
        big = np.iinfo(np.int32).max
        raw = M[np.arange(nq), self.gold].astype(float)
        raw[raw == 0] = np.inf
        merged = np.empty(nq)
        for s in range(0, nq, chunk):
            e = min(s + chunk, nq)
            rr = M[s:e].astype(np.int32)
            rr[rr == 0] = big
            best = np.minimum.reduceat(rr[:, self.perm], self.starts, axis=1)
            gb = best[np.arange(e - s), self.gold_cl[s:e]]
            merged[s:e] = np.where(gb == big, np.inf, 1 + (best < gb[:, None]).sum(1))
        within = np.empty(nq)
        for i in range(nq):
            r = M[i, self.members[i]].astype(np.int32)
            r[r == 0] = big
            g = M[i, self.gold[i]]
            within[i] = np.inf if g == 0 else 1 + (r < g).sum()
        return {"merged": merged, "within": within, "raw": raw}


POOL_TOP = 6  # models kept after pruning (plus each language's best, if not among them)
VIEW_COLS = {  # view -> metrics reported
    "merged": ["Accuracy", "P@{k}", "R@{k}", "MRR", "nDCG@{k}"],
    "within": ["Accuracy", "MRR"],
    "raw": ["Accuracy", "MRR"],
}
VIEW_LABEL = {"merged": "Global (merged intents)", "within": "Within-scenario", "raw": "Global (raw intents)"}


def table(systems, lang_of, k):
    rows = []
    for name, views in systems.items():
        row = {"method": name}
        for v, cols in VIEW_COLS.items():
            for lang, _ in LANGS:
                m = metrics(views[v][lang_of == lang], k)
                for c in cols:
                    c = c.format(k=k)
                    row[f"{v} | {lang} | {c}"] = m[c]
        for v in VIEW_COLS:
            row[f"{v} | mean MRR"] = float(np.mean([row[f"{v} | {l} | MRR"] for l, _ in LANGS]))
        row["merged | min MRR"] = float(np.min([row[f"merged | {l} | MRR"] for l, _ in LANGS]))
        rows.append(row)
    return sorted(rows, key=lambda r: -r["merged | mean MRR"])


def detect_lang(text):
    """Router input: script check, then the app's own detector for Latin text."""
    if any("\u0600" <= ch <= "\u06ff" for ch in text):
        return "Urdu"
    return "English" if C.detect_form(text) == "en" else "Roman Urdu"


def short(name):
    return (name.replace("Hybrid RRF: ", "").replace(" [classical]", "")
            .replace("MiniLM-L12 (multilingual)", "MiniLM").replace("Field BM25 (no prefix/typo)", "FieldBM25"))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenario-dir", default=str(C.SCENARIO_DIR))
    ap.add_argument("--tag", default="s113")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--no-embed", action="store_true")
    ap.add_argument("--fusion", choices=["none", "search", "apply"], default="none",
                    help="search: prune + pick fusions on this set (saves fusion_config.json); "
                         "apply: run only the saved pool + merged systems")
    args = ap.parse_args(argv)
    import embed

    sdir = Path(args.scenario_dir)
    if not sdir.is_absolute():
        sdir = C.RP / sdir
    scen, intents, queries = build(sdir)
    idx = {it.intent_id: i for i, it in enumerate(intents)}
    counts = {lang: sum(q.script == lang for q in queries) for lang, _ in LANGS}
    cl, clusters = canonical(scen, intents)
    n_canon = len(set(cl.tolist()))
    print(f"{len(scen)} scenarios, {len(intents)} intents -> {n_canon} canonical intents, "
          f"queries {counts}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / f"{args.tag}_merged_intents.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["cluster", "size", "scenarios", "example_goals"])
        w.writeheader()
        w.writerows(clusters)

    cfg_path = OUT / "fusion_config.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8")) if args.fusion == "apply" else None
    t0 = time.perf_counter()
    meths = methods_for(intents, queries, (not args.no_embed) and embed.available())
    print(f"indexes built in {time.perf_counter() - t0:.1f}s; {len(meths)} methods", flush=True)
    keep = set(cfg["pool"]) if cfg else set(meths)

    nd = len(intents)
    gold = np.array([idx[q.gold] for q in queries])
    view = Views(gold, cl, intents, queries)
    R = {}
    for mname, (fn, posonly) in meths.items():
        if mname not in keep:
            continue
        t1 = time.perf_counter()
        R[mname] = rank_matrix(fn, posonly, queries, nd)
        print(f"  {mname:42s} {time.perf_counter() - t1:7.1f}s", flush=True)
    del meths

    lang_of = np.array([q.script for q in queries])
    k = args.k
    systems = {m: view(M) for m, M in R.items()}
    rows = table(systems, lang_of, k)

    if args.fusion == "search":
        pool = [r["method"] for r in rows[:POOL_TOP]]
        for lang, _ in LANGS:
            b = max(rows, key=lambda r: r[f"merged | {lang} | MRR"])["method"]
            if b not in pool:
                pool.append(b)
        dropped = [r["method"] for r in rows if r["method"] not in pool]
        print(f"pool ({len(pool)}): {pool}\ndropped ({len(dropped)})", flush=True)
        fus = {}
        for size in (2, 3, 4):
            for combo in itertools.combinations(pool, size):
                fus["RRF: " + " + ".join(combo)] = view(rrf_matrix([R[m] for m in combo]))
        frows = table(fus, lang_of, k)
        crow = table({**{m: systems[m] for m in pool}, **fus}, lang_of, k)
        route = {lang: max(crow, key=lambda r: r[f"merged | {lang} | MRR"])["method"]
                 for lang, _ in LANGS}
        cfg = {"selected_on": args.tag, "criterion": "MRR over merged intents",
               "pool": pool, "dropped": dropped, "best_fusion": frows[0]["method"], "route": route}
        cfg_path.write_text(json.dumps(cfg, indent=1, ensure_ascii=False), encoding="utf-8")
        with (OUT / f"{args.tag}_fusion_search.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(frows[0]))
            w.writeheader()
            w.writerows(frows)

    merged_names = []
    if cfg:
        def matrix(name):
            if name in R:
                return R[name]
            return rrf_matrix([R[m] for m in name.removeprefix("RRF: ").split(" + ")])

        name_f = "MERGED: best fusion (" + short(cfg["best_fusion"].removeprefix("RRF: ")) + ")"
        systems[name_f] = view(matrix(cfg["best_fusion"]))
        det = np.array([detect_lang(q.text) for q in queries])
        routed = np.zeros((len(queries), nd), np.int16)
        for lang, _ in LANGS:
            sel = det == lang
            routed[sel] = matrix(cfg["route"][lang])[sel]
        name_r = "MERGED: language-routed fusion"
        systems[name_r] = view(routed)
        merged_names = [name_r, name_f]
        if args.fusion == "apply":
            systems = {m: v for m, v in systems.items() if m in cfg["pool"] or m in merged_names}
        rows = table(systems, lang_of, k)
        print(f"router language-detection accuracy: {(det == lang_of).mean():.3f}", flush=True)

    with (OUT / f"{args.tag}_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in r.items()})
    with (OUT / f"{args.tag}_per_query.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["method", "language", "query_id", "gold", "rank_raw", "rank_merged", "rank_within"])
        for m, v in systems.items():
            for i, q in enumerate(queries):
                w.writerow([m, q.script, q.query_id, q.gold] +
                           ["inf" if math.isinf(v[x][i]) else int(v[x][i]) for x in ("raw", "merged", "within")])

    # ── short report ──
    mc = [c.format(k=k) for c in VIEW_COLS["merged"]]
    L = [f"# {args.tag}: {len(scen)} scenarios, {len(intents)} intents ({n_canon} after merging duplicates)",
         "", "Queries: " + ", ".join(f"{l} {counts[l]}" for l, _ in LANGS) + f". K = {k}.", ""]
    if cfg:
        L += [f"Pool and fusions selected on `{cfg['selected_on']}`"
              + (" (this set)." if cfg["selected_on"] == args.tag else "; applied here unchanged."), "",
              "Route: " + "; ".join(f"{l} -> {short(cfg['route'][l].removeprefix('RRF: '))}"
                                    for l, _ in LANGS), ""]
    L += ["Pools: *Global* columns rank all merged intents of the set; *Within-scenario* ranks only the active scenario's steps.", "",
          "| System | Language | Global Acc | " + " | ".join("Global " + c for c in mc[1:]) + " | Within-scenario Acc | Raw global Acc |",
          "|---|---|---:|" + "---:|" * (len(mc) - 1) + "---:|---:|"]
    show = merged_names + [r["method"] for r in rows if r["method"] not in merged_names][:3]
    rowd = {r["method"]: r for r in rows}
    for name in show:
        r = rowd[name]
        for lang, _ in LANGS:
            L.append(f"| {short(name)} | {lang} | " + " | ".join(f"{r[f'merged | {lang} | {c}']:.3f}" for c in mc)
                     + f" | {r[f'within | {lang} | Accuracy']:.3f} | {r[f'raw | {lang} | Accuracy']:.3f} |")
    (OUT / f"{args.tag}_best.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
