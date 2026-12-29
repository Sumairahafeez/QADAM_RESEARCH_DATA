"""
Blank collection and grading sheets for the human reply study (human_study/).

100 intents, one per held-out (new115) scenario, sampled in proportion to step position.
No reply text or label is generated here: people fill the sheets.

    .venv/Scripts/python -B scripts/make_human_study.py
"""

import csv
import random
from collections import Counter, defaultdict

import common as C

OUT = C.RP / "human_study"
N, SEED = 100, 7


def main():
    scen = C.load_dir(C.RP / "scenarios_new115")
    rng = random.Random(SEED)
    sids = sorted(scen)
    rng.shuffle(sids)
    total = Counter(i for s in scen.values() for i in range(len(s.steps)))
    want = {i: total[i] * N / sum(total.values()) for i in total}
    got, picks = defaultdict(int), []
    for sid in sorted(sids[:N], key=lambda s: len(scen[s].steps)):
        i = max(range(len(scen[sid].steps)), key=lambda j: want[j] - got[j])
        got[i] += 1
        picks.append((sid, i))
    rng.shuffle(picks)
    with (OUT / "collection_prompts.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["prompt_id", "situation_en", "you_are_talking_to", "your_task_en"])
        for k, (sid, i) in enumerate(picks, 1):
            s = scen[sid]
            w.writerow([f"P{k:03d}", s.summary["en"], s.character.role, s.steps[i].goal["en"]])
    with (OUT / "KEY_do_not_share_with_graders.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["prompt_id", "scenario_id", "gold_intent", "step_position"])
        for k, (sid, i) in enumerate(picks, 1):
            w.writerow([f"P{k:03d}", sid, f"{sid}::{scen[sid].steps[i].id}", i + 1])
    for name, cols in {
        "replies_template.csv": ["reply_id", "prompt_id", "writer_code", "script (roman/urdu)", "reply_text"],
        "grading_template.csv": ["reply_id", "grader_code", "reply_text", "situation_en", "step_options_in_random_order",
                                 "chosen_step (or none)", "other_acceptable_steps", "naturalness_1_to_5",
                                 "language (roman_urdu/urdu/mixed/english)", "has_spelling_variant (y/n)",
                                 "reply_in_standard_spelling", "notes"]}.items():
        with (OUT / name).open("w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerow(cols)
    print(len(picks), "prompts; step positions", dict(got))


if __name__ == "__main__":
    main()
