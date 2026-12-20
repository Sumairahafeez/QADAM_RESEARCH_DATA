"""
Error analysis and confusion pairs for Task B (setting goal+ex).

Every failed query (gold not at rank 1) gets ONE category by the first rule that fires:
  1. roman-field-is-English  the "Roman Urdu" query is English text (LLM generation error)
  2. no-match                the method retrieved nothing (lexical score 0 everywhere)
  3. near-duplicate-intent   top-1 is another scenario's step with the same step id, or an
                             English goal sharing >= 50% of content words, or both steps are
                             in the same generic family by step id (closing: close / goodbye /
                             bye / thank / leave / farewell; greeting: greet / hello): the same
                             intent exists in many scenarios
  4. same-scenario-wrong-step top-1 is another step of the gold scenario
  5. spelling-variation      (noisy split only) the same method got the clean version right
  6. transliteration-collision (Translit+BM25 only) query and top-1 share a skeleton key
                             that maps different words together
  7. lexical-gap / semantic-confusion  otherwise (no shared term with the gold doc: lexical gap;
                             embeddings/hybrids: semantic confusion)
Rules are mechanical so the counts are reproducible; the 48 sampled rows were read by hand
when writing analysis.md.

    .venv/Scripts/python scripts/analyze.py
"""

from __future__ import annotations

import csv
import math
import random
import re
from collections import Counter, defaultdict

import common as C

CELLS = ("mixed: roman", "mixed: urdu", "mixed: roman-noisy", "roman->urdu", "urdu->roman")
SAMPLE_CELLS = ("mixed: roman", "mixed: roman-noisy", "roman->urdu")
SAMPLE_PER = 4


def content(text):
    return {t for t in C.terms(text)}


def family(step_id: str) -> str:
    if re.search(r"close|goodbye|bye|thank|leave|farewell", step_id):
        return "closing"
    if re.search(r"greet|hello", step_id):
        return "greeting"
    return ""


def collision(query: str, top: C.Intent) -> bool:
    """A skeleton key shared by query and top-1 doc that joins DIFFERENT words: the query
    word has no spelling within edit distance 2 among the top-1 intent's Roman words with
    that key. (The Roman form of the top-1 intent is used for this diagnosis even when only
    its Urdu form was indexed: the forms are parallel.)"""
    rom = re.findall(r"\w+", (top.goal.get("roman_ur", "") + " " + top.exemplar.get("roman_ur", "")).lower())
    ur = " ".join(top.goal.get(f, "") + " " + top.exemplar.get(f, "") for f in C.FORMS)
    top_keys = set(C.skeleton_terms(ur))
    qwords = [w.lower() for w in re.findall(r"\w+", query) if w.isascii()]
    if not qwords:  # Urdu-script query: compare against the parallel Roman words instead
        return False
    for w in qwords:
        k = C.skeleton(w)
        if len(k) < 2 or k not in top_keys or k in C.skeleton_stopwords():
            continue
        same = [v for v in rom if C.skeleton(v) == k]
        if same and all(C.appsearch.edit_distance(w, v, 2) > 2 for v in same):
            return True
    return False


