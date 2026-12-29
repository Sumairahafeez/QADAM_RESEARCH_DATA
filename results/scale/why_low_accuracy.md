# Why is top-1 accuracy low?

113 scenarios, 386 intents, 1118 queries; every query is ranked against ALL intents of ALL scenarios.

## The label space itself

- intents whose step id is shared with another scenario: 136 / 386 (e.g. `close_conversation` × 53)
- intents whose English goal text is word-for-word identical to another intent's: 55
- intents in the 40 coarse intent types: largest type has 24 intents

## mE5-small

| Language | Accuracy (global) | Within-scenario accuracy | Miss → same scenario, wrong step | Miss → other scenario, same step id | Miss → other scenario, same intent type | Miss → other | Lenient accuracy (same type counts) |
|---|---:|---:|---:|---:|---:|---:|---:|
| English | 0.379 | 0.882 | 0.013 | 0.077 | 0.069 | 0.462 | 0.477 |
| Roman Urdu | 0.287 | 0.817 | 0.033 | 0.095 | 0.065 | 0.521 | 0.385 |
| Urdu | 0.415 | 0.921 | 0.015 | 0.069 | 0.095 | 0.405 | 0.544 |

## Hybrid RRF: BM25F(app)+mE5-small

| Language | Accuracy (global) | Within-scenario accuracy | Miss → same scenario, wrong step | Miss → other scenario, same step id | Miss → other scenario, same intent type | Miss → other | Lenient accuracy (same type counts) |
|---|---:|---:|---:|---:|---:|---:|---:|
| English | 0.341 | 0.859 | 0.023 | 0.087 | 0.100 | 0.449 | 0.472 |
| Roman Urdu | 0.349 | 0.852 | 0.027 | 0.086 | 0.080 | 0.459 | 0.467 |
| Urdu | 0.405 | 0.882 | 0.021 | 0.082 | 0.113 | 0.379 | 0.546 |

