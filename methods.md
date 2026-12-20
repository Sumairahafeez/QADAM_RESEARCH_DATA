# Methods

Two retrieval tasks are reported. Every method is marked **[REPO]** if it is the project's
own code, or **[NEW]** if it was built for this paper in `research_paper/scripts/` without
changing the project.

## Tasks

**Task A: scenario search [REPO test collection].** 79 team-written queries
(`QADAM-BACKEND/evaluation/search_queries.yaml`; 40 English, 17 Roman Urdu, 6 Urdu script,
5 English typos, 4 half-typed, 7 vocabulary-mismatch) with graded judgments (2 = exact,
1 = related) over the 113 scenarios. This is the only human-written query set in the repo.

**Task B: cross-script intent retrieval [NEW benchmark derived from repo data].**
- *Intent* = one scenario step (386 intents in 113 scenarios). Canonical text = the step
  `goal` in English, Roman Urdu and Urdu (`data/intents.csv`).
- *Query* = a participant reply written for that step (`example_reply` + `suggested_replies`,
  deduplicated), in its Roman Urdu or Urdu form. Gold = the step it was written for.
- Global retrieval: rank all 386 intents. Also reported: *within-scenario R@1*, the top-1
  among the 2–4 steps of the query's own scenario (the in-session situation).
- Settings:
  - **`goal+ex` (primary):** intent document = goal + one exemplar reply (the first suggested
    reply, which equals `example_reply` in 379/386 steps). Queries = the *other* replies (390
    per script), so no query occurs in its own document.
  - **`goal`:** intent document = goal only. Queries = all distinct replies (776 per script).
- Index views: `all` = en + roman_ur + ur concatenated (as the app indexes scenarios);
  `roman` = Roman Urdu only; `urdu` = Urdu script only.
- Cells: **mixed** (view `all`, Roman or Urdu queries); **within-script** (roman→roman,
  urdu→urdu); **cross-script** (roman→urdu: Roman query, intents indexed only in Urdu script;
  urdu→roman: the reverse). Every Roman cell is repeated with the **noisy** split.
- Noisy split [NEW]: `common.perturb`, seed 13. Each Latin word of ≥ 3 letters is changed
  with probability 0.5 by one random rule: aa↔a, ee↔i, oo↔u, final e↔ay, ai→ay|e, chh→ch,
  kh→k, bh→b, ph→f, q→k, w↔v, or an interior vowel drop (kitne→ktne). Variants with a tripled
  letter are rejected. 734/776 queries change; 43.5% of Latin words change.

## Methods

### 1. BM25 [REPO code, plain configuration]
- Code: `QADAM-BACKEND/app/search/scenarios.py::ScenarioIndex`, called with
  `weights={"goals": 1.0}`, `prefix=False`, `fuzzy=False`. The goal and exemplar text of all
  indexed forms go into one field (`research_paper/scripts/run_taskB.py::fake_scenario`).
- Formula (app): ptf = tf / (1 − b + b·|d|/avg|d|); score = Σ_t IDF(t)·ptf·(k1+1)/(ptf+k1);
  IDF = ln(1 + (N − df + 0.5)/(df + 0.5)); each query term is counted once.
- **k1 = 0.5, b = 0.75** (app defaults, `SEARCH_K1`/`SEARCH_B`; README: tuned on SODA dev
  queries). Not re-tuned here.
- Preprocessing (`normalize`, `words`, `term`): NFKC + casefold; Urdu diacritics
  U+064B–U+0670, U+065F, U+06EA–U+06ED removed; ي/ى→ی, ك→ک, ه→ہ; tokens `\w+`; tokens
  shorter than 2 dropped. ASCII tokens: English stop list (`app/search/text.py`, ~190 words)
  + Roman Urdu stop list (24 words), Porter stem, then repeated letters collapsed
  (`dukaan`→`dukan`). Urdu tokens: Urdu stop list (17 words), no stemming.
- No transliteration: Urdu-script and Latin tokens can never match each other.

### 2. BM25F (app) [REPO, production configuration]
- `ScenarioIndex(...)` with the app defaults: field weights goals 1.5, replies 1.0 (in Task B
  the goal is in `goals` and the exemplar in `replies`; Task A uses all six fields: title 3,
  summary 2, character 1.5, goals 1.5, replies 1, lines 0.5), k1 = 0.5, b = 0.75,
  **prefix expansion** (weight 0.7, ≤ 20 expansions) and **edit-distance typo matching**
  (weight 0.6; distance ≤ 1 for words of ≤ 4 letters, else ≤ 2, compared with repeated
  letters collapsed). "Did you mean" is not applied, as in the repo's own evaluation.

