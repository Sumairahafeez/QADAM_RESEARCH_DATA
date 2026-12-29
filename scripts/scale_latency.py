"""
Per-reply CPU latency of the frozen language-routed fusion and simpler systems.

Each reply is processed once, one at a time (batch size 1), against the full index of the chosen
scenario set. Every stage (language detection, each query encoding, each retriever, each rank
fusion, the active-scenario filter) is timed; a system's latency is the sum of the stages it
needs, run one after another. Index building and model loading are excluded. Gold ranks are
checked against <tag>_per_query.csv, so the timed code is the evaluated code.

    .venv/Scripts/python -B scripts/scale_latency.py --scenario-dir scenarios_228 --tag s228
Writes results/scale/<tag>_latency.{csv,md}
"""

from __future__ import annotations

import argparse
import csv
import json
import platform
import random
import time

import numpy as np

import common as C
import embed
import eval_3lang as E
import run_taskB as TB

BUDGET_MS = 3000
ME5, MINI = "mE5-small", "MiniLM-L12 (multilingual)"
H = "Hybrid RRF: "
HYB = {H + "BM25F(app)+mE5-small": ("BM25F (app)", ME5),
       H + "Translit+BM25+mE5-small": ("Translit+BM25", ME5),
       H + "BM25F(app)+MiniLM": ("BM25F (app)", MINI)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenario-dir", default="scenarios_228")
    ap.add_argument("--tag", default="s228")
    ap.add_argument("--n", type=int, default=250, help="replies per language")
    a = ap.parse_args(argv)
    cfg = json.loads((E.OUT / "fusion_config.json").read_text(encoding="utf-8"))
    _, intents, queries = E.build(C.RP / a.scenario_dir)
    n = len(intents)
    pos = {it.intent_id: i for i, it in enumerate(intents)}
    local = {}
    for i, it in enumerate(intents):
        local.setdefault(it.scenario, []).append(i)

    app = C.ScenarioIndex([TB.fake_scenario(it, "all", "goal+ex", False) for it in intents])
    docs = [" ".join(TB.passages(it, "all", "goal+ex")) for it in intents]
    tl, cng = C.BM25([C.skeleton_terms(d) for d in docs]), E.SparseCharNgram(docs)
    lex = {"BM25F (app)": TB.app_ranker(app, pos, n),
           "Translit+BM25": lambda t: tl.scores(C.skeleton_terms(t)),
           "Char n-gram TF-IDF": cng.scores}
    owners, ptexts = [], []
    for i, it in enumerate(intents):
        for p in TB.passages(it, "all", "goal+ex"):
            owners.append(i)
            ptexts.append(p)
    starts = np.flatnonzero(np.r_[True, np.diff(owners) != 0])
    P = {m: embed.encode(m, ptexts, "p") for m in (ME5, MINI)}
    for m in P:
        for _ in range(5):  # warm-up
            embed.model(m).encode([embed.MODELS[m]["q"] + "salam"], normalize_embeddings=True)

    def dense(m, text):
        v = embed.model(m).encode([embed.MODELS[m]["q"] + text], normalize_embeddings=True,
                                  show_progress_bar=False, convert_to_numpy=True)[0]
        return np.maximum.reduceat(P[m] @ v, starts)

    def fuse(parts):
        f = np.zeros(n)
        for r in parts:
            f += np.where(np.isinf(r), 0.0, 1.0 / (TB.RRF_K + r))
        return TB.ranks_desc(f, True)

    members = lambda name: name.removeprefix("RRF: ").split(" + ")
    systems = {"Language-routed fusion": None, "Three-way fusion": members(cfg["best_fusion"]),
               "BM25F+mE5-small": [H + "BM25F(app)+mE5-small"], "mE5-small": [ME5], "BM25F (app)": ["BM25F (app)"]}
    stored = {"Language-routed fusion": E_NAME, "BM25F+mE5-small": H + "BM25F(app)+mE5-small", "mE5-small": ME5}
    ref = {}
    with (E.OUT / f"{a.tag}_per_query.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ref[r["method"], r["query_id"]] = float(r["rank_within"])

    rng = random.Random(7)
    sample = []
    for lang, _ in E.LANGS:
        qs = [q for q in queries if q.script == lang]
        sample += rng.sample(qs, min(a.n, len(qs)))
    rng.shuffle(sample)

    rows, checked, bad = [], 0, 0
    for q in sample:
        cost, rank = {}, {}

        def get(name):  # rank vector of a retriever and the set of timed stages it needs
            if name in HYB:
                need = set().union(*(get(p) for p in HYB[name])) | {name}
                if name not in rank:
                    t = time.perf_counter()
                    rank[name] = fuse([rank[p] for p in HYB[name]])
                    cost[name] = time.perf_counter() - t
                return need
            if name not in rank:
                t = time.perf_counter()
                s = lex[name](q.text) if name in lex else dense(name, q.text)
                rank[name] = TB.ranks_desc(s, name in lex)
                cost[name] = time.perf_counter() - t
            return {name}

        for sname, parts in systems.items():
            extra = 0.0
            if parts is None:
                t = time.perf_counter()
                lang = E.detect_lang(q.text)
                extra = time.perf_counter() - t
                parts = members(cfg["route"][lang])
            need = set().union(*(get(p) for p in parts))
            t = time.perf_counter()
            r = fuse([rank[p] for p in parts]) if len(parts) > 1 else rank[parts[0]]
            loc = r[local[q.scenario]]
            loc.argmin()
            extra += time.perf_counter() - t
            if sname in stored:
                g = r[pos[q.gold]]
                checked += 1
                bad += (np.inf if np.isinf(g) else 1 + (loc < g).sum()) != ref[stored[sname], q.query_id]
            rows.append((sname, q.script, q.query_id, 1000 * (extra + sum(cost[k] for k in need))))
    print(f"rank check: {checked - bad}/{checked} equal to {a.tag}_per_query.csv")
    assert bad == 0

    with (E.OUT / f"{a.tag}_latency.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["system", "language", "query_id", "ms"])
        w.writerows([(*r[:3], round(r[3], 3)) for r in rows])
    import torch
    L = [f"# Per-reply latency, {a.tag} ({len(local)} scenarios, {n} intents)", "",
         f"CPU only ({platform.processor()}, {torch.get_num_threads()} torch threads, Python "
         f"{platform.python_version()}); one reply at a time; index build and model loading excluded; "
         f"stages run one after another. {checked} gold ranks checked against the evaluation: all equal.", "",
         "| System | Language | n | Median ms | p95 ms | Max ms | p95 as share of 3 s budget |",
         "|---|---|---:|---:|---:|---:|---:|"]
    for s in systems:
        for lang in [l for l, _ in E.LANGS] + ["All"]:
            v = np.array([r[3] for r in rows if r[0] == s and lang in (r[1], "All")])
            p95 = np.percentile(v, 95)
            L.append(f"| {s} | {lang} | {len(v)} | {np.median(v):.1f} | {p95:.1f} | {v.max():.1f} | {p95 / BUDGET_MS:.1%} |")
    (E.OUT / f"{a.tag}_latency.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


E_NAME = "MERGED: language-routed fusion"
if __name__ == "__main__":
    main()