def main():
    _, intents, queries = C.build_task_b()
    queries += C.add_noisy(queries)
    I = {it.intent_id: it for it in intents}
    Q = {q.query_id: q for q in queries}
    rows = [r for r in csv.DictReader(open(C.RESULTS / "taskB_per_query.csv", encoding="utf-8"))
            if r["setting"] == "goal+ex" and r["cell"] in CELLS]
    methods = list(dict.fromkeys(r["method"] for r in rows))
    ok = {(r["cell"], r["method"], r["query_id"]): r["rank"] == "1" for r in rows}

    def doc_terms(it, view_forms):
        return set().union(*(content(it.goal.get(f, "") + " " + it.exemplar.get(f, ""))
                             for f in view_forms))

    def category(r):
        q = Q[r["query_id"]]
        gold, top = I[r["gold"]], I.get(r["top1"])
        if q.roman_is_english:
            return "roman-field-is-English"
        if top is None:
            return "no-match"
        if top.scenario != gold.scenario:
            ge, te = content(gold.goal.get("en", "")), content(top.goal.get("en", ""))
            if (top.step_id == gold.step_id or (ge and len(ge & te) / len(ge | te) >= 0.5)
                    or (family(top.step_id) and family(top.step_id) == family(gold.step_id))):
                return "near-duplicate-intent"
        else:
            return "same-scenario-wrong-step"
        if r["split"] == "noisy" and ok.get((r["cell"].replace("roman-noisy", "roman"),
                                             r["method"], q.base_query_id)):
            return "spelling-variation"
        if r["method"] == "Translit+BM25" and collision(q.text, top):
            return "transliteration-collision"
        if r["method"].startswith(("mE5", "MiniLM", "Hybrid")):
            return "semantic-confusion"
        forms = {"all": C.FORMS, "roman": ("roman_ur",), "urdu": ("ur",)}[r["view"]]
        if r["method"] == "Translit+BM25":
            gs = set().union(*(C.skeleton_terms(gold.goal.get(f, "") + " " + gold.exemplar.get(f, ""))
                               for f in forms))
            return "lexical-gap" if not (set(C.skeleton_terms(q.text)) & gs) else "ranking-error"
        return "lexical-gap" if not (content(q.text) & doc_terms(gold, forms)) else "ranking-error"

    fails = [r for r in rows if r["rank"] != "1"]
    for r in fails:
        r["category"] = category(r)

    # category distribution per method x cell
    dist = defaultdict(Counter)
    for r in fails:
        dist[(r["cell"], r["method"])][r["category"]] += 1
    cats = ["roman-field-is-English", "no-match", "near-duplicate-intent",
            "same-scenario-wrong-step", "spelling-variation", "transliteration-collision",
            "lexical-gap", "ranking-error", "semantic-confusion"]
    with (C.RESULTS / "error_categories.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["cell", "method", "n_queries", "n_failed", *cats])
        for (cell, m), c in sorted(dist.items()):
            n = sum(1 for r in rows if r["cell"] == cell and r["method"] == m)
            w.writerow([cell, m, n, sum(c.values()), *[c[k] for k in cats]])

    # stratified sample for reading
    rng = random.Random(11)
    picks = [m for m in ("BM25F (app)", "Translit+BM25", "mE5-small",
                         "Hybrid RRF: Translit+BM25+mE5-small") if m in methods]
    sample = []
    for cell in SAMPLE_CELLS:
        for m in picks:
            pool = [r for r in fails if r["cell"] == cell and r["method"] == m]
            # one per category first, then random, so the sample shows the variety
            bycat = defaultdict(list)
            for r in pool:
                bycat[r["category"]].append(r)
            chosen = [rng.choice(v) for _, v in sorted(bycat.items())][:SAMPLE_PER]
            rest = [r for r in pool if r not in chosen]
            chosen += rng.sample(rest, max(0, min(len(rest), SAMPLE_PER - len(chosen))))
            sample += chosen
    with (C.RESULTS / "error_analysis_sample.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["cell", "method", "category", "query_id", "query", "gold_intent", "gold_goal_en",
                    "gold_goal_roman", "top1_intent", "top1_goal_en", "top1_goal_roman", "gold_rank"])
        for r in sample:
            g, t = I[r["gold"]], I.get(r["top1"])
            w.writerow([r["cell"], r["method"], r["category"], r["query_id"], Q[r["query_id"]].text,
                        r["gold"], g.goal.get("en", ""), g.goal.get("roman_ur", ""), r["top1"],
                        t.goal.get("en", "") if t else "", t.goal.get("roman_ur", "") if t else "",
                        r["rank"]])

    # confusion pairs (all methods, mixed-index cells, standard split)
    pairs = Counter()
    steps = Counter()
    for r in fails:
        if r["cell"] in ("mixed: roman", "mixed: urdu") and r["top1"]:
            pairs[(r["gold"], r["top1"])] += 1
            steps[(I[r["gold"]].step_id, I[r["top1"]].step_id)] += 1
    with (C.RESULTS / "confusion_pairs.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["gold_intent", "predicted_intent", "count", "gold_goal_en", "predicted_goal_en",
                    "same_step_id"])
        for (a, b), n in pairs.most_common(40):
            w.writerow([a, b, n, I[a].goal.get("en", ""), I[b].goal.get("en", ""),
                        int(I[a].step_id == I[b].step_id)])
    with (C.RESULTS / "confusion_step_ids.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["gold_step_id", "predicted_step_id", "count"])
        for (a, b), n in steps.most_common(30):
            w.writerow([a, b, n])

    # how generic are the intents? step ids shared by many scenarios
    sid = Counter(it.step_id for it in intents)
    gen = Counter()
    for it in intents:
        gen["shared step id" if sid[it.step_id] > 1 else "unique step id"] += 1
    with (C.RESULTS / "intent_step_id_sharing.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["step_id", "n_scenarios"])
        for k, n in sid.most_common():
            if n > 1:
                w.writerow([k, n])
    fam = Counter(family(it.step_id) or "other" for it in intents)
    print("failures", len(fails), "sample", len(sample), dict(gen), "families", dict(fam))
    print("wrote error_categories.csv, error_analysis_sample.csv, confusion_pairs.csv, "
          "confusion_step_ids.csv, intent_step_id_sharing.csv")


if __name__ == "__main__":
    main()
