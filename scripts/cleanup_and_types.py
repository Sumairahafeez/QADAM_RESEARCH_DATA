"""[NEW] Clean-up + intent types (no API calls; local mE5 only).

1. Drops the 64 manually confirmed English Roman queries (manual_audit.ENGLISH) and the 13
   queries whose gold step Gemini judged 'none' (no step of the scenario fits; all gpt-oss-20b),
   plus their noisy versions; re-reports Task B goal+ex with paired bootstrap vs BM25F (app).
2. Checks the remaining gpt-oss-20b queries for suspect gold labels: flag = gold is not the
   within-scenario top-1 for BOTH BM25F (app) and mE5-small. The flag is validated on the 200
   Gemini-annotated queries before it is applied to the rest.
3. Groups the 386 steps into 40 intent types (Ward clustering of mE5 goal vectors) and reports
   accuracy per type.

    .venv/Scripts/python -B scripts/cleanup_and_types.py
"""
import csv, math
from collections import Counter, defaultdict
import numpy as np
from sklearn.cluster import AgglomerativeClustering
import common as C
import embed as E
from manual_audit import ENGLISH

R = C.RESULTS
ANN = list(csv.DictReader(open(R / "gemini" / "annotation_items.csv", encoding="utf-8")))
NONE13 = {r["query_id"] for r in ANN if r["best_step"] == "none"}
DROP = ENGLISH | NONE13
METHODS = ["BM25", "BM25F (app)", "Char n-gram TF-IDF", "Translit+BM25", "mE5-small",
           "MiniLM-L12 (multilingual)", "Hybrid RRF: BM25F(app)+mE5-small",
           "Hybrid RRF: Translit+BM25+mE5-small"]
CELLS = ["mixed: roman", "mixed: roman-noisy", "mixed: urdu", "roman->urdu", "urdu->roman"]
rk = lambda x: math.inf if x == "inf" else float(x)

ALL = list(csv.DictReader(open(R / "taskB_per_query.csv", encoding="utf-8")))
rows = [r for r in ALL if r["setting"] == "goal+ex"]
byg = defaultdict(dict)  # goal-only setting: every reply incl. exemplars is a query
for r in ALL:
    if r["setting"] == "goal" and r["method"] in ("BM25F (app)", "mE5-small"):
        byg[(r["cell"], r["method"])][r["query_id"]] = r
base = lambda r: r["base_query_id"] or r["query_id"]
by = defaultdict(dict)  # (cell, method) -> qid -> row
for r in rows:
    by[(r["cell"], r["method"])][r["query_id"]] = r

# ---------- 1. clean re-report ----------
L = ["# Task B (goal+ex) after clean-up", "",
     f"Removed: {len(ENGLISH)} English Roman queries (manual audit) + {len(NONE13)} queries whose "
     "gold step fits no step of the scenario (Gemini 'none', all gpt-oss-20b), and their noisy "
     "versions. Paired bootstrap (1000, seed 7) of MRR vs BM25F (app); * = p < 0.05.", "",
     "| Cell | Method | n (full→clean) | R@1 | R@5 | MRR full | MRR clean | Δ vs BM25F | p |",
     "|---|---|---|---:|---:|---:|---:|---:|---:|"]
csvout = []
for cell in CELLS:
    ref = by[(cell, "BM25F (app)")]
    keep = sorted(q for q, r in ref.items() if base(r) not in DROP)
    rr = lambda q, m: 1 / rk(by[(cell, m)][q]["rank"]) if rk(by[(cell, m)][q]["rank"]) != math.inf else 0.0
    for m in METHODS:
        d = by[(cell, m)]
        full = C.metrics_from_ranks([rk(x["rank"]) for x in d.values()])
        cl = C.metrics_from_ranks([rk(d[q]["rank"]) for q in keep])
        diff, lo, hi, p = C.paired_bootstrap([rr(q, m) for q in keep], [rr(q, "BM25F (app)") for q in keep])
        sig = "*" if p < 0.05 and m != "BM25F (app)" else ""
        L.append(f"| {cell} | {m} | {len(d)}→{len(keep)} | {cl['R@1']:.3f} | {cl['R@5']:.3f} | "
                 f"{full['MRR']:.3f} | **{cl['MRR']:.3f}** | {diff:+.3f}{sig} | {p:.3f} |")
        csvout.append([cell, m, len(d), len(keep), f"{cl['R@1']:.4f}", f"{cl['R@5']:.4f}",
                       f"{full['MRR']:.4f}", f"{cl['MRR']:.4f}", f"{diff:.4f}", f"{lo:.4f}", f"{hi:.4f}", f"{p:.4f}"])
