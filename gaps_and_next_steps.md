# Gaps and next steps

What a publishable version of "Cross-Script Intent Retrieval for Roman Urdu and Urdu Script in a
Clinical Role-Play System" still needs that the repo does not have, and a concrete plan for
each gap. Ordered by how much each gap threatens the main claim.

## 1. Human-written queries (the biggest gap)
**Now:** every Task B query is LLM output (gpt-oss-120b/20b, qwen3.8-27b via Groq) or
hand-written by the scenario authors, in the same generation as the intents it is scored
against. Task A has 79 human queries, but only 17 Roman Urdu and 6 Urdu, and they target
scenarios, not intents.
**Plan:**
- Build a human check set. For a stratified sample of 100 intents (by scenario provenance,
  category and step position), show 8–10 native Urdu speakers the scenario intro, the
  character's line and the step goal *in English only*, and ask: "Type what you would reply,
  the way you normally text" (Roman Urdu), then separately "in Urdu script". Aim for ≥ 3
  writers per intent → ~600 Roman + ~600 Urdu queries.
- Use synthetic personas only, and the team and volunteers, never participants (README:
  "No real participant data, ever"). Collect with a plain form and store no identity.
- Keep it as a **test-only** set; freeze it before any method is tuned.
- Effort: about 2 weeks including the ethics step (§9).

## 2. Natural spelling noise
**Now:** the noisy split is rule-generated (`common.perturb`), so it measures robustness to the
rules we wrote. The scenario text itself shows real variation (109 strict variant groups,
19% of Roman tokens; `data/data_stats.md`), but it is LLM spelling, not user spelling.
**Plan:** the human set from §1 gives real variation. Label each query `standard` / `noisy` by
whether it contains any word outside a reference spelling list (e.g. the most frequent
spelling per strict-variant group), or have two annotators mark it. Report results on both
splits. Optionally compare with an external Roman Urdu corpus to show the rules are realistic,
e.g. the frequency of each rule's alternation in a public Roman Urdu dataset (cite and check its
licence first).

## 3. Intent definition and near-duplicate intents
**Now:** 136 of 386 intents share a step id with another scenario (`close_conversation`,
`greet`, `ask_price`, …). Many failures are "right intent type, wrong scenario", which is
arguably not an error in a role-play where the scenario is known.
**Plan:**
- Add an **intent-type layer**: cluster the 386 steps into ~40–60 intent types (greet, ask
  price, close/thank, …) by hand, with two annotators (κ in §4). Report (a) global step
  retrieval, (b) intent-type retrieval, and (c) within-scenario step retrieval (already
  computed) as the primary in-session metric.
- Or deduplicate: merge steps whose goals are paraphrases before scoring.

## 4. Annotator agreement
**Now:** no agreement figures anywhere. Task A judgments were made "by the team", and Task B
gold labels are implicit (the step a reply was generated for), never checked.
**Plan:**
- Two annotators independently label (i) a 200-query sample of Task B: "is the gold step
  the right intent? which other steps are also acceptable?", and (ii) all 79 Task A queries
  re-judged blind. Report Cohen's κ (or Krippendorff's α for graded labels). Resolve
  disagreements by discussion and publish both raw and adjudicated labels.
- Allow multiple acceptable intents per query where annotators agree. This makes the
  metric fairer for near-duplicate intents.

