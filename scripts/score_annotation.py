"""[NEW] Score Gemini's blind re-annotation (gemini/out_prompt2_*.json) against the gold labels
(gemini/prompt2_answer_key.csv) for 200 existing Task B queries.

Reports: raw agreement, Cohen's kappa (labels = step position 0..3 inside the scenario, which is
the 2-4-way choice the annotator actually made), lenient agreement (gold is best_step or in
also_acceptable), per script and per source; Gemini's language and naturalness labels.
This is LLM-vs-gold agreement, not inter-annotator agreement between humans.

Usage (from QADAM_RESEARCH_DATA/):  python3 -I -B scripts/score_annotation.py
Writes results/gemini/annotation_agreement.md and annotation_items.csv.
"""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

RP = Path(__file__).resolve().parent.parent
G = RP / "gemini"
OUT = RP / "results" / "gemini"


def kappa(a, b):
    n = len(a)
    if not n:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def main():
    key = {r["query_id"]: r for r in csv.DictReader(open(G / "prompt2_answer_key.csv", encoding="utf-8"))}
    pos = defaultdict(dict)
    for it in csv.DictReader(open(RP / "data/intents.csv", encoding="utf-8")):
        pos[it["scenario"]][it["step_id"]] = int(it["step_index"])

    labels, problems = {}, []
    for f in sorted(G.glob("out_prompt2_*.json")):
        txt = re.sub(r"^```(?:json)?\s*|\s*```$", "", f.read_text(encoding="utf-8").strip())
        try:
            for lab in json.loads(txt)["labels"]:
                if lab["query_id"] in labels:
                    problems.append(f"{f.name}: duplicate {lab['query_id']}")
                labels[lab["query_id"]] = lab
        except (json.JSONDecodeError, KeyError) as e:
            problems.append(f"{f.name}: {e}")
    missing = [q for q in key if q not in labels]
    unknown = [q for q in labels if q not in key]

    items = []
    for qid, k in key.items():
        lab = labels.get(qid)
        if not lab:
            continue
        steps = pos[k["scenario"]]
        best = lab.get("best_step", "none")
        if best != "none" and best not in steps:
            problems.append(f"{qid}: best_step '{best}' is not a step of {k['scenario']}")
        also = [s for s in lab.get("also_acceptable", []) if s in steps]
        items.append({
            **k, "best_step": best, "also_acceptable": ";".join(also),
            "language": lab.get("language", ""), "natural": lab.get("natural", ""),
            "confidence": lab.get("confidence", ""),
            "gold_pos": steps[k["gold_step"]], "best_pos": steps.get(best, -1),
            "agree": int(best == k["gold_step"]),
            "lenient": int(best == k["gold_step"] or k["gold_step"] in also),
        })

    def block(rs, title):
        if not rs:
            return []
        n = len(rs)
        return [f"| {title} | {n} | {sum(r['agree'] for r in rs) / n:.3f} | "
                f"{kappa([r['gold_pos'] for r in rs], [r['best_pos'] for r in rs]):.3f} | "
                f"{sum(r['lenient'] for r in rs) / n:.3f} | "
                f"{sum(r['best_step'] == 'none' for r in rs)} |"]

    L = ["# Gemini blind re-annotation vs gold (200 Task B queries)", "",
         f"Labelled: {len(items)} / {len(key)}; missing: {len(missing)}; unknown ids: {len(unknown)}; "
         f"problems: {len(problems)}.", "",
         "Agreement = Gemini's best_step equals the gold step. Kappa = Cohen's kappa on step position "
         "(0-3) within the scenario. Lenient = gold is best_step or in also_acceptable. "
         "**This is LLM-vs-gold agreement, not agreement between human annotators.**", "",
         "| Subset | n | Agreement | Cohen's κ | Lenient | 'none' |", "|---|---:|---:|---:|---:|---:|"]
    L += block(items, "all")
    for s in ("roman", "urdu"):
        L += block([r for r in items if r["script"] == s], f"script: {s}")
    for src in sorted({r["source"] for r in items}):
        L += block([r for r in items if r["source"] == src], f"source: {src}")
    for c in ("high", "medium", "low"):
        L += block([r for r in items if r["confidence"] == c], f"confidence: {c}")

    L += ["", "## Language and naturalness (Gemini's labels)", "",
          "| Script | n | " + " | ".join(["roman_urdu", "mixed", "english", "urdu_script"]) + " | natural = no |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    for s in ("roman", "urdu"):
        rs = [r for r in items if r["script"] == s]
        c = Counter(r["language"] for r in rs)
        L.append(f"| {s} | {len(rs)} | " + " | ".join(str(c[k]) for k in
                 ["roman_urdu", "mixed", "english", "urdu_script"])
                 + f" | {sum(r['natural'] == 'no' for r in rs)} ({sum(r['natural'] == 'no' for r in rs) / max(1, len(rs)):.0%}) |")
    rom = [r for r in items if r["script"] == "roman"]
    flag = [r for r in rom if r["roman_text_is_english"] == "1"]
    L += ["", f"Roman items the app's heuristic flags as English: {len(flag)}; Gemini calls "
          f"{sum(r['language'] == 'english' for r in flag)} of them 'english'. Gemini calls "
          f"{sum(r['language'] == 'english' for r in rom)} Roman items 'english' in total.", "",
          "## Disagreements (Gemini best_step ≠ gold)", "",
          "| Query | Script | Gold step | Gemini best | Also acceptable | Conf. |", "|---|---|---|---|---|---|"]
    for r in items:
        if not r["agree"]:
            L.append(f"| {r['text']} | {r['script']} | `{r['scenario']}::{r['gold_step']}` | "
                     f"{r['best_step']} | {r['also_acceptable']} | {r['confidence']} |")
    L += ["", "## Unnatural (Gemini: natural = no)", ""]
    L += [f"- ({r['script']}) {r['text']}" for r in items if r["natural"] == "no"]
    if problems or missing:
        L += ["", "## Problems", ""] + [f"- {p}" for p in problems] + [f"- missing label {m}" for m in missing]

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "annotation_agreement.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    if items:
        with open(OUT / "annotation_items.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(items[0]))
            w.writeheader()
            w.writerows(items)
    print("\n".join(L[:20]))


if __name__ == "__main__":
    main()
