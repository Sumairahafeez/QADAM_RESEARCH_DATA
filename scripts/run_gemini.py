"""[NEW] Task B on the Gemini cross-model query set (gemini/out_prompt1_*.json).

Same 386 intents, same index views, same 9 methods and same code as run_taskB.py (imported).
Only the queries change: 2,316 replies written by Gemini from the ENGLISH goal only
(3 personas x Roman/Urdu per intent). The original Task B queries are re-run in the same
process on the same cells, so the two query sets are compared with identical code.

Personas: P1 casual texter (sloppy spelling), P2 standard spelling, P3 older, phonetic spelling.
So P2 vs P1/P3 is a *natural* (LLM-imitated) spelling-variation split, unlike the rule-noise split.

Outputs (results/gemini/):
  per_query.csv   every query x method x cell: rank, within-scenario rank, top-1
  summary.md      tables: Gemini vs original, per persona, bootstrap
  summary.csv

Usage (from QADAM_RESEARCH_DATA/):
  QADAM_BACKEND=~/Qadam/QADAM-BACKEND .venv/bin/python -B scripts/run_gemini.py
"""

from __future__ import annotations

import csv
import json
import math
import re
import time
from collections import defaultdict

import numpy as np

import common as C
import embed
import run_taskB as TB

OUT = C.RESULTS / "gemini"
GEM = C.RP / "gemini"
SETTINGS = ("goal+ex", "goal")
CELLS = [  # name, view, query script
    ("mixed: roman", "all", "roman"),
    ("mixed: urdu", "all", "urdu"),
    ("roman->roman", "roman", "roman"),
    ("urdu->urdu", "urdu", "urdu"),
    ("roman->urdu", "urdu", "roman"),
    ("urdu->roman", "roman", "urdu"),
]
METHOD_ORDER = [
    "BM25", "BM25F (app)", "Translit+BM25", "Char n-gram TF-IDF",
    "MiniLM-L12 (multilingual)", "mE5-small",
    "Hybrid RRF: BM25F(app)+mE5-small", "Hybrid RRF: Translit+BM25+mE5-small",
    "Hybrid RRF: BM25F(app)+MiniLM",
]


def load_gemini(valid: set[str]):
    qs = []
    n = 0
    for f in sorted(GEM.glob("out_prompt1_*.json")):
        txt = re.sub(r"^```(?:json)?\s*|\s*```$", "", f.read_text(encoding="utf-8").strip())
        for sc in json.loads(txt)["scenarios"]:
            for st in sc["steps"]:
                iid = st["intent_id"]
                if iid not in valid:
                    continue
                for script in ("roman", "urdu"):
                    for p in ("P1", "P2", "P3"):
                        t = (st.get(script, {}).get(p) or "").strip()
                        if t:
                            n += 1
                            qs.append({"query_id": f"G{n:05d}", "text": t, "script": script,
                                       "gold": iid, "scenario": iid.split("::")[0],
                                       "persona": p, "qset": "gemini"})
    return qs


