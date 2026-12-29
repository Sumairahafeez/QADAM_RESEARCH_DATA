# Research package: Cross-Script Intent Retrieval for Roman Urdu and Urdu Script in a Clinical Role-Play System

Everything needed to write the paper, collected from the Qadam repositories **without changing
them**. This folder sits at the workspace root, outside the three git repos (`QADAM-BACKEND`,
`Qadam Frontend`, `QADAM-DEPLOYMENTS`), whose `git status` was clean before and after.

**Research question:** when a participant writes in Roman Urdu with inconsistent spelling, which
method best finds the correct scenario intent: BM25, transliteration + BM25, multilingual
embeddings, or a hybrid?

**Read first:** the repo contained only lexical retrieval (BM25/BM25F and classical IR models),
evaluated on scenario search. The intent benchmark, the noisy split, transliteration, embeddings and
hybrids were **built here** (scripts in `scripts/`, marked [NEW] in every document). The repo was
only read.

## Headline findings

1. **The best method depends on the script.** For Roman Urdu queries, lexical matching with spelling
   tolerance is best: char n-grams MRR 0.451, the app's BM25F 0.437, BM25F+mE5 fusion 0.451, all tied.
   Multilingual embeddings are *worse* than plain BM25 (mE5-small 0.382 vs 0.430, p = 0.014;
   MiniLM 0.272, p < 0.001). For Urdu-script queries, mE5-small is best (0.509 vs BM25 0.435, p < 0.001).
2. **Plain BM25 cannot cross scripts.** With intents indexed only in the other script, BM25, BM25F and
   char n-grams all score MRR ≈ 0.02. Rule-based transliteration + BM25 raises roman→urdu to 0.277
   (p < 0.001), ahead of mE5-small (0.215). The Translit+mE5 hybrid is highest (0.293), but not
   significantly above Translit+BM25 alone.
3. **Under synthetic spelling noise** (43% of Latin words perturbed), BM25 loses 0.069 MRR and mE5
   loses 0.068. The app's typo matching cuts the BM25 loss to 0.042, and char n-grams lose only 0.026.
   Translit+BM25 is flat (0.371→0.373), but partly by construction: its skeleton removes the same vowel
   noise the rules add.
4. **About a third of all failures are near-duplicate intents across scenarios.** 99 of the 386
   intents (26%) are closings, and `close_conversation` appears in 53 scenarios. Global R@1 tops out at
   about 0.36–0.42. Within the known scenario (the in-session case), R@1 is 0.75 (BM25) to 0.85
   (BM25F+mE5) for Roman Urdu and up to 0.92 (mE5) for Urdu.
5. **The evidence is synthetic and circular.** Intents and queries come from the same LLM answer
   (Groq: gpt-oss-120b/20b, qwen3.8-27b). Urdu and Roman Urdu are parallel versions of one English source.
   64 "Roman Urdu" replies are plain English. Only 23 human-written Roman/Urdu queries exist (Task A).
   The ranking needs confirming on human-written queries before publication (`gaps_and_next_steps.md`).

## File index

