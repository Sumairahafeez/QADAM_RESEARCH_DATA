# 00 — Repository map (IR-relevant parts)

Surveyed read-only on 2026-12-20. The workspace `e:\7th Sem\FYP\` holds three separate git
repositories; the workspace root itself is not a git repo. `research_paper/` lives at the
workspace root, **outside all three repos**, so none of their `git status` changes.

| Repo | Branch / HEAD at survey | Role for this paper |
|---|---|---|
| `QADAM-BACKEND/` | `main` @ `06f61e1` | scenario library, all IR code, evaluation scripts and committed results |
| `Qadam Frontend/` | `master` @ `6c3a90c` | Expo/React Native app; calls the search endpoints, has no IR logic of its own |
| `QADAM-DEPLOYMENTS/` | `main` @ `9457119` | docker-compose + nginx; mounts the SODA index into the API container. No IR code |

## Where the scenarios live

- `QADAM-BACKEND/scenarios/*.yaml`: **113 scenarios, 386 steps**, all `status: approved`.
  Schema: `app/scenarios/schema.py` (pydantic). Every participant-facing field is a
  `{en, roman_ur, ur}` object: title, summary, opening/closing line, and per step: `goal`,
  `hint`, `example_reply`, `suggested_replies[]`, `entry_line`, `fallback_line`, plus English
  `success`, `easier` and `success_keywords[]` for the step judge.
  - 3 hand-written: `kiryana_shop`, `office`, `reception`.
  - 12 `soda_<topic>.yaml` (market, restaurant, …): built by `scripts/build_soda_scenarios.py`
    from text in `scripts/soda_topics.py` (README: "written by hand"), grounded in SODA via BM25.
  - 98 `soda_<number>.yaml`: **LLM-generated** by `scripts/generate_soda_scenarios.py`.
- Loader: `app/scenarios/loader.py` (`load_dir`, YAML + pydantic validation).

## How the data was generated

The research brief describes the data as "English dialogues converted to Urdu and Roman Urdu
via Groq". The repo shows that this is close, with one important difference:

1. **mine** (`scripts/generate_soda_scenarios.py mine`, no model): from SODA (Kim et al.,
   EMNLP 2023, 1,486,896 English dialogues, CC BY 4.0, downloaded by `scripts/fetch_soda.py`)
   keep short two-person dialogues with an everyday role (cashier, waiter, boss, friend…) that
   pass two safety block-lists → 155,826 dialogues → 90,927 situations →
   `data/soda/situations.json`.
2. **generate** (LLM): one Groq chat-completion per situation (OpenAI-compatible endpoint
   `https://api.groq.com/openai/v1`, temperature 0.4, JSON answer). The prompt (`PROMPT` in the
   script) gives the English SODA dialogue and asks the model to **write a new scenario set in
   Pakistan** with every field as `{"en", "roman_ur", "ur"}`, all produced **in the same
   answer**. So Urdu and Roman Urdu are not translations of the SODA dialogue; they are
   parallel versions written together with the English, from one English source.
   Models rotate on quota: `openai/gpt-oss-120b` (45 scenarios), `openai/gpt-oss-20b` (45),
   `qwen/qwen3.8-27b` (7), one file records only "the LLM". Raw answers are cached in
   `data/soda/generated/<id>.json` (100 `.json`, 74 `.failed`).
3. **write**: schema validation, Urdu script present in `ur` and absent from `roman_ur`,
   safety words, no SODA names; missing words are added to `success_keywords` so that every
   suggested reply passes its own step.

`data/` is git-ignored: SODA raw files, the 1.9 GB dialogue index (`data/soda/index`), the
generation cache and logs exist only on this machine.

## Where the IR code lives (`QADAM-BACKEND/app/search/`)

| File | What it implements |
|---|---|
| `scenarios.py` | **Scenario search** (the method evaluated in this paper): in-memory Field BM25 (BM25F) over the trilingual scenario library; text pipeline for English (stop words + Porter), Roman Urdu (repeated-letter collapsing, small stop list), Urdu script (NFKC, diacritics removed, Arabic letter variants unified, small stop list); prefix expansion, edit-distance typo matching, "did you mean", completions, hints |
| `text.py`, `porter.py` | English pipeline (stop words, own Porter stemmer); sensitive-word list |
| `build.py`, `index.py` | **SODA dialogue index**: Field BM25 over 1.49 M English dialogues (fields narrative ×2, opening, body, closing), memory-mapped on disk. English-only: Urdu script is dropped |
| `similarity.py` | TF-IDF cosine between scenarios; MMR re-ranking (λ = 0.7) |
| `recommend.py` | content-based "recommended for you" (Rocchio-style profile, cosine, MMR) |

Related but not retrieval:
- `app/engine/practice.py::judge_step`: the **live in-session step ("intent") check**. A
  reply passes a step if it contains any `success_keywords` (whole-word regex), or, with an
  LLM configured, the LLM judges it. This is a binary per-step check, not a ranking.
- `app/engine/language.py::detect_form`: heuristic detection of Urdu / Roman Urdu / English.
- API: `app/api/v1/search.py` (`POST /search/dialogues`), scenario search via
  `GET /scenarios?search=` and `POST /scenarios/search` (`app/services/scenario_service.py`).

**Not present anywhere in the three repos** (searched for embedding, sentence-transformers,
transliteration, hybrid, LaBSE, E5, FAISS, …): no multilingual embeddings, no transliteration
module, no hybrid lexical+dense retriever, and no "intent" dataset as such. These were built
for this paper under `research_paper/scripts/` and are labelled **NEW** everywhere.

## Retrieval methods implemented in the repo

1. **Field BM25 (app)**: `ScenarioIndex` defaults: k1 = 0.5, b = 0.75, field weights title 3,
   summary 2, character 1.5, goals 1.5, replies 1, lines 0.5; prefix (×0.7) and typo (×0.6)
   expansion.
2. Variants used in the repo's evaluation: BM25 "one field" (all weights 1), TF-IDF cosine,
   and ablations (no prefix, no typo, no stemming, no Roman Urdu collapsing, fewer fields,
   spelling correction taken).
3. `scripts/eval_models.py`: 16 classical models over the same index: Boolean, Extended
   Boolean (p = 2), Fuzzy AND/OR, VSM cosine, TF-IDF sum, BIM, BM25 (k1 = 1.2), GVSM,
   LSI (k = 50), term overlap, non-overlapped/overlapped lists, proximal nodes.
4. SODA dialogue Field BM25 (English only; not part of the cross-script question).

## Where results and comparisons are stored

| File (QADAM-BACKEND) | Content | Copied to |
|---|---|---|
| `evaluation/search_queries.yaml` | the test collection: 79 team-written queries (40 en, 17 Roman Urdu, 6 Urdu, 5 typo, 4 prefix, 7 vocabulary-mismatch), graded 0/1/2 against 113 scenarios | `data/queries.csv` (task A rows) |
| `evaluation/search_results.md` | Field BM25 vs BM25 vs TF-IDF; ablations; per query type; k1/b grid; MMR | `results/existing_repo/` |
| `evaluation/model_comparison.md` | 16 classical IR models, P/R/F1@10, MAP | `results/existing_repo/` |
| `evaluation/recommend_results.md` | recommender offline evaluation | `results/existing_repo/` |
| `evaluation/IR_Module.html/.pdf` | IR course-module write-up | `results/existing_repo/` |
| `evaluation/crisis_redteam.yaml`, `scripts/eval_safety.py` | safety check evaluation (not IR) | — |

The existing results contain no Recall@1/@5 and no significance tests. The only
Urdu-script and Roman Urdu evidence is 6 + 17 queries.

## How to run the existing evaluation (from the repo README / script docstrings)

```bash
cd QADAM-BACKEND
make setup                                   # .venv with requirements (needs Python 3.12+)
.venv/bin/python -m scripts.eval_search      # tables to stdout
.venv/bin/python -m scripts.eval_models      # 16 classical models
# --report OVERWRITES evaluation/*.md: do not use it for the paper
```

This machine has no backend `.venv`, and the backend's loader needs pydantic + settings. The
paper scripts therefore import the same ranking code with an in-memory YAML loader. The
re-run reproduces every committed number exactly (`results/taskA_reproduction_check.md`).