def main():
    _, intents, orig = C.build_task_b()
    idx = {it.intent_id: i for i, it in enumerate(intents)}
    by_scen = defaultdict(list)
    for i, it in enumerate(intents):
        by_scen[it.scenario].append(i)

    gem = load_gemini(set(idx))
    print(f"Gemini queries: {len(gem)}")
    # original queries, standard split, per setting (goal+ex = held-out replies only)
    origq = {s: [{"query_id": q.query_id, "text": q.text, "script": q.script, "gold": q.gold,
                  "scenario": q.scenario, "persona": "-", "qset": "original"}
                 for q in orig if q.setting == s and q.split == "standard"] for s in SETTINGS}
    all_text = sorted({q["text"] for q in gem} | {q["text"] for s in SETTINGS for q in origq[s]})

    rows = []
    for setting in SETTINGS:
        for view in TB.VIEWS:
            t0 = time.perf_counter()
            methods = {k: (fn, True) for k, fn in TB.build_lexical(intents, view, setting).items()}
            for k, fn in TB.build_embedding(intents, view, setting, all_text).items():
                methods[k] = (fn, False)
            methods["Hybrid RRF: BM25F(app)+mE5-small"] = (
                TB.rrf(methods["BM25F (app)"], methods["mE5-small"]), False)
            methods["Hybrid RRF: Translit+BM25+mE5-small"] = (
                TB.rrf(methods["Translit+BM25"], methods["mE5-small"]), False)
            methods["Hybrid RRF: BM25F(app)+MiniLM"] = (
                TB.rrf(methods["BM25F (app)"], methods["MiniLM-L12 (multilingual)"]), False)
            print(f"[{setting} / {view}] built in {time.perf_counter() - t0:.1f}s", flush=True)
            for cell, cview, script in CELLS:
                if cview != view:
                    continue
                qs = [q for q in gem + origq[setting] if q["script"] == script]
                for mname, (fn, posonly) in methods.items():
                    for q in qs:
                        s = fn(q["text"])
                        g = idx[q["gold"]]
                        local = by_scen[q["scenario"]]
                        top1 = int(np.lexsort((np.arange(len(s)), -s))[0])
                        rows.append({
                            "setting": setting, "cell": cell, "qset": q["qset"],
                            "persona": q["persona"], "method": mname,
                            "query_id": q["query_id"], "text": q["text"], "gold": q["gold"],
                            "top1": intents[top1].intent_id if (s[top1] > 0 or not posonly) else "",
                            "rank": C.rank_of(s, g, positive_only=posonly),
                            "rank_within_scenario": C.rank_of(s[local], local.index(g),
                                                              positive_only=posonly),
                        })
                print(f"  {cell:14s} n_gemini={sum(q['qset'] == 'gemini' for q in qs)} "
                      f"n_orig={sum(q['qset'] == 'original' for q in qs)}", flush=True)

    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "per_query.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({**r, "rank": "inf" if r["rank"] == math.inf else int(r["rank"]),
                        "rank_within_scenario": "inf" if r["rank_within_scenario"] == math.inf
                        else int(r["rank_within_scenario"])})
    summarize(rows)


def mets(rs):
    ranks = [r["rank"] for r in rs]
    m = C.metrics_from_ranks(ranks)
    m["W@1"] = sum(r["rank_within_scenario"] <= 1 for r in rs) / max(1, len(rs))
    m["n"] = len(rs)
    return m


def rr(r):
    return 0.0 if r["rank"] == math.inf else 1 / r["rank"]


