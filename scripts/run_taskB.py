"""
Task B: cross-script INTENT retrieval (derived benchmark; computed here, not in the repo).

  intent  = one scenario step (386 in 113 scenarios); canonical text = the step goal
  query   = a participant reply written for that step (scenario YAML suggested_replies /
            example_reply), in Roman Urdu or Urdu script
  task    = rank all 386 intents for the query; the gold intent is the step it was written for

Two document settings:
  goal+ex : intent document = goal + ONE exemplar reply (the first suggested reply);
            queries = the OTHER replies of that step (held out, so no query is in its doc)
            -> the primary setting ("one-shot intent library")
  goal    : intent document = goal only; queries = every distinct reply

Index "views" (which language forms of the intent documents are indexed):
  all   = en + roman_ur + ur (what the app does), roman = roman_ur only, urdu = ur only
Cells: mixed index (all) per query script; within-script (roman->roman, urdu->urdu);
cross-script (roman->urdu, urdu->roman); each Roman cell also with a rule-based noisy
spelling split (common.perturb, seed 13, 50% of words).

Usage (from research_paper/):
    .venv/Scripts/python scripts/run_taskB.py            # everything (embeddings if installed)
    .venv/Scripts/python scripts/run_taskB.py --no-embed # lexical methods only
"""

from __future__ import annotations

import argparse
import csv
import math
import platform
import statistics
import time
from collections import defaultdict

import numpy as np

import common as C
from common import NS

VIEWS = {"all": ("en", "roman_ur", "ur"), "roman": ("roman_ur",), "urdu": ("ur",)}
CELLS = [  # name, view, query script, split, condition
    ("mixed: roman", "all", "roman", "standard", "mixed-index"),
    ("mixed: urdu", "all", "urdu", "standard", "mixed-index"),
    ("mixed: roman-noisy", "all", "roman", "noisy", "mixed-index"),
    ("roman->roman", "roman", "roman", "standard", "within-script"),
    ("urdu->urdu", "urdu", "urdu", "standard", "within-script"),
    ("roman->urdu", "urdu", "roman", "standard", "cross-script"),
    ("urdu->roman", "roman", "urdu", "standard", "cross-script"),
    ("roman-noisy->roman", "roman", "roman", "noisy", "within-script"),
    ("roman-noisy->urdu", "urdu", "roman", "noisy", "cross-script"),
]
LEXICAL_POSITIVE_ONLY = True
RRF_K = 60


# ── Document construction ─────────────────────────────────────────────────────
def passages(it: C.Intent, view: str, setting: str) -> list[str]:
    out = [it.goal.get(f, "") for f in VIEWS[view]]
    if setting == "goal+ex":
        out += [it.exemplar.get(f, "") for f in VIEWS[view]]
    out = [p for p in out if p and p.strip()]
    return out or [""]


def fake_scenario(it: C.Intent, view: str, setting: str, single_field: bool) -> NS:
    forms = VIEWS[view]
    goal = {f: it.goal.get(f, "") for f in forms}
    ex = {f: it.exemplar.get(f, "") for f in forms} if setting == "goal+ex" else {}
    if single_field and ex:
        goal = {f: f"{goal[f]} {ex[f]}".strip() for f in forms}
        ex = {}
    step = NS(goal=goal, example_reply=ex, hint={}, suggested_replies=[], entry_line=None,
              fallback_line={}, success_keywords=[])
    return NS(id=it.intent_id, title={}, summary={}, character=NS(role="", tone=""),
              opening_line={}, closing_line={}, steps=[step])


# ── Rankers: text -> score vector over intents ────────────────────────────────
def app_ranker(ix: C.ScenarioIndex, pos: dict[str, int], n: int):
    def score(text: str) -> np.ndarray:
        s = np.zeros(n)
        for h in ix.search(text) or []:
            s[pos[h.scenario_id]] = h.score
        return s

    return score


def classical(intents, view, setting, pos, n):
    """[NEW] the FYP's classical IR models (backend scripts/eval_models.py, imported unchanged),
    over intent documents (goal -> goals field, exemplar -> replies field). K is raised so every
    model returns its full ranking, not the top 10. The two Field BM25 entries duplicate
    BM25F (app) / BM25 above and are skipped."""
    import scripts.eval_models as EM
    EM.K = 10 ** 9
    c = EM.Corpus([fake_scenario(it, view, setting, False) for it in intents],
                  {"goals": EM.FIELD_WEIGHTS["goals"], "replies": EM.FIELD_WEIGHTS["replies"]})

    def wrap(r):
        def score(text):
            s = np.zeros(n)
            for i, d in enumerate(r(text) or []):
                s[pos[d]] = n + 1 - i
            return s
        return score
    return {f"{k} [classical]": wrap(r) for k, r in EM.models(c).items()
            if not k.startswith("Field BM25")}


def build_lexical(intents, view, setting):
    n = len(intents)
    pos = {it.intent_id: i for i, it in enumerate(intents)}
    plain = C.ScenarioIndex([fake_scenario(it, view, setting, True) for it in intents],
                            weights={"goals": 1.0}, prefix=False, fuzzy=False)
    app = C.ScenarioIndex([fake_scenario(it, view, setting, False) for it in intents])
    docs = [" ".join(passages(it, view, setting)) for it in intents]
    tl = C.BM25([C.skeleton_terms(d) for d in docs])
    cng = C.CharNgram(docs)
    out = classical(intents, view, setting, pos, n)
    return {**out,
        "BM25": app_ranker(plain, pos, n),
        "BM25F (app)": app_ranker(app, pos, n),
        "Translit+BM25": lambda t: tl.scores(C.skeleton_terms(t)),
        "Char n-gram TF-IDF": cng.scores,
    }