## 5. Translation quality and circularity
**Now:** Urdu and Roman Urdu were produced in the same LLM answer as the English (parallel
generation). Queries and intents come from the same answer, so the query wording is often close
to the goal wording, which favours lexical methods. 8.2% (64 of 776) of the "Roman Urdu" replies are
actually English (manual audit; the app's heuristic flags 13.3%, 39 of them wrongly).
**Plan:**
- Have a native speaker rate a sample of 150 (goal, reply) pairs per script for adequacy and
  fluency (1–5), and for Roman Urdu also for "is this Roman Urdu at all".
- Done: the 64 English replies and 13 replies whose gold step fits no step of the scenario
  (Gemini 'none', all gpt-oss-20b) are dropped in `results/taskB_clean_summary.md`.
- Still open: the other gpt-oss-20b queries. A BM25F+mE5 screening rule is too weak to clean
  labels (precision 0.15, `results/gpt20b_label_check.md`); needs a human or Gemini pass.
- Break the circularity in the test data: queries written by people (§1), or at least by a
  *different* model family than the one that wrote the intents, from the English goal only.

## 6. Hard negatives and harder intent libraries
**Now:** negatives are just the other 385 intents. The confusable ones are mostly generic
closing/greeting steps.
**Plan:** for each intent, add 2–3 hard-negative paraphrases. These are replies that share
the topic words but do a different step (e.g. asking the price vs confirming the price), written
by annotators or mined from the confusion pairs (`results/confusion_pairs.csv`). Report
accuracy on the hard-negative subset. Also run an "out-of-scope" test: off-topic or crisis-like
replies that should match no intent, measured as precision at a score threshold.

## 7. Stronger and tuned methods
**Now:** BM25 k1/b and RRF k are untuned app defaults. Only two small embedding models,
no fine-tuning. The transliteration is a hand-written consonant skeleton.
**Plan:**
- Split the data (by scenario, to avoid leakage) into dev/test. Tune k1/b, the RRF k and a
  linear fusion weight on dev only.
- Add LaBSE and multilingual-e5-base/large (all free, CPU-feasible for this size), plus
  BGE-M3 (dense + sparse).
- Add a learned transliteration baseline, such as a public Urdu↔Roman Urdu transliteration model
  or IndicXlit-style models (check licences), as a stronger "transliteration + BM25" condition.
- Optional fine-tuning of a small bi-encoder on dev pairs (contrastive). CPU-feasible here,
  but it uses the same synthetic distribution.
- **Ask first:** an LLM judge or LLM re-ranker would need paid API calls (and must not see
  real participant text, per the README).

## 8. Larger and independent evaluation units
**Now:** ~390 held-out queries per script; Roman and Urdu queries are translations of each
other, so cells are not independent. No confidence intervals for per-type Task A numbers
(n = 6 for Urdu).
**Plan:** with §1 data, report bootstrap CIs everywhere. Use a scenario-level (clustered)
bootstrap in addition to the query-level one. Pre-register the main comparison
(best lexical vs best dense vs hybrid on human Roman queries, MRR).

## 9. Ethics statement and data statement
**Now:** the repo has privacy rules (README) and says scenarios need clinical-advisor review,
which has not happened for the 98 generated scenarios (MVP decision: ship as approved).
**Plan:** write an ethics statement covering:
- Synthetic personas only; no patient data; hosted LLMs used only on synthetic text.
- Status of clinical review (pending), and that results are not a clinical validation.
- Annotator recruitment, consent, pay or volunteer status, and the IRB/ethics-board decision
  (exempt or approved) for the §1 and §4 annotation.
- SODA licence (CC BY 4.0) and its known biases; the generator's safety filters and their
  limits (`evaluation/crisis_redteam.yaml`).
- A data statement (Bender & Friedman, 2018): language varieties (Pakistani Urdu, Roman Urdu
  texting conventions), who wrote what, and how it was generated.

## 10. Reproducibility packaging
**Now:** scripts here are reproducible, but `data/` in the backend is git-ignored, and the
generation cache and SODA index exist only on this machine. The scenario YAMLs are in git.
**Plan:** archive `research_paper/data/*.csv` (the benchmark), the model revisions, and the
scripts with a DOI (Zenodo), and pin the backend commit (`06f61e1`) in the paper.

## 11. Missing in this package (cannot be computed from the repo)
| Item | Status | Why |
|---|---|---|
| Human-written Task B queries | MISSING | do not exist (§1) |
| Natural noisy split | MISSING | only a synthetic rule-based split exists (§2) |
| Inter-annotator agreement | MISSING | no second annotation exists (§4) |
| Translation quality scores | MISSING | needs native-speaker rating (§5) |
| LLM step-judge accuracy | MISSING | needs paid/hosted LLM calls; not run without permission |
| Hard-negative subset | MISSING | needs annotation (§6) |