(R / "taskB_clean_summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(R / "taskB_clean_summary.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["cell", "method", "n_full", "n_clean", "R@1", "R@5", "MRR_full", "MRR_clean",
                "dMRR_vs_BM25F", "ci_lo", "ci_hi", "p"])
    w.writerows(csvout)

# ---------- 2. suspect-label check on gpt-oss-20b ----------
def suspect(q, cell):
    a, b = byg[(cell, "BM25F (app)")].get(q), byg[(cell, "mE5-small")].get(q)
    return a is not None and rk(a["rank_within_scenario"]) > 1 and rk(b["rank_within_scenario"]) > 1

cellof = {"roman": "mixed: roman", "urdu": "mixed: urdu"}
val = Counter()
for r in ANN:
    if r["query_id"] in ENGLISH:
        continue
    bad = r["agree"] == "0"
    val[(bad, suspect(r["query_id"], cellof[r["script"]]))] += 1
tp, fn, fp, tn = val[(True, True)], val[(True, False)], val[(False, True)], val[(False, False)]
annotated = {r["query_id"] for r in ANN}
src = Counter(); flag = Counter(); scen = defaultdict(lambda: [0, 0]); listing = []
for cell in ("mixed: roman", "mixed: urdu"):
    for q, r in byg[(cell, "BM25F (app)")].items():
        if q in DROP:
            continue
        s = suspect(q, cell)
        src[r["source"]] += 1; flag[r["source"]] += s
        if "gpt-oss-20b" in r["source"]:
            sc = r["gold"].split("::")[0]
            scen[sc][0] += 1; scen[sc][1] += s
            if s and q not in annotated:
                listing.append([q, cell.split(": ")[1], r["gold"], byg[(cell, "mE5-small")][q]["top1"], r["top1"]])
