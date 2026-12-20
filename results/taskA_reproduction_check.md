# Task A reproduction check

Re-running the repo's own ranking code (imported unchanged, via an in-memory YAML loader in place of the pydantic one) against the committed result files.

## evaluation/search_results.md (Models table)

| System | Metric | Committed | Recomputed | |diff| |
|---|---|---:|---:|---:|
| Field BM25 (app) | P@5 | 0.481 | 0.481 | 0.000 |
| Field BM25 (app) | R@10 | 0.769 | 0.769 | 0.000 |
| Field BM25 (app) | MRR | 0.909 | 0.909 | 0.000 |
| Field BM25 (app) | nDCG@10 | 0.793 | 0.793 | 0.000 |
| Field BM25 (app) | MAP | 0.708 | 0.708 | 0.000 |
| BM25, one field | P@5 | 0.473 | 0.473 | 0.000 |
| BM25, one field | R@10 | 0.764 | 0.764 | 0.000 |
| BM25, one field | MRR | 0.909 | 0.909 | 0.000 |
| BM25, one field | nDCG@10 | 0.788 | 0.788 | 0.000 |
| BM25, one field | MAP | 0.702 | 0.702 | 0.000 |
| TF-IDF cosine | P@5 | 0.408 | 0.408 | 0.000 |
| TF-IDF cosine | R@10 | 0.679 | 0.679 | 0.000 |
| TF-IDF cosine | MRR | 0.780 | 0.780 | 0.000 |
| TF-IDF cosine | nDCG@10 | 0.686 | 0.686 | 0.000 |
| TF-IDF cosine | MAP | 0.607 | 0.607 | 0.000 |

## evaluation/model_comparison.md (whole scenario: F1@10, MAP)

| Model | Metric | Committed | Recomputed | |diff| |
|---|---|---:|---:|---:|
| Field BM25 (app) | F1@10 | 0.382 | 0.382 | 0.000 |
| Field BM25 (app) | MAP | 0.696 | 0.696 | 0.000 |
| Field BM25 (no prefix/typo) | F1@10 | 0.341 | 0.341 | 0.000 |
| Field BM25 (no prefix/typo) | MAP | 0.620 | 0.620 | 0.000 |
| Proximal nodes | F1@10 | 0.338 | 0.338 | 0.000 |
| Proximal nodes | MAP | 0.623 | 0.623 | 0.000 |
| Overlapped lists | F1@10 | 0.331 | 0.331 | 0.000 |
| Overlapped lists | MAP | 0.573 | 0.573 | 0.000 |
| BM25 | F1@10 | 0.340 | 0.340 | 0.000 |
| BM25 | MAP | 0.617 | 0.617 | 0.000 |
| Extended Boolean (p=2) | F1@10 | 0.339 | 0.339 | 0.000 |
| Extended Boolean (p=2) | MAP | 0.593 | 0.593 | 0.000 |
| Term overlap | F1@10 | 0.314 | 0.314 | 0.000 |
| Term overlap | MAP | 0.544 | 0.544 | 0.000 |
| Boolean (AND) | F1@10 | 0.190 | 0.190 | 0.000 |
| Boolean (AND) | MAP | does not rank | None | n/a |
| Fuzzy (AND) | F1@10 | 0.197 | 0.197 | 0.000 |
| Fuzzy (AND) | MAP | 0.401 | 0.401 | 0.000 |
| BIM | F1@10 | 0.333 | 0.333 | 0.000 |
| BIM | MAP | 0.596 | 0.596 | 0.000 |
| Non-overlapped lists | F1@10 | 0.329 | 0.329 | 0.000 |
| Non-overlapped lists | MAP | 0.586 | 0.586 | 0.000 |
| VSM cosine | F1@10 | 0.336 | 0.336 | 0.000 |
| VSM cosine | MAP | 0.592 | 0.592 | 0.000 |
| GVSM | F1@10 | 0.384 | 0.384 | 0.000 |
| GVSM | MAP | 0.652 | 0.652 | 0.000 |
| Fuzzy (OR) | F1@10 | 0.321 | 0.321 | 0.000 |
| Fuzzy (OR) | MAP | 0.517 | 0.517 | 0.000 |
| LSI (k=50) | F1@10 | 0.385 | 0.385 | 0.000 |
| LSI (k=50) | MAP | 0.649 | 0.649 | 0.000 |
| TF-IDF sum | F1@10 | 0.328 | 0.328 | 0.000 |
| TF-IDF sum | MAP | 0.549 | 0.549 | 0.000 |

**Largest absolute difference: 0.000** (0.000 = the committed numbers are reproduced exactly at 3 decimals).
