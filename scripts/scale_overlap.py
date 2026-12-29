"""
Split IDs, and how many new115 replies also occur word for word in the 113 selection scenarios.

    .venv/Scripts/python -B scripts/scale_overlap.py
Writes results/scale/split_ids.csv and results/scale/new115_overlap.md
"""

import csv
import re
from collections import defaultdict

import numpy as np

import common as C
import eval_3lang as E

FORM = dict(E.LANGS)


def norm(t):
    return re.sub(r"\W+", " ", (t or "").casefold()).strip()


def main():
    allsc = C.load_dir(C.RP / "scenarios_228")
    new, _, queries = E.build(C.RP / "scenarios_new115")
    old = [s for s in allsc if s not in new]
    with (E.OUT / "split_ids.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["scenario_id", "split", "intents"])
        for s in sorted(allsc):
            w.writerow([s, "held-out (new115)" if s in new else "selection (s113)", len(allsc[s].steps)])
    seen = defaultdict(set)
    for sid in old:
        for st in allsc[sid].steps:
            for r in [st.goal, st.example_reply, *st.suggested_replies]:
                for form in FORM.values():
                    seen[form].add(norm(r.get(form)))
    dup = {q.query_id for q in queries if norm(q.text) in seen[FORM[q.script]]}
    got = defaultdict(list)
    with (E.OUT / "new115_per_query.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            got[r["method"], r["language"]].append(
                (r["query_id"] in dup, r["rank_within"] == "1", r["rank_merged"] == "1"))
    L = ["# new115 replies that also occur word for word in the 113 selection scenarios", "",
         "Text compared after lower-casing and removing punctuation.", "",
         "| System | Language | Replies | Repeated | Within Acc, all | Within Acc, repeats removed | Global Acc, all | Global Acc, repeats removed |",
         "|---|---|---:|---:|---:|---:|---:|---:|"]
    for m in ("MERGED: language-routed fusion",
              next(k for k, _ in got if k.startswith("MERGED: best")),
              "Hybrid RRF: BM25F(app)+mE5-small", "mE5-small"):
        for lang in FORM:
            a = np.array(got[m, lang])
            k = a[~a[:, 0]]
            L.append(f"| {E.short(m)} | {lang} | {len(a)} | {a[:, 0].sum()} ({a[:, 0].mean():.1%}) | {a[:, 1].mean():.3f} "
                     f"| {k[:, 1].mean():.3f} | {a[:, 2].mean():.3f} | {k[:, 2].mean():.3f} |")
    (E.OUT / "new115_overlap.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