| File | What it is |
|---|---|
| `00_repo_map.md` | Step 1: where scenarios, IR code, results and generation scripts live; how data was generated; how to run the repo's evaluation |
| `methods.md` | Step 3: every method with model ids and revisions, preprocessing, transliteration rules, hyperparameters, file paths; tasks and metrics |
| `analysis.md` | Step 5: ranking across scripts and splits, error analysis (category counts + 48 sampled failures), confusion pairs, threats to validity |
| `gaps_and_next_steps.md` | Step 6: what the paper still needs, with a concrete plan for each gap, and the MISSING items |
| **data/** | Step 2 (copies and derived files; the repo was only read) |
| `data/intents.csv` | 386 intents: id (`scenario::step`), scenario, canonical goal in English / Urdu / Roman Urdu, exemplar reply, provenance |
| `data/queries.csv` | 2,407 queries: Task B replies (Roman + Urdu, standard + rule-noisy, with gold intent, source model, flags) and the 79 Task A queries (graded gold scenarios) |
| `data/scenarios.csv` | 113 scenarios (Task A documents) with title/summary in 3 forms and provenance |
| `data/data_stats.md` | counts, queries per intent, per-script lengths, vocabulary overlap, Roman Urdu spelling variants, provenance (which text is LLM-generated, by which model) |
| `data/roman_english_audit.csv` | manual audit of the 103 Roman queries the heuristic flags as English (64 English, 39 false positives) |
| **results/** | Step 4 |
| `results/existing_repo/` | unchanged copies of the repo's committed results (`search_results.md`, `model_comparison.md`, `recommend_results.md`, `IR_Module.*`, `search_queries.yaml`) |
| `results/taskA_reproduction_check.md` | the repo's numbers re-computed with its own code: max difference 0.000 |
| `results/taskA_summary.{md,csv}`, `taskA_bootstrap.csv`, `taskA_per_query.csv` | Task A (human queries) for all methods, by query type: Hit@1, Hit@5, MRR@10, R@10, nDCG@10 + bootstrap vs the app |
| `results/taskB_headline.md` | Task B R@1 / MRR, all methods × all cells (primary setting) |
| `results/taskB_clean_summary.{md,csv}` | Task B after dropping 64 English + 13 invalid-gold queries; bootstrap vs BM25F |
| `results/gpt20b_label_check.md`, `gpt20b_suspect_labels.csv` | screening of gpt-oss-20b gold labels (rule validated on the Gemini 200; weak) |
| `results/intent_types.csv`, `taskB_by_intent_type.md` | 386 steps grouped into 40 intent types; R@1 and type accuracy per type |
| `results/prf_summary.{md,csv}`, `figures/prf_by_method.png` | **Accuracy, precision, recall, F1** (+MRR) for all 24 methods incl. the FYP's 14 classical IR models (`[classical]`), Task A and every Task B cell |
| `results/taskB_summary.{md,csv}` | Task B full tables: R@1, R@5, R@10, MRR, within-scenario R@1; both settings; all and Roman-clean subsets |
| `results/taskB_roman_manual_clean.md` | Roman cells without the 64 manually confirmed English queries |
| `results/taskB_bootstrap.{md,csv}` | paired bootstrap (1000 resamples) on R@1 and MRR: each method vs BM25, best vs runner-up |
| `results/taskB_per_query.csv` | every query × method × cell: rank, within-scenario rank, top-1, ms |
| `results/latency.md`, `taskB_embed_encode_latency.csv`, `embedding_models.csv` | per-query latency; model ids, revisions, dims |
| `results/error_categories.csv`, `error_analysis_sample.csv`, `confusion_pairs.csv`, `confusion_step_ids.csv`, `intent_step_id_sharing.csv` | inputs to the error analysis |
| `results/logs/` | console logs of the runs |
| **figures/** | |
| `figures/taskB_MRR_by_method_and_script.png`, `taskB_R1_by_method_and_script.png` | bar charts: metric per method × script/cell |
| `figures/taskB_recall_at_k.png` | Recall@k (k = 1…20) curves for five methods in four cells |
| **scripts/** | all code; it reads the repo and writes only here |
| `scripts/common.py` | loads scenarios read-only (in-memory stand-in for the pydantic loader), builds intents/queries, noise rules, Urdu→Latin skeleton transliteration, BM25, char n-grams, metrics, bootstrap |
| `scripts/export_data.py` | writes `data/*` |
| `scripts/run_taskA.py` | reproduction check + Task A per-query results |
| `scripts/run_taskB.py` | Task B per-query results (all methods, settings, cells) + encode latency |
| `scripts/embed.py` | sentence-transformers wrapper (offline, cached vectors) |
| `scripts/summarize.py` | tables, bootstrap, latency, figures |
| `scripts/analyze.py` | error categories, sample, confusion pairs |
| `scripts/manual_audit.py` | records the manual English audit and the clean subset |
| `scripts/download_models.sh` | fetches the two embedding models (pinned commits) into `models/` |
| (local only) `.venv/` 221 MB, `models/` 933 MB, `cache/` 40 MB | isolated Python env, model weights, cached vectors; safe to delete and rebuild |

### Scaled set: 228 scenarios (113 selection + 115 held out)

| File | What it is |
|---|---|
| `scenarios_228/`, `scenarios_new115/`, `results/scale/split_ids.csv` | scenarios and the split of each scenario id |
| `results/scale/fusion_config.json` | frozen pool and language routes, selected on the 113 scenarios |
| `results/scale/<set>_per_query.csv`, `<set>_best.md` | run files and summary for `s113`, `new115`, `s228` (`scripts/eval_3lang.py`) |
| `results/scale/new115_significance.{csv,md}` | paired bootstrap by scenario, merged model against simpler systems (`scripts/scale_significance.py`) |
| `results/scale/s228_latency.{csv,md}` | median and p95 latency against the 3 s budget (`scripts/scale_latency.py`) |
| `results/scale/new115_overlap.md` | held-out replies that also occur in the 113 scenarios (`scripts/scale_overlap.py`) |
| `human_study/` | protocol, consent text and blank sheets; **no human replies collected yet** |

## Reproduce

Requirements: Python 3.14 with numpy, scipy, matplotlib, pyyaml, torch (CPU), as installed on this
machine. Nothing is installed into the project. All commands run from `research_paper/`.

```bash
# 0. isolated env (inherits system numpy/torch) + embedding library, and the two models (~940 MB, free)
py -3.14 -m venv --system-site-packages .venv
.venv/Scripts/python -m pip install sentence-transformers        # 5.x; transformers 6.x
bash scripts/download_models.sh intfloat/multilingual-e5-small &
bash scripts/download_models.sh sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2

export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1   # no __pycache__ inside the repo
# 1. data exports + statistics                                   (seconds)
.venv/Scripts/python -B scripts/export_data.py
# 2. Task B, all methods                                          (~12 min CPU)
.venv/Scripts/python -B scripts/run_taskB.py                     # --no-embed: lexical only, no models needed
# 3. Task A + reproduction check of the repo's committed numbers  (~1 min)
.venv/Scripts/python -B scripts/run_taskA.py
# 4. tables, bootstrap, latency, figures                          (~1 min)
.venv/Scripts/python -B scripts/summarize.py
# 5. error analysis and manual-audit subset
.venv/Scripts/python -B scripts/analyze.py
.venv/Scripts/python -B scripts/cleanup_and_types.py           # clean-up, 20b label check, 40 intent types
.venv/Scripts/python -B scripts/prf.py                          # accuracy / precision / recall / F1 + figure
.venv/Scripts/python -B scripts/manual_audit.py
```

Which command produces which result: `data/*` ← 1; `taskB_per_query.csv`, `latency` inputs,
`embedding_models.csv` ← 2; `taskA_per_query.csv`, `taskA_reproduction_check.md` ← 3; every
`*_summary*`, `*_bootstrap*`, `taskB_headline.md`, `latency.md`, `figures/*` ← 4;
`error_*`, `confusion_*`, `intent_step_id_sharing.csv` ← 5a; `roman_english_audit.csv`,
`taskB_roman_manual_clean.md` ← 5b. Randomness is seeded (noise 13, bootstrap 7, sample 11), so
reruns give identical numbers. Latency varies with the machine.

The repo's own evaluation can also be run in its own environment
(`cd QADAM-BACKEND && .venv/bin/python -m scripts.eval_search`). Do **not** pass `--report`, which
overwrites `evaluation/*.md`.

## Provenance and honesty notes
- Nothing here is invented: every number is produced by the scripts above from the repo's files.
  Values that could not be obtained are marked **MISSING** with a reason (`gaps_and_next_steps.md` §11).
- No paid API was called and no GPU was used. The two embedding models were downloaded free from Hugging Face.
- No secrets were read: `.env` files were not opened.
