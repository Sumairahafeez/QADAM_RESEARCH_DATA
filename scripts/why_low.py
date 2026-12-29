"""Diagnose the low top-1 accuracy on the 113-scenario benchmark: where do the misses go?
Writes results/scale/why_low_accuracy.md."""

import csv
from collections import Counter

import numpy as np

import common as C
import eval_3lang as E
import run_taskB as TB

scen, intents, queries = E.build(C.SCENARIO_DIR)
idx = {it.intent_id: i for i, it in enumerate(intents)}
types = {r["intent_id"]: r["type"] for r in csv.DictReader(open(C.RESULTS / "intent_types.csv", encoding="utf-8"))}
by_scen = {}
for i, it in enumerate(intents):
    by_scen.setdefault(it.scenario, []).append(i)

goal_en = Counter(it.goal["en"].strip().lower() for it in intents)
step_ids = Counter(it.step_id for it in intents)
L = ["# Why is top-1 accuracy low?", "",
     f"{len(scen)} scenarios, {len(intents)} intents, {len(queries)} queries; every query is ranked "
     "against ALL intents of ALL scenarios.", "",
     "## The label space itself", "",
     f"- intents whose step id is shared with another scenario: "
     f"{sum(n for n in step_ids.values() if n > 1)} / {len(intents)} "
     f"(e.g. `close_conversation` × {step_ids.get('close_conversation', 0)})",
     f"- intents whose English goal text is word-for-word identical to another intent's: "
     f"{sum(n for n in goal_en.values() if n > 1)}",
     f"- intents in the 40 coarse intent types: largest type has "
     f"{Counter(types.values()).most_common(1)[0][1]} intents", ""]

lex = TB.build_lexical(intents, "all", "goal+ex")
emb = TB.build_embedding(intents, "all", "goal+ex", sorted({q.text for q in queries}))
systems = {"mE5-small": (emb["mE5-small"], False),
           "Hybrid RRF: BM25F(app)+mE5-small": (TB.rrf((lex["BM25F (app)"], True), (emb["mE5-small"], False)), False)}

for name, (fn, pos) in systems.items():
    L += [f"## {name}", "",
          "| Language | Accuracy (global) | Within-scenario accuracy | Miss → same scenario, wrong step "
          "| Miss → other scenario, same step id | Miss → other scenario, same intent type | Miss → other | "
          "Lenient accuracy (same type counts) |",
          "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for lang, _ in E.LANGS:
        qs = [q for q in queries if q.script == lang]
        c = Counter()
        for q in qs:
            s = fn(q.text)
            g = idx[q.gold]
            top = int(np.lexsort((np.arange(len(s)), -s))[0])
            loc = by_scen[q.scenario]
            topw = loc[int(np.lexsort((np.arange(len(loc)), -s[loc]))[0])]
            c["within"] += topw == g
            gi, ti = intents[g], intents[top]
            if top == g:
                c["ok"] += 1
            elif ti.scenario == gi.scenario:
                c["same_scen"] += 1
            elif ti.step_id == gi.step_id:
                c["same_step"] += 1
            elif types.get(ti.intent_id) == types.get(gi.intent_id):
                c["same_type"] += 1
            else:
                c["other"] += 1
            c["lenient"] += top == g or types.get(ti.intent_id) == types.get(gi.intent_id)
        n = len(qs)
        f = lambda k: f"{c[k] / n:.3f}"  # noqa: E731
        L.append(f"| {lang} | {f('ok')} | {f('within')} | {f('same_scen')} | {f('same_step')} | "
                 f"{f('same_type')} | {f('other')} | {f('lenient')} |")
    L.append("")

out = C.RESULTS / "scale" / "why_low_accuracy.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