text = {r["query_id"]: r["text"] for r in csv.DictReader(open(C.DATA / "queries.csv", encoding="utf-8"))}
with open(R / "gpt20b_suspect_labels.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["query_id", "script", "text", "gold", "top1_mE5", "top1_BM25F"])
    w.writerows([[a, b, text[a], c, d, e] for a, b, c, d, e in listing])
L = ["# gpt-oss-20b label check", "",
     "Flag = the gold step is not ranked first *within its own scenario* by both BM25F (app) and "
     "mE5-small (goal-only setting, so exemplars are included; mixed index, standard spelling). It is a screening rule, not a label.", "",
     "## Validation on the 200 Gemini-annotated queries (English removed)", "",
     f"Gemini disagrees with gold: {tp + fn}; flagged {tp} (recall {tp / max(1, tp + fn):.2f}). "
     f"Gemini agrees: {fp + tn}; flagged {fp} (false-alarm rate {fp / max(1, fp + tn):.2f}). "
     f"Precision {tp / max(1, tp + fp):.2f}.", "",
     "## Flag rate by source (all clean queries)", "", "| Source | n | flagged | rate |", "|---|---:|---:|---:|"]
L += [f"| {s} | {src[s]} | {flag[s]} | {flag[s] / src[s]:.3f} |" for s in sorted(src)]
L += ["", f"## gpt-oss-20b scenarios ({len(scen)}), by flag rate", "",
      "| Scenario | queries | flagged | rate |", "|---|---:|---:|---:|"]
L += [f"| {s} | {n} | {k} | {k / n:.2f} |" for s, (n, k) in sorted(scen.items(), key=lambda x: -x[1][1] / x[1][0])]
L += ["", f"{len(listing)} flagged gpt-oss-20b queries outside the Gemini sample are listed in "
      "`results/gpt20b_suspect_labels.csv`. They are NOT removed from the clean set.", "",
      "**Conclusion:** the screening rule is too weak to clean labels (see validation above); it also "
      "flags gpt-oss-20b no more often than gpt-oss-120b. A real check of the other gpt-oss-20b "
      "queries needs a second annotator (human, or the Gemini pass in `scripts/run_gemini.py`, which "
      "is an API call and was not run here)."]
(R / "gpt20b_label_check.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------- 3. intent types ----------
intents = list(csv.DictReader(open(C.DATA / "intents.csv", encoding="utf-8")))
X = E.encode("mE5-small", [i["canonical_en"] for i in intents], "p")
lab = AgglomerativeClustering(n_clusters=40, linkage="ward").fit_predict(X)
groups = defaultdict(list)
for i, l in zip(intents, lab):
    groups[l].append(i)
name = {}
for l, g in groups.items():
    top = Counter(i["step_id"] for i in g).most_common(1)[0][0]
    name[l] = f"T{l:02d}_{top}"
tmap = {i["intent_id"]: name[l] for i, l in zip(intents, lab)}
with open(R / "intent_types.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["intent_id", "type", "step_id", "canonical_en"])
    for i in sorted(intents, key=lambda i: tmap[i["intent_id"]]):
        w.writerow([i["intent_id"], tmap[i["intent_id"]], i["step_id"], i["canonical_en"]])
TM = ["BM25F (app)", "Char n-gram TF-IDF", "mE5-small", "Hybrid RRF: BM25F(app)+mE5-small"]
acc = defaultdict(lambda: defaultdict(list))  # type -> key -> [0/1]
for cell in ("mixed: roman", "mixed: urdu"):
    for m in TM:
        for q, r in by[(cell, m)].items():
            if base(r) in DROP:
                continue
            t = tmap[r["gold"]]
            acc[t][(m, "intent")].append(r["rank"] == "1")
            acc[t][(m, "type")].append(r["top1"] in tmap and tmap[r["top1"]] == t)
            acc[t][(m, cell)].append(r["rank"] == "1")
mean = lambda v: sum(v) / len(v) if v else float("nan")
L = ["# Task B accuracy by intent type (goal+ex, mixed index, Roman + Urdu standard, clean)", "",
     "40 types = Ward clustering of mE5-small vectors of the 386 English step goals "
     "(`results/intent_types.csv`); a type is named after its most common step id. "
     "Intent R@1 = exact step at rank 1; Type acc = top-1 step is of the gold type.", "",
     "| Type | steps | queries | BM25F R@1 | Char R@1 | mE5 R@1 | BM25F+mE5 R@1 | BM25F+mE5 R@1 roman / urdu | BM25F+mE5 type acc | example goal |",
     "|---|---:|---:|---:|---:|---:|---:|---|---:|---|"]
H = "Hybrid RRF: BM25F(app)+mE5-small"
for l in sorted(groups, key=lambda l: -len(acc[name[l]][(H, "intent")])):
    t, a = name[l], acc[name[l]]
    L.append(f"| {t} | {len(groups[l])} | {len(a[(H, 'intent')])} | "
             + " | ".join(f"{mean(a[(m, 'intent')]):.2f}" for m in TM)
             + f" | {mean(a[(H, 'mixed: roman')]):.2f} / {mean(a[(H, 'mixed: urdu')]):.2f}"
             + f" | {mean(a[(H, 'type')]):.2f} | {groups[l][0]['canonical_en'][:50]} |")
allv = lambda m, k: mean([x for t in acc for x in acc[t][(m, k)]])
L += ["", "| Overall | Intent R@1 | Type acc |", "|---|---:|---:|"]
L += [f"| {m} | {allv(m, 'intent'):.3f} | {allv(m, 'type'):.3f} |" for m in TM]
(R / "taskB_by_intent_type.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("dropped", len(DROP), "| validation tp fn fp tn", tp, fn, fp, tn, "| 20b listed", len(listing))
