"""
Manual audit (by the author of this package, one annotator, 2026-12-20) of the 103 Roman
queries that common.build_task_b flags as English (app detect_form == 'en' or identical
to the English form). ENGLISH = fully English, no Roman Urdu word; every other flagged
query is Roman Urdu or code-mixed (a false positive of the heuristic).
Writes data/roman_english_audit.csv and results/taskB_roman_manual_clean.md.

    py -3.14 scripts/manual_audit.py
"""
import csv, math
from collections import defaultdict
import common as C

ENGLISH = set()
for a, b in [(53, 67), (607, 617), (711, 713), (771, 785), (895, 909), (987, 1001),
             (1027, 1041), (1075, 1089), (1347, 1359)]:
    ENGLISH |= {f"B{i:05d}" for i in range(a, b + 1, 2)}
ENGLISH.add("B01381")  # "Medium size."

def main():
    q = [r for r in csv.DictReader(open(C.DATA / "queries.csv", encoding="utf-8"))
         if r["roman_text_is_english"] == "1" and r["spelling_split"] == "standard"]
    assert ENGLISH <= {r["query_id"] for r in q}
    with open(C.DATA / "roman_english_audit.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["query_id", "text", "heuristic_flag", "manual_label"])
        for r in q:
            w.writerow([r["query_id"], r["text"], 1,
                        "english" if r["query_id"] in ENGLISH else "roman_urdu_or_mixed"])
    ranks = defaultdict(list)
    for r in csv.DictReader(open(C.RESULTS / "taskB_per_query.csv", encoding="utf-8")):
        if r["script"] != "roman":
            continue
        base = r["base_query_id"] or r["query_id"]
        if base in ENGLISH:
            continue
        ranks[(r["setting"], r["cell"], r["method"])].append(
            math.inf if r["rank"] == "inf" else float(r["rank"]))
    L = ["# Task B, Roman cells without the manually confirmed English queries", "",
         f"{len(ENGLISH)} of the 776 Roman replies are fully English (manual audit, "
         "`data/roman_english_audit.csv`); they and their noisy versions are removed here.", "",
         "| Setting | Cell | Method | n | R@1 | R@5 | MRR |", "|---|---|---|---:|---:|---:|---:|"]
    for (s, c, m), v in ranks.items():
        if s == "goal+ex":
            mm = C.metrics_from_ranks(v)
            L.append(f"| {s} | {c} | {m} | {len(v)} | {mm['R@1']:.3f} | {mm['R@5']:.3f} | {mm['MRR']:.3f} |")
    (C.RESULTS / "taskB_roman_manual_clean.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(len(ENGLISH), "english;", len(q) - len(ENGLISH), "false positives")

if __name__ == "__main__":
    main()
