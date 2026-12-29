"""
Paired, scenario-clustered bootstrap for the frozen language-routed fusion.

Reads results/scale/<tag>_per_query.csv (written by eval_3lang.py --fusion apply); no routing
rule or parameter is fitted here. Whole scenarios are resampled with replacement, so the replies
of one scenario stay together. Every comparison is on the same replies.

    .venv/Scripts/python -B scripts/scale_significance.py --tag new115
Writes results/scale/<tag>_significance.{csv,md}
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "results" / "scale"
ROUTED = "MERGED: language-routed fusion"
LANGS = ("English", "Roman Urdu", "Urdu")
VIEWS = {"within": "rank_within", "global-merged": "rank_merged"}
METRICS = {"Acc@1": lambda r: (r == 1).astype(float),
           "R@5": lambda r: (r <= 5).astype(float),
           "MRR": lambda r: np.where(np.isinf(r), 0.0, 1.0 / r)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="new115")
    ap.add_argument("--resamples", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args(argv)

    data = defaultdict(dict)  # (method, language) -> query_id -> row
    with (OUT / f"{a.tag}_per_query.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            data[r["method"], r["language"]][r["query_id"]] = r
    methods = sorted({m for m, _ in data} - {ROUTED})

    rows = []
    for lang in LANGS:
        base = data[ROUTED, lang]
        qids = sorted(base)
        scen = np.array([base[q]["gold"].split("::")[0] for q in qids])
        names, inv = np.unique(scen, return_inverse=True)
        size = np.bincount(inv).astype(float)
        rng = np.random.default_rng(a.seed)
        W = rng.multinomial(len(names), np.full(len(names), 1 / len(names)), size=a.resamples)
        denom = W @ size
        for m in methods:
            assert set(data[m, lang]) == set(qids), f"{m}/{lang}: not the same replies"
            for view, col in VIEWS.items():
                x = np.array([float(base[q][col]) for q in qids])
                y = np.array([float(data[m, lang][q][col]) for q in qids])
                for metric, fn in METRICS.items():
                    fx, fy = fn(x), fn(y)
                    d = fx - fy
                    bx = (W @ np.bincount(inv, fx)) / denom
                    bd = (W @ np.bincount(inv, d)) / denom
                    p = min(1.0, 2 * min((1 + (bd <= 0).sum()), (1 + (bd >= 0).sum())) / (a.resamples + 1))
                    rows.append({
                        "language": lang, "view": view, "metric": metric, "comparator": m,
                        "scenarios": len(names), "replies": len(qids),
                        "routed": fx.mean(), "routed_lo": np.percentile(bx, 2.5),
                        "routed_hi": np.percentile(bx, 97.5), "other": fy.mean(),
                        "diff": d.mean(), "diff_lo": np.percentile(bd, 2.5),
                        "diff_hi": np.percentile(bd, 97.5), "p": p,
                        "only_routed_right": int((d > 0).sum()), "only_other_right": int((d < 0).sum())})

    with (OUT / f"{a.tag}_significance.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: round(float(v), 6) if isinstance(v, float) else v for k, v in r.items()})

    L = [f"# Routed fusion vs each simpler system, same replies ({a.tag})", "",
         f"Paired bootstrap over scenarios, {a.resamples:,} resamples, seed {a.seed}. "
         "Difference = routed - other. p is two-sided and not corrected for multiple comparisons.", ""]
    for view in VIEWS:
        for metric in ("Acc@1", "MRR"):
            L += [f"## {view}, {metric}", "",
                  "| Language | Compared with | Routed [95% CI] | Other | Difference [95% CI] | p | Better / worse replies |",
                  "|---|---|---:|---:|---:|---:|---:|"]
            for r in rows:
                if r["view"] == view and r["metric"] == metric:
                    L.append(f"| {r['language']} | {r['comparator']} | {r['routed']:.3f} "
                             f"[{r['routed_lo']:.3f}, {r['routed_hi']:.3f}] | {r['other']:.3f} | {r['diff']:+.3f} "
                             f"[{r['diff_lo']:+.3f}, {r['diff_hi']:+.3f}] | {r['p']:.4f} | "
                             f"{r['only_routed_right']} / {r['only_other_right']} |")
            L.append("")
    (OUT / f"{a.tag}_significance.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
