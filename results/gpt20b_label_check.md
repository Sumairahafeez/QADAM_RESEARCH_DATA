# gpt-oss-20b label check

Flag = the gold step is not ranked first *within its own scenario* by both BM25F (app) and mE5-small (goal-only setting, so exemplars are included; mixed index, standard spelling). It is a screening rule, not a label.

## Validation on the 200 Gemini-annotated queries (English removed)

Gemini disagrees with gold: 17; flagged 5 (recall 0.29). Gemini agrees: 168; flagged 29 (false-alarm rate 0.17). Precision 0.15.

## Flag rate by source (all clean queries)

| Source | n | flagged | rate |
|---|---:|---:|---:|
| groq-synthetic:openai/gpt-oss-120b | 613 | 117 | 0.191 |
| groq-synthetic:openai/gpt-oss-20b | 515 | 89 | 0.173 |
| groq-synthetic:qwen/qwen3.8-27b | 92 | 8 | 0.087 |
| groq-synthetic:unrecorded | 12 | 1 | 0.083 |
| handwritten | 52 | 35 | 0.673 |
| handwritten-template | 191 | 102 | 0.534 |

## gpt-oss-20b scenarios (45), by flag rate

| Scenario | queries | flagged | rate |
|---|---:|---:|---:|
| soda_1662305 | 12 | 8 | 0.67 |
| soda_4540116 | 12 | 8 | 0.67 |
| soda_663923 | 11 | 7 | 0.64 |
| soda_4279058 | 15 | 7 | 0.47 |
| soda_1940559 | 16 | 7 | 0.44 |
| soda_3055896 | 12 | 5 | 0.42 |
| soda_5741593 | 10 | 4 | 0.40 |
| soda_53542 | 16 | 6 | 0.38 |
| soda_780164 | 9 | 3 | 0.33 |
| soda_3556217 | 6 | 2 | 0.33 |
| soda_853441 | 16 | 5 | 0.31 |
| soda_2942579 | 8 | 2 | 0.25 |
| soda_4694001 | 12 | 3 | 0.25 |
| soda_5186067 | 12 | 3 | 0.25 |
| soda_5277441 | 8 | 2 | 0.25 |
| soda_3905449 | 14 | 3 | 0.21 |
| soda_3835946 | 11 | 2 | 0.18 |
| soda_1936875 | 12 | 2 | 0.17 |
| soda_2146390 | 12 | 2 | 0.17 |
| soda_1417467 | 15 | 2 | 0.13 |
| soda_5181630 | 15 | 2 | 0.13 |
| soda_5656082 | 8 | 1 | 0.12 |
| soda_4399330 | 12 | 1 | 0.08 |
| soda_5266040 | 12 | 1 | 0.08 |
| soda_224613 | 16 | 1 | 0.06 |
| soda_1289457 | 12 | 0 | 0.00 |
| soda_1669400 | 12 | 0 | 0.00 |
| soda_1730001 | 6 | 0 | 0.00 |
| soda_1904649 | 10 | 0 | 0.00 |
| soda_2243333 | 15 | 0 | 0.00 |
| soda_2322221 | 11 | 0 | 0.00 |
| soda_2557598 | 8 | 0 | 0.00 |
| soda_2794636 | 12 | 0 | 0.00 |
| soda_2874948 | 11 | 0 | 0.00 |
| soda_3114782 | 8 | 0 | 0.00 |
| soda_3246856 | 12 | 0 | 0.00 |
| soda_3694672 | 8 | 0 | 0.00 |
| soda_4994667 | 12 | 0 | 0.00 |
| soda_5153261 | 12 | 0 | 0.00 |
| soda_5181068 | 12 | 0 | 0.00 |
| soda_6001878 | 12 | 0 | 0.00 |
| soda_6321361 | 12 | 0 | 0.00 |
| soda_73280 | 12 | 0 | 0.00 |
| soda_1012191 | 8 | 0 | 0.00 |
| soda_499461 | 8 | 0 | 0.00 |

83 flagged gpt-oss-20b queries outside the Gemini sample are listed in `results/gpt20b_suspect_labels.csv`. They are NOT removed from the clean set.

**Conclusion:** the screening rule is too weak to clean labels (see validation above); it also flags gpt-oss-20b no more often than gpt-oss-120b. A real check of the other gpt-oss-20b queries needs a second annotator (human, or the Gemini pass in `scripts/run_gemini.py`, which is an API call and was not run here).
