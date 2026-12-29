"""
Task A: scenario search on the repo's own test collection (79 team-written queries,
graded relevance, evaluation/search_queries.yaml), the only human-written queries in
the repo.

1. Reproduction check: re-runs the repo's scripts/eval_search.py and scripts/eval_models.py
   ranking code (imported, unchanged) and compares with the committed numbers in
   evaluation/search_results.md and evaluation/model_comparison.md.
2. Per-query metrics for the repo's rankers + the NEW methods (Translit+BM25, char n-gram,
   multilingual embeddings, RRF hybrids), broken down by query type (en, ru, ur, typo,
   prefix, vocab), with paired bootstrap against the app's Field BM25.

Metrics (relevant = grade >= 1): Hit@1, Hit@5 (at least one relevant scenario in the top k;
this is "Recall@k" in the single-gold sense), MRR@10, R@10 (share of all relevant found,
as in the repo), nDCG@10 (graded, as in the repo). MRR is cut at 10 because the repo's
eval_models rankers return top-10 lists only.

    .venv/Scripts/python scripts/run_taskA.py [--no-embed]
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import statistics
import time
from collections import defaultdict

import numpy as np
import yaml

import common as C
import scripts.eval_models as EM  # backend repo module (imported read-only)
import scripts.eval_search as ES  # backend repo module (imported read-only)

FORMS = ("en", "roman_ur", "ur")


def parse_md_table(path, first_col="System"):
    rows, head = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            if rows and not line.startswith("|"):
                break
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells[0] in (first_col, "Model"):
            head = cells
            continue
        if head:
            # positional: model_comparison.md repeats the header "MAP" (whole / dialogue)
            rows[cells[0]] = {**dict(zip(head[1:], cells[1:])), "_cells": cells}
    return rows


def reproduce(scen, queries) -> str:
    out = ["# Task A reproduction check", "",
           "Re-running the repo's own ranking code (imported unchanged, via an in-memory "
           "YAML loader in place of the pydantic one) against the committed result files.", ""]
    committed = parse_md_table(C.BACKEND / "evaluation" / "search_results.md")
    out += ["## evaluation/search_results.md (Models table)", "",
            "| System | Metric | Committed | Recomputed | |diff| |", "|---|---|---:|---:|---:|"]
    worst = 0.0
    for name, ranker in ES.systems(scen)["Models"].items():
        m = ES.evaluate(ranker, queries)
        for k, v in m.items():
            c = float(committed[name][k])
            worst = max(worst, abs(round(v, 3) - c))
            out.append(f"| {name} | {k} | {c:.3f} | {v:.3f} | {abs(round(v, 3) - c):.3f} |")
    committed2 = parse_md_table(C.BACKEND / "evaluation" / "model_comparison.md", "Model")
    c = EM.Corpus(scen, dict(EM.FIELD_WEIGHTS))
    c.full = C.ScenarioIndex(scen, weights=dict(EM.FIELD_WEIGHTS))
    out += ["", "## evaluation/model_comparison.md (whole scenario: F1@10, MAP)", "",
            "| Model | Metric | Committed | Recomputed | |diff| |", "|---|---|---:|---:|---:|"]
    for name, ranker in EM.models(c).items():
        m = EM.score(ranker, queries)
        row = committed2.get(name, {})
        for k, col in (("F1@10", 3), ("MAP", 4)):  # whole-scenario columns
            cv = row["_cells"][col] if row else None
            if m[k] is None or cv in (None, "does not rank"):
                out.append(f"| {name} | {k} | {cv} | {m[k]} | n/a |")
                continue
            d = abs(round(m[k], 3) - float(cv))
            worst = max(worst, d)
            out.append(f"| {name} | {k} | {float(cv):.3f} | {m[k]:.3f} | {d:.3f} |")
    out += ["", f"**Largest absolute difference: {worst:.3f}** "
            "(0.000 = the committed numbers are reproduced exactly at 3 decimals).", ""]
    return "\n".join(out), worst


# ── Rankers returning ranked id lists ─────────────────────────────────────────
def scenario_texts(s):
    """Text passages of a scenario for the NEW methods, per form."""
    out = []
    for f in FORMS:
        out += [s.title.get(f, ""), s.summary.get(f, "")]
        for st in s.steps:
            out.append(st.goal.get(f, ""))
            out.append(st.example_reply.get(f, ""))
            out += [r.get(f, "") for r in st.suggested_replies]
    return [t for t in out if t and t.strip()]


def full_text(ix, sid):
    return " ".join(" ".join(v for v in p.text.values() if v) for p in ix.passages[sid]
                    if p.kind != "keywords")


def from_scores(ids, s, positive_only):
    order = np.lexsort((np.arange(len(s)), -s))
    return [ids[i] for i in order if (s[i] > 0 or not positive_only)]


def build_rankers(scen, use_embed):
    ids = [s.id for s in scen]
    rk = {}
    for name, r in ES.systems(scen)["Models"].items():
        rk[name] = r
    c = EM.Corpus(scen, dict(EM.FIELD_WEIGHTS))
    c.full = C.ScenarioIndex(scen, weights=dict(EM.FIELD_WEIGHTS))
    for name, r in EM.models(c).items():
        if name in ("Field BM25 (app)", "Boolean (AND)"):
            continue  # duplicate of the above / unranked set
        rk[f"{name} [eval_models, top-10]"] = (lambda r: lambda q: r(q) or [])(r)
    ix = C.ScenarioIndex(scen)
    docs = [full_text(ix, sid) for sid in ids]
    kw = {sid: " ".join(k for st in s.steps for k in st.success_keywords) for sid, s in zip(ids, scen)}
    docs = [f"{d} {kw[sid]}" for d, sid in zip(docs, ids)]
    tl = C.BM25([C.skeleton_terms(d) for d in docs])
    cng = C.CharNgram(docs)
    scorers = {
        "Translit+BM25": (lambda q: tl.scores(C.skeleton_terms(q)), True),
        "Char n-gram TF-IDF": (cng.scores, True),
    }
    if use_embed:
        import embed

        owners, ptexts = [], []
        for i, s in enumerate(scen):
            for t in scenario_texts(s):
                owners.append(i)
                ptexts.append(t)
        owners = np.array(owners)
        starts = np.flatnonzero(np.r_[True, owners[1:] != owners[:-1]])
        qtexts = None
        for name in embed.MODELS:
            P = embed.encode(name, ptexts, "p")
            cache = {}

            def score(q, P=P, name=name, cache=cache):
                if q not in cache:
                    cache[q] = embed.encode(name, [q], "q")[0]
                return np.maximum.reduceat(P @ cache[q], starts)

            scorers[name] = (score, False)

    for name, (fn, pos) in scorers.items():
        rk[name] = (lambda fn, pos: lambda q: from_scores(ids, fn(q), pos))(fn, pos)

    def rrf(a, b):
        def r(q):
            tot = defaultdict(float)
            for lst in (rk[a](q), rk[b](q)):
                for i, d in enumerate(lst, 1):
                    tot[d] += 1 / (60 + i)
            return [d for d, _ in sorted(tot.items(), key=lambda x: (-x[1], ids.index(x[0])))]

        return r

    if use_embed:
        rk["Hybrid RRF: FieldBM25(app)+mE5-small"] = rrf("Field BM25 (app)", "mE5-small")
        rk["Hybrid RRF: Translit+BM25+mE5-small"] = rrf("Translit+BM25", "mE5-small")
        rk["Hybrid RRF: FieldBM25(app)+MiniLM"] = rrf("Field BM25 (app)", "MiniLM-L12 (multilingual)")
    return rk


def per_query(ranked, rel):
    relevant = {d for d, g in rel.items() if g > 0}
    first = next((i for i, d in enumerate(ranked, 1) if d in relevant), math.inf)
    return {
        "first_rel_rank": first,
        "Hit@1": float(first <= 1),
        "Hit@5": float(first <= 5),
        "MRR@10": 1 / first if first <= 10 else 0.0,
        "R@10": ES.recall_at(ranked, rel, 10),
        "P@10": len(set(ranked[:10]) & relevant) / 10,
        "nDCG@10": ES.ndcg_at(ranked, rel, 10),
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-embed", action="store_true")
    args = ap.parse_args(argv)
    import embed

    use_embed = (not args.no_embed) and embed.available()
    queries = yaml.safe_load(C.QUERY_FILE.read_text(encoding="utf-8"))["queries"]
    scen = list(C.load_dir(C.SCENARIO_DIR).values())
    C.RESULTS.mkdir(exist_ok=True)

    text, worst = reproduce(scen, queries)
    (C.RESULTS / "taskA_reproduction_check.md").write_text(text, encoding="utf-8")
    print(f"reproduction: max |diff| = {worst:.3f}")

    rankers = build_rankers(scen, use_embed)
    rows = []
    for name, r in rankers.items():
        for qi, q in enumerate(queries):
            t0 = time.perf_counter()
            ranked = r(q["q"])
            ms = (time.perf_counter() - t0) * 1000
            m = per_query(ranked, q["rel"])
            rows.append({"method": name, "query_id": f"A{qi + 1:03d}", "query": q["q"],
                         "type": q["type"], "top1": ranked[0] if ranked else "",
                         **m, "ms": round(ms, 4)})
    path = C.RESULTS / "taskA_per_query.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for row in rows:
            w.writerow({**row, "first_rel_rank": "inf" if row["first_rel_rank"] == math.inf
                        else int(row["first_rel_rank"])})
    print("wrote", path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