def summarize(rows):
    g = defaultdict(list)
    for r in rows:
        g[(r["setting"], r["cell"], r["qset"], r["method"])].append(r)
        if r["qset"] == "gemini":
            g[(r["setting"], r["cell"], "gemini-" + r["persona"], r["method"])].append(r)

    csv_rows = []
    for (setting, cell, qset, method), rs in g.items():
        m = mets(rs)
        csv_rows.append({"setting": setting, "cell": cell, "qset": qset, "method": method,
                         "n": m["n"], **{k: round(m[k], 4) for k in ("R@1", "R@5", "R@10", "MRR", "W@1")}})
    with (OUT / "summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(csv_rows[0]))
        w.writeheader()
        w.writerows(csv_rows)

    L = ["# Task B on the Gemini cross-model query set", "",
         "Queries written by Gemini from the English goal only (3 personas x Roman/Urdu per intent, "
         "2,316 total). Same 386 intents, index views and methods as `results/taskB_summary.md`; the "
         "original Task B queries are re-run in the same process for comparison. "
         "W@1 = within-scenario R@1. Generated by `scripts/run_gemini.py`.", ""]

    for setting in SETTINGS:
        L += [f"## Setting `{setting}`", "", "### MRR: Gemini queries vs original queries", "",
              "| Method | " + " | ".join(f"{c} (G / O)" for c, _, _ in CELLS) + " |",
              "|---|" + "---:|" * len(CELLS)]
        for m in METHOD_ORDER:
            cells = []
            for c, _, _ in CELLS:
                a = mets(g[(setting, c, "gemini", m)])["MRR"]
                b = mets(g[(setting, c, "original", m)])["MRR"]
                cells.append(f"{a:.3f} / {b:.3f}")
            L.append(f"| {m} | " + " | ".join(cells) + " |")
        L.append("")
        # best method per cell, both query sets
        L += ["### Ranking of methods per cell (by MRR)", "",
              "| Cell | Gemini: best → worst (top 4) | Original: best → worst (top 4) |", "|---|---|---|"]
        for c, _, _ in CELLS:
            def order(qs):
                return sorted(METHOD_ORDER, key=lambda m: -mets(g[(setting, c, qs, m)])["MRR"])
            fmt = lambda qs: ", ".join(f"{m} {mets(g[(setting, c, qs, m)])['MRR']:.3f}"
                                       for m in order(qs)[:4])
            L.append(f"| {c} | {fmt('gemini')} | {fmt('original')} |")
        L.append("")
        for c, _, script in CELLS:
            n = len(g[(setting, c, "gemini", "BM25")])
            L += [f"### {c}: Gemini queries (n = {n})", "",
                  "| Method | R@1 | R@5 | R@10 | MRR | W@1 | MRR P1 (casual) | MRR P2 (standard) | MRR P3 (phonetic) |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
            best = max(METHOD_ORDER, key=lambda m: mets(g[(setting, c, "gemini", m)])["MRR"])
            for m in METHOD_ORDER:
                x = mets(g[(setting, c, "gemini", m)])
                per = [mets(g[(setting, c, f"gemini-{p}", m)])["MRR"] for p in ("P1", "P2", "P3")]
                name = f"**{m}**" if m == best else m
                L.append(f"| {name} | {x['R@1']:.3f} | {x['R@5']:.3f} | {x['R@10']:.3f} | "
                         f"**{x['MRR']:.3f}** | {x['W@1']:.3f} | " if m == best else
                         f"| {name} | {x['R@1']:.3f} | {x['R@5']:.3f} | {x['R@10']:.3f} | "
                         f"{x['MRR']:.3f} | {x['W@1']:.3f} | ")
                L[-1] += " | ".join(f"{v:.3f}" for v in per) + " |"
            L.append("")

        # bootstrap: each method vs BM25, best vs runner-up, on Gemini queries (MRR)
        L += [f"### Paired bootstrap on Gemini queries, setting `{setting}` (MRR, 1000 resamples, seed 7)", "",
              "| Cell | A | B | A | B | diff | 95% CI | p |", "|---|---|---|---:|---:|---:|---|---:|"]
        for c, _, _ in CELLS:
            def vec(m):
                rs = sorted(g[(setting, c, "gemini", m)], key=lambda r: r["query_id"])
                return [rr(r) for r in rs]
            ranked = sorted(METHOD_ORDER, key=lambda m: -np.mean(vec(m)))
            pairs = [(m, "BM25") for m in METHOD_ORDER if m != "BM25"]
            pairs.append((ranked[0], ranked[1]))
            for a, b in pairs:
                va, vb = vec(a), vec(b)
                d, lo, hi, p = C.paired_bootstrap(va, vb)
                tag = " (best vs runner-up)" if (a, b) == (ranked[0], ranked[1]) else ""
                L.append(f"| {c} | {a}{tag} | {b} | {np.mean(va):.3f} | {np.mean(vb):.3f} | "
                         f"{d:+.3f} | [{lo:+.3f}, {hi:+.3f}] | {p:.3f} |")
        L.append("")
    (OUT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("wrote", OUT / "summary.md")


if __name__ == "__main__":
    main()
