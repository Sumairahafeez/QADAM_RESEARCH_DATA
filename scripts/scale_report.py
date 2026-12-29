"""Combine results/scale/<tag>_metrics.csv for every phase into results/scale/SCALE_REPORT.md.

    python scale_report.py s113 s300 s1000
"""

import csv
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results" / "scale"
LANGS = ("English", "Roman Urdu", "Urdu")


def load(tag):
    with (OUT / f"{tag}_metrics.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    head = (OUT / f"{tag}_best.md").read_text(encoding="utf-8").splitlines()[:3]
    return rows, head


def main(tags):
    L = ["# Model selection at three scales (English, Roman Urdu, Urdu)", "",
         "All 25 methods; trilingual intent index (step goal + 1 exemplar reply, en+roman_ur+ur); "
         "held-out replies as queries; one gold intent per query. "
         "Accuracy = top-1; P@5, R@5, MRR, nDCG@5. "
         "Best single model = highest mean MRR over the three languages.", ""]
    for tag in tags:
        if not (OUT / f"{tag}_metrics.csv").exists():
            continue
        rows, head = load(tag)
        k = [c for c in rows[0] if c.startswith("English P@")][0].split("@")[1]
        cols = ["Accuracy", f"P@{k}", f"R@{k}", "MRR", f"nDCG@{k}"]
        best = rows[0]
        L += [f"## {head[0].lstrip('# ')}", "", head[2], "",
              f"**Best single model: {best['method']}**", "",
              "| Language | " + " | ".join(cols) + " |", "|---|" + "---:|" * len(cols)]
        for lang in LANGS:
            L.append(f"| {lang} | " + " | ".join(f"{float(best[f'{lang} {c}']):.3f}" for c in cols) + " |")
        L += ["", "Best per language:", "",
              "| Language | Model | " + " | ".join(cols) + " |", "|---|---|" + "---:|" * len(cols)]
        for lang in LANGS:
            b = max(rows, key=lambda r: float(r[f"{lang} MRR"]))
            L.append(f"| {lang} | {b['method']} | "
                     + " | ".join(f"{float(b[f'{lang} {c}']):.3f}" for c in cols) + " |")
        L += ["", "Runners-up (MRR):", "", "| Model | English | Roman Urdu | Urdu | Mean | Worst language |",
              "|---|---:|---:|---:|---:|---:|"]
        for r in rows[:5]:
            L.append(f"| {r['method']} | " + " | ".join(f"{float(r[f'{l} MRR']):.3f}" for l in LANGS)
                     + f" | {float(r['mean MRR']):.3f} | {float(r['min MRR']):.3f} |")
        L.append("")
    (OUT / "SCALE_REPORT.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1:] or ["s113", "s300", "s1000"])
