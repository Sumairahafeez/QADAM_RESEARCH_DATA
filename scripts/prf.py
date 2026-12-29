"""[NEW] Accuracy, precision, recall and F1 for every method (Task A and Task B) + figure.

Task B (one gold intent per query; the top-1 intent is the prediction):
  Accuracy = share of queries whose top-1 is the gold intent (= R@1);
  Precision / Recall / F1 = macro averages over the gold intents of the cell
  (sklearn, zero_division=0; an empty result counts as a wrong prediction).
Task A (79 human queries, graded relevance, several relevant scenarios per query):
  Accuracy = Hit@1; P@10, R@10, F1@10 = per-query means (the repo's eval_models convention).
Clean = without the 64 English Roman queries and the 13 'none'-gold queries (and noisy copies).

    .venv/Scripts/python -B scripts/prf.py
"""
import csv
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import precision_recall_fscore_support as prfs
import common as C
from manual_audit import ENGLISH

R = C.RESULTS
NONE13 = {r["query_id"] for r in csv.DictReader(open(R / "gemini" / "annotation_items.csv", encoding="utf-8"))
          if r["best_step"] == "none"}
DROP = ENGLISH | NONE13
COLS = {"Accuracy": "#257de0", "Precision": "#f47230", "Recall": "#00b894", "F1": "#f2a600"}

# ---- Task B ----
g = defaultdict(list)
for r in csv.DictReader(open(R / "taskB_per_query.csv", encoding="utf-8")):
    g[(r["setting"], r["cell"], r["method"])].append(r)
B = []
for (s, c, m), rows in g.items():
    for subset in ("all", "clean"):
        rr = [r for r in rows if subset == "all" or (r["base_query_id"] or r["query_id"]) not in DROP]
        yt, yp = [r["gold"] for r in rr], [r["top1"] for r in rr]
        p, rc, f, _ = prfs(yt, yp, labels=sorted(set(yt)), average="macro", zero_division=0)
        rk = [float("inf") if r["rank"] == "inf" else float(r["rank"]) for r in rr]
        mm = C.metrics_from_ranks(rk)
        B.append({"task": "B", "setting": s, "cell": c, "subset": subset, "method": m, "n": len(rr),
                  "Accuracy": sum(a == b for a, b in zip(yt, yp)) / len(rr), "Precision": p,
                  "Recall": rc, "F1": f, "R@5": mm["R@5"], "MRR": mm["MRR"]})

# ---- Task A ----
a = defaultdict(list)
for r in csv.DictReader(open(R / "taskA_per_query.csv", encoding="utf-8")):
    a[r["method"]].append(r)
A = []
for m, rows in a.items():
    P = [float(r["P@10"]) for r in rows]; Rc = [float(r["R@10"]) for r in rows]
    F = [2 * p * q / (p + q) if p + q else 0 for p, q in zip(P, Rc)]
    mean = lambda v: sum(v) / len(v)
    A.append({"task": "A", "setting": "whole scenario", "cell": "79 human queries", "subset": "all",
              "method": m.replace(" [eval_models, top-10]", " [classical]"), "n": len(rows),
              "Accuracy": mean([float(r["Hit@1"]) for r in rows]), "Precision": mean(P),
              "Recall": mean(Rc), "F1": mean(F), "R@5": mean([float(r["Hit@5"]) for r in rows]),
              "MRR": mean([float(r["MRR@10"]) for r in rows])})

ALL = A + B
keys = list(ALL[0])
with open(R / "prf_summary.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
    w.writerows({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in x.items()} for x in ALL)

def table(rows, title, note):
    rows = sorted(rows, key=lambda x: -x["F1"])
    L = [f"### {title}", "", note, "", "| Method | n | Accuracy | Precision | Recall | F1 | MRR |",
         "|---|---:|---:|---:|---:|---:|---:|"]
    best = {k: max(r[k] for r in rows) for k in ("Accuracy", "Precision", "Recall", "F1", "MRR")}
    fm = lambda r, k: f"**{r[k]:.3f}**" if r[k] == best[k] else f"{r[k]:.3f}"
    L += [f"| {r['method']} | {r['n']} | " + " | ".join(fm(r, k) for k in best) + " |" for r in rows]
    return L + [""]

PANELS = [("Task A: 79 human queries (Accuracy = Hit@1; P/R/F1 @10)", A)] + [
    (f"Task B {c} (goal+ex, clean; macro P/R/F1 over intents)",
     [x for x in B if x["setting"] == "goal+ex" and x["subset"] == "clean" and x["cell"] == c])
    for c in ("mixed: roman", "mixed: roman-noisy", "mixed: urdu", "roman->urdu", "urdu->roman")]
L = ["# Accuracy, precision, recall, F1 for all methods", "",
     "Methods marked [classical] are the FYP's classical IR models (`QADAM-BACKEND/scripts/eval_models.py`, "
     "imported unchanged). Task B: the top-1 intent is the prediction; Accuracy = R@1; precision, recall "
     "and F1 are macro averages over gold intents. Task A: Accuracy = Hit@1, P/R/F1 at 10. Best value per "
     "column in bold. Every cell, both settings, all/clean subsets: `results/prf_summary.csv`.", ""]
for t, rows in PANELS:
    L += table(rows, t, "")
(R / "prf_summary.md").write_text("\n".join(L), encoding="utf-8")

# ---- figure: dot plot, 4 metrics per method, one panel per task/cell ----
plt.rcParams.update({"font.size": 8, "axes.edgecolor": "#999999", "xtick.color": "#666666",
                     "ytick.color": "#191919"})
show = [PANELS[0], PANELS[1], PANELS[3], PANELS[4]]
fig, axes = plt.subplots(2, 2, figsize=(13, 13))
for ax, (t, rows) in zip(axes.flat, show):
    rows = sorted(rows, key=lambda x: x["F1"])
    for i, r in enumerate(rows):
        ax.plot([min(r[k] for k in COLS), max(r[k] for k in COLS)], [i, i], color="#e0e0e0", lw=2, zorder=1)
    for k, col in COLS.items():
        ax.scatter([r[k] for r in rows], range(len(rows)), s=36, color=col, label=k, zorder=2,
                   edgecolors="white", linewidths=1)
    ax.set_yticks(range(len(rows)), [r["method"] for r in rows])
    ax.set_xlim(0, 1); ax.grid(axis="x", color="#e6e6e6", lw=0.8); ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.set_title(t.replace(" (", "\n("), fontsize=9, color="#191919", loc="left")
h, l = axes[0, 0].get_legend_handles_labels()
fig.legend(h, l, loc="upper right", frameon=False, ncol=4, bbox_to_anchor=(0.99, 0.995))
fig.suptitle("Accuracy, precision, recall and F1 per method (sorted by F1; in Task B, macro recall ≈ accuracy, so the two dots overlap)", x=0.01, ha="left",
             fontsize=11, color="#191919")
fig.tight_layout(rect=(0, 0, 1, 0.965))
fig.savefig(C.FIGURES / "prf_by_method.png", dpi=160)
print("wrote prf_summary.{md,csv}, figures/prf_by_method.png;", len(A), "Task A methods,",
      len({x['method'] for x in B}), "Task B methods")
