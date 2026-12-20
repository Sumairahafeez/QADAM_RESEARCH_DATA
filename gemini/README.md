# Gemini cross-model test set and LLM re-annotation [NEW]

Addresses gaps §1 (independent test queries) and §4 (second annotation) with an LLM from a
**different model family** (Gemini) than the one that wrote the intents (Groq: gpt-oss, qwen).
This is a cross-model synthetic check, **not** a human test set and **not** human
inter-annotator agreement. Describe it that way in the paper.

## Files

| File | What it is |
|---|---|
| `prompt1_batch_01..12.txt` | Prompt 1 + input: write replies for every intent from the **English goal only** (no Urdu/Roman goal, no example replies, so no shared wording). 3 personas × Roman + Urdu |
| `out_prompt1_01..12.json` | Gemini's answers: 2,316 replies (386 intents × 3 personas × 2 scripts) + 226 search queries |
| `prompt2_batch_01..08.txt` | Prompt 2 + input: blind re-labelling of 200 existing Task B queries (1 per intent, 100 Roman / 100 Urdu), gold hidden |
| `out_prompt2_01..08.json` | Gemini's labels: best step, also-acceptable steps, language, naturalness, confidence |
| `prompt2_answer_key.csv` | Gold labels for the 200 (never given to Gemini) |

Personas: P1 casual student texter, P2 standard spelling, P3 older person with phonetic spelling.
Generation: Gemini app, fresh chat for prompt 2 (never saw prompt 1). Record the exact model
version and date in the paper.

## Results

- `results/gemini/summary.md`: all 9 methods on the Gemini queries vs the original queries
  (re-run in the same process), per persona, both settings, paired bootstrap.
- `results/gemini/annotation_agreement.md`: Gemini vs gold, Cohen's κ, disagreements,
  language / naturalness labels.

Headline (setting `goal+ex`, MRR, Gemini / original):
- Ranking holds: Roman → char n-gram best (0.325 / 0.451), now significantly above BM25F
  (p = 0.004); Urdu → mE5-small best (0.306 / 0.509); cross-script → Translit+BM25 needed.
- All scores drop by a third to a half (circularity inflated the original numbers; Urdu lexical
  −55%). mE5 on Roman is worse than before (−0.107 vs BM25), and fusing it hurts Roman.
- Phonetic spelling (P3) costs BM25F ≈ 0.21 MRR, 3× the rule-noise loss.
- Re-annotation: 91.5% agreement, κ = 0.887. 13 of 17 disagreements are gold-label errors
  where the reply *answers* the goal instead of *doing* it (wrong speaker role), all in
  gpt-oss-20b scenarios.

## Reproduce

```bash
cd QADAM_RESEARCH_DATA
export QADAM_BACKEND=~/path/to/QADAM-BACKEND   # at commit 06f61e1; default: ../QADAM-BACKEND
python3 -I -B scripts/make_gemini_batches.py    # regenerate the prompt files (seed 21)
python3 -I -B scripts/check_gemini_output.py    # validate out_prompt1_*.json
python3 -I -B scripts/score_annotation.py       # κ and agreement from out_prompt2_*.json
.venv/bin/python -B scripts/run_gemini.py       # all 9 methods (~25 min CPU, needs models/)
```
