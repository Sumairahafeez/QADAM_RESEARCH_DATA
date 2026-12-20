"""[NEW] Build ready-to-paste Gemini prompt files from data/intents.csv and data/scenarios.csv.

gemini/prompt1_batch_XX.txt  new test queries (English-only input: title, summary, goals)
gemini/prompt2_batch_XX.txt  second-annotator check of 200 existing Task B queries (gold hidden)
gemini/prompt2_answer_key.csv  gold labels for the prompt-2 sample (do NOT paste into Gemini)

Usage: python3 -I scripts/make_gemini_batches.py   (from QADAM_RESEARCH_DATA/)
"""
import csv
import json
import random
from collections import defaultdict
from pathlib import Path

RP = Path(__file__).resolve().parent.parent
OUT = RP / "gemini"
SCEN_PER_BATCH = 10
ITEMS_PER_BATCH = 25
N_ANNOTATE = 200
SEED = 21

PROMPT1 = """You are helping build a test set for a Pakistani conversation-practice app. People practise
everyday situations (shops, offices, restaurants) by talking to a character, one step at a time.

For each scenario below you get: its title, a summary of the situation, and its steps in order,
each with a GOAL in English. Imagine you are a real Pakistani person in that situation, typing a
reply on your phone to the other person, so that your reply achieves the step's goal.

Write replies as 3 different people:
- P1: university student, texts casually, short, mixes English words, sloppy spelling
  (e.g. "kia", "h", "nai", "plz", "thx"), little punctuation, often no capital letters.
- P2: office worker in their 30s, fairly standard spelling, polite, full sentences.
- P3: older person, not used to typing, spells by sound (e.g. "kitnay", "shukrya",
  "mujay"), may make typos, sometimes adds "ji" / "bhai" / "beta".

For EVERY step, write:
- roman: one reply per person in ROMAN URDU (Urdu written in Latin letters). Some English
  words are fine, as Pakistanis mix them, but the reply must be mainly Urdu, never a fully
  English sentence.
- urdu: one reply per person in URDU SCRIPT. Write these INDEPENDENTLY: they must NOT be
  transliterations or translations of the roman replies. Use different wording.

Rules:
1. Reply TO the other person, in the moment, as speech ("Bhai yeh kitne ka hai?"), not as a
   description of the goal ("I am asking the price").
2. Do not reuse the goal's wording. Say it the way a person naturally would.
3. 2 to 15 words each. Vary length and sentence structure across the three people.
4. Each person spells the same word differently, as real people do (hai/he/h,
   kya/kia, nahi/nai/nahin, shukriya/shukria/shukrya, theek/thik, acha/achha).
5. Think in Urdu, do not translate from English. Use the phrasing a Pakistani would
   actually say ("Mujhe paseena aa raha hai", not "Main paseena aa raha hoon"; "Yeh kitab
   hai", not "Yeh hai kitab"). Avoid bookish words like "barah-e-karam" or "qadr" unless
   that person would really use them.
6. Replies for different steps must sound different; do not answer every closing step with
   the same "shukriya, alvida".
7. No real people's names, phone numbers or addresses. Nothing offensive.
8. Also, for each scenario, write 2 SEARCH queries a user would type in the app's search
   box to FIND this scenario: 1 in Roman Urdu and 1 in Urdu script, 1 to 4 words each.

Return ONLY valid JSON, no commentary, in exactly this shape:
{
  "scenarios": [
    {
      "scenario": "<scenario id, copied exactly>",
      "search": {"roman": "...", "urdu": "..."},
      "steps": [
        {
          "intent_id": "<copied exactly>",
          "roman": {"P1": "...", "P2": "...", "P3": "..."},
          "urdu":  {"P1": "...", "P2": "...", "P3": "..."}
        }
      ]
    }
  ]
}

This batch has {n_scen} scenarios and {n_steps} steps. Include EVERY scenario and EVERY step
below, in the same order. Do not stop early.

SCENARIOS:
"""