def build_embedding(intents, view, setting, queries_text: list[str]):
    import embed

    rankers = {}
    owners, ptexts = [], []
    for i, it in enumerate(intents):
        for p in passages(it, view, setting):
            owners.append(i)
            ptexts.append(p)
    owners = np.array(owners)
    starts = np.flatnonzero(np.r_[True, owners[1:] != owners[:-1]])
    for name in embed.MODELS:
        P = embed.encode(name, ptexts, "p")
        Q = embed.encode(name, queries_text, "q")
        qrow = {t: i for i, t in enumerate(queries_text)}

        def score(text, P=P, Q=Q, qrow=qrow):
            sims = P @ Q[qrow[text]]
            return np.maximum.reduceat(sims, starts)  # max over the intent's passages

        rankers[name] = score
    return rankers


def ranks_desc(s: np.ndarray, positive_only: bool) -> np.ndarray:
    """rank (1-based) of every doc; docs with s<=0 get inf when positive_only."""
    order = np.lexsort((np.arange(len(s)), -s))
    r = np.empty(len(s))
    r[order] = np.arange(1, len(s) + 1)
    if positive_only:
        r[s <= 0] = np.inf
    return r


def rrf(*parts):
    def score(text):
        total = None
        for fn, positive_only in parts:
            r = ranks_desc(fn(text), positive_only)
            contrib = np.where(np.isinf(r), 0.0, 1.0 / (RRF_K + r))
            total = contrib if total is None else total + contrib
        return total

    return score


# ── Main loop ─────────────────────────────────────────────────────────────────
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-embed", action="store_true")
    args = ap.parse_args(argv)

    import embed

    use_embed = (not args.no_embed) and embed.available()
    scen, intents, queries = C.build_task_b()
    queries += C.add_noisy(queries)
    idx = {it.intent_id: i for i, it in enumerate(intents)}
    by_scen = defaultdict(list)
    for i, it in enumerate(intents):
        by_scen[it.scenario].append(i)
    all_qtext = sorted({q.text for q in queries})

    C.RESULTS.mkdir(exist_ok=True)
    rows = []
    for setting in ("goal+ex", "goal"):
        for view in VIEWS:
            t0 = time.perf_counter()
            # value = (score function, positive_only): lexical methods only "retrieve" score > 0
            methods = {k: (fn, True) for k, fn in build_lexical(intents, view, setting).items()}
            if use_embed:
                methods.update({k: (fn, False) for k, fn in
                                build_embedding(intents, view, setting, all_qtext).items()})
                methods["Hybrid RRF: BM25F(app)+mE5-small"] = (
                    rrf(methods["BM25F (app)"], methods["mE5-small"]), False)
                methods["Hybrid RRF: Translit+BM25+mE5-small"] = (
                    rrf(methods["Translit+BM25"], methods["mE5-small"]), False)
                methods["Hybrid RRF: BM25F(app)+MiniLM"] = (
                    rrf(methods["BM25F (app)"], methods["MiniLM-L12 (multilingual)"]), False)
            print(f"[{setting} / {view}] indexes built in {time.perf_counter() - t0:.1f}s", flush=True)
            for cell, cview, script, split, cond in CELLS:
                if cview != view:
                    continue
                qs = [q for q in queries if q.setting == setting and q.script == script
                      and q.split == split]
                for mname, (fn, posonly) in methods.items():
                    t1 = time.perf_counter()
                    for q in qs:
                        ts = time.perf_counter()
                        s = fn(q.text)
                        ms = (time.perf_counter() - ts) * 1000
                        g = idx[q.gold]
                        r = C.rank_of(s, g, positive_only=posonly)
                        local = by_scen[q.scenario]
                        rw = C.rank_of(s[local], local.index(g), positive_only=posonly)
                        top1 = int(np.lexsort((np.arange(len(s)), -s))[0])
                        top1_id = intents[top1].intent_id if (s[top1] > 0 or not posonly) else ""
                        rows.append({
                            "setting": setting, "cell": cell, "condition": cond, "view": view,
                            "script": script, "split": split, "method": mname,
                            "query_id": q.query_id, "base_query_id": q.base_query_id,
                            "gold": q.gold, "top1": top1_id,
                            "rank": r, "rank_within_scenario": rw,
                            "roman_is_english": int(q.roman_is_english), "source": q.source,
                            "ms": round(ms, 4),
                        })
                    print(f"  {cell:22s} {mname:38s} n={len(qs):4d} "
                          f"{time.perf_counter() - t1:6.1f}s", flush=True)

    out = C.RESULTS / "taskB_per_query.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({**r, "rank": "inf" if r["rank"] == math.inf else int(r["rank"]),
                        "rank_within_scenario": "inf" if r["rank_within_scenario"] == math.inf
                        else int(r["rank_within_scenario"])})
    print("wrote", out)

    if use_embed:  # single-query encode latency (batch size 1), CPU
        lat = {}
        sample = [q.text for q in queries if q.setting == "goal+ex" and q.split == "standard"][:50]
        for name in embed.MODELS:
            v = embed.single_query_latency_ms(name, sample, n=50)
            lat[name] = (statistics.median(v), statistics.fmean(v))
        with (C.RESULTS / "taskB_embed_encode_latency.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["model", "median_ms", "mean_ms", "n", "cpu", "python"])
            for k, (md, mn) in lat.items():
                w.writerow([k, round(md, 3), round(mn, 3), 50, platform.processor(),
                            platform.python_version()])
        with (C.RESULTS / "embedding_models.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["name", "hf_id", "revision", "dim", "max_seq_length"])
            for k in embed.MODELS:
                i = embed.model_info(k)
                w.writerow([k, i["hf_id"], i["revision"], i["dim"], i["max_seq_length"]])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