### 3. Transliteration + BM25 [NEW]
- Code: `research_paper/scripts/common.py::skeleton`, `skeleton_terms`, `BM25`.
- Rule-based **Urdu-script → Latin consonant skeleton**, applied to queries and documents in
  both scripts so they meet in one key space. Urdu letters map to one Latin consonant class
  each (ب b, پ p, ت/ٹ/ط t, ث/س/ص s, ج j, چ c, خ x, د/ڈ d, ذ/ز/ض/ظ/ژ z, ر/ڑ r, ش S, غ/گ g,
  ف f, ق/ک k, ل l, م m, ن/ں n). Vowel letters and h-like letters are dropped (ا آ ع ء ئ ؤ
  و ی ے ہ ھ ح), because short vowels are not written in Urdu. Roman Urdu: kh→x, sh→S, ch→c,
  gh→g, zh→z, q→k, ph→p; then a e i o u h y w v are dropped. Both scripts keep a word-initial
  vowel as `a` and collapse repeats. Examples: کتنے/kitne/kitnay/ktne → `ktn`,
  شکریہ/shukriya → `Skr`, خریدنا/khareedna → `xrdn`. Skeletons of the app's Roman and Urdu
  stop words, and skeletons shorter than 2, are dropped.
- Ranking: plain single-field BM25 with the app's formula, **k1 = 0.5, b = 0.75** (not tuned).
- The skeleton is lossy: it also merges different words (`baat`/`bohat` → `bt`). See
  `data/data_stats.md` and the "transliteration-collision" error category.

### 4. Character n-gram TF-IDF [NEW, extra lexical baseline]
- `common.CharNgram`: character 3–5-grams within word boundaries (padded with spaces) after
  the app's `normalize`. Latin words have repeated letters collapsed first. Weights
  (1+ln tf)·(ln((1+N)/(1+df))+1), L2-normalised, cosine. No transliteration.

### 5. Multilingual sentence embeddings [NEW]
- Code: `research_paper/scripts/embed.py`; CPU, sentence-transformers 5.27.1, transformers
  6.3.0, torch 2.11.0+cpu, Python 3.14 (isolated venv `research_paper/.venv`).
- Models (downloaded by `scripts/download_models.sh`, pinned commit in
  `research_paper/models/<id>/REVISION`; also in `results/embedding_models.csv`):

  | Name | Hugging Face id | Dim | Max tokens | Prefixes |
  |---|---|---:|---:|---|
  | MiniLM-L12 (multilingual) | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 384 | 128 | none |
  | mE5-small | intfloat/multilingual-e5-small | 384 | 512 | `query: ` / `passage: ` |

  Pinned revisions: MiniLM `e8f8c211226b894fcb81acc59f3b34ba3efd5f42`, mE5-small
  `614241f622f53c4eeff9890bdc4f31cfecc418b3`. Dim and max tokens are read from the loaded models
  (`results/embedding_models.csv`). Query encoding takes ≈ 30 ms per query on CPU (`results/latency.md`).
- Vectors are L2-normalised; similarity = cosine. **Multi-vector documents:** each indexed form
  of the goal (and of the exemplar in `goal+ex`) is embedded separately, and an intent's score
  is the **maximum** cosine over its passages. In Task A the passages are the title, summary,
  step goals and example/suggested replies in each form, max-pooled per scenario. No
  fine-tuning, no text normalisation beyond what the tokenizer does.

### 6. Hybrid: Reciprocal Rank Fusion [NEW]
- score(d) = Σ_methods 1/(60 + rank_m(d)), k = 60 (Cormack et al., 2009), no tuned weights.
  A lexical method contributes only for documents it retrieved (score > 0).
- Three fixed combinations, chosen before looking at results: BM25F(app)+mE5-small,
  Translit+BM25+mE5-small, BM25F(app)+MiniLM.

### Repo methods only in Task A
The repo's own `scripts/eval_search.py` and `scripts/eval_models.py` rankers (Field BM25,
BM25 one field, TF-IDF cosine, and the 16 classical models) are imported unchanged. Rankers
from `eval_models` return top-10 lists, so MRR is cut at 10 for every method in Task A.

### Not evaluated
- The app's keyword step judge (`judge_step`). Its `success_keywords` were augmented by the
  generator so that every suggested reply passes its step, so testing it on these replies
  would be circular. It is also a yes/no check, not a ranking.
- The LLM step judge (needs a paid/hosted LLM call per pair).
- The SODA dialogue index (English only).

## Metrics and statistics
- **R@k** (Task B: gold intent in top k; single gold, so Recall@k = Hit@k), k = 1, 5, 10;
  **MRR** over the full ranking (an intent with lexical score 0 counts as not retrieved, RR = 0).
- Task A: Hit@1, Hit@5 (a grade ≥ 1 scenario in the top k), MRR@10, and the repo's R@10 and
  graded nDCG@10.
- Ties: equal scores are broken by library order, as the app does.
- **Paired bootstrap**, 1000 resamples over queries (numpy `default_rng(7)`), on R@1 and MRR:
  mean difference, 95% percentile CI, two-sided p = 2·min(P(Δ* ≤ 0), P(Δ* ≥ 0)). Each method is
  compared with BM25, and the best method with the runner-up (by MRR) in each cell. No
  multiple-comparison correction is applied; use p < 0.005 as a conservative threshold.
- **Latency:** wall-clock `time.perf_counter` per query, single process, CPU (see
  `results/latency.md` for the machine). Embedding query encoding is measured separately at
  batch size 1. Index building is excluded.