PROMPT2 = """You are an annotator checking a dataset for a Pakistani conversation-practice app.
Each item has a scenario, its steps (each with an id and an English goal), and one reply a
user typed in Roman Urdu or Urdu script. Decide which step the reply is doing.

For each item give:
- best_step: the step id the reply most clearly fulfils, or "none" if it fits no step.
- also_acceptable: other step ids of the SAME scenario that the reply would also
  reasonably fulfil (empty list if none).
- language: "roman_urdu", "urdu_script", "english" (a fully English sentence), or
  "mixed" (Roman Urdu with some English words).
- natural: "yes" if a Pakistani speaker would naturally say it this way, "no" if it is
  wrong, word-for-word translated from English, or unnaturally formal.
- confidence: "high", "medium" or "low".

Judge only from the text of the reply and the goals. Do not guess what the dataset author
intended. Label every item, in the same order.

Return ONLY valid JSON, no commentary:
{"labels": [{"query_id": "...", "best_step": "...", "also_acceptable": [],
             "language": "...", "natural": "...", "confidence": "..."}]}

This batch has {n_items} items. Label ALL of them.

ITEMS:
"""


def read(name):
    with open(RP / "data" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    OUT.mkdir(exist_ok=True)
    scenarios = read("scenarios.csv")
    intents = read("intents.csv")
    steps = defaultdict(list)
    for it in intents:
        steps[it["scenario"]].append(it)
    for s in steps.values():
        s.sort(key=lambda r: int(r["step_index"]))

    # ---- prompt 1: all scenarios, English only (no Urdu/Roman goal, no exemplar replies)
    blocks = [
        {
            "scenario": sc["scenario"],
            "title": sc["title_en"],
            "summary": sc["summary_en"],
            "steps": [{"intent_id": it["intent_id"], "goal": it["canonical_en"]}
                      for it in steps[sc["scenario"]]],
        }
        for sc in scenarios
    ]
    n1 = 0
    for b, i in enumerate(range(0, len(blocks), SCEN_PER_BATCH), 1):
        chunk = blocks[i:i + SCEN_PER_BATCH]
        head = (PROMPT1.replace("{n_scen}", str(len(chunk)))
                .replace("{n_steps}", str(sum(len(c["steps"]) for c in chunk))))
        (OUT / f"prompt1_batch_{b:02d}.txt").write_text(
            head + json.dumps(chunk, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        n1 = b

    # ---- prompt 2: 200 existing Task B queries, one per intent, half Roman half Urdu
    queries = [q for q in read("queries.csv")
               if q["task"] == "B-intent" and q["spelling_split"] == "standard"]
    by_intent = defaultdict(lambda: {"roman": [], "urdu": []})
    seen = set()
    for q in queries:
        key = (q["gold_intent_id"], q["script"], q["text"])
        if key not in seen:
            seen.add(key)
            by_intent[q["gold_intent_id"]][q["script"]].append(q)
    rng = random.Random(SEED)
    chosen_intents = rng.sample(sorted(by_intent), N_ANNOTATE)
    goal_of = {it["intent_id"]: it for it in intents}
    title_of = {sc["scenario"]: sc for sc in scenarios}
    items, key_rows = [], []
    for n, iid in enumerate(chosen_intents):
        script = "roman" if n % 2 == 0 else "urdu"
        q = rng.choice(by_intent[iid][script])
        scen = goal_of[iid]["scenario"]
        sc = title_of[scen]
        items.append({
            "query_id": q["query_id"],
            "scenario": f'{sc["title_en"]}: {sc["summary_en"]}',
            "steps": [{"id": it["step_id"], "goal": it["canonical_en"]} for it in steps[scen]],
            "reply": q["text"],
        })
        key_rows.append({"query_id": q["query_id"], "script": script, "text": q["text"],
                         "scenario": scen, "gold_step": goal_of[iid]["step_id"],
                         "gold_intent_id": iid, "roman_text_is_english": q["roman_text_is_english"],
                         "source": q["source"]})
    rng.shuffle(items)  # mix scripts and scenarios within batches
    n2 = 0
    for b, i in enumerate(range(0, len(items), ITEMS_PER_BATCH), 1):
        chunk = items[i:i + ITEMS_PER_BATCH]
        (OUT / f"prompt2_batch_{b:02d}.txt").write_text(
            PROMPT2.replace("{n_items}", str(len(chunk)))
            + json.dumps(chunk, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        n2 = b
    with open(OUT / "prompt2_answer_key.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(key_rows[0]))
        w.writeheader()
        w.writerows(key_rows)

    print(f"prompt 1: {len(blocks)} scenarios, {len(intents)} steps -> {n1} files")
    print(f"prompt 2: {len(items)} items ({sum(r['script']=='roman' for r in key_rows)} roman) -> {n2} files")


if __name__ == "__main__":
    main()
