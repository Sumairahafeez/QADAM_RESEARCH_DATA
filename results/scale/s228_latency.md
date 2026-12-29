# Per-reply latency, s228 (228 scenarios, 785 intents)

CPU only (AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD, 6 torch threads, Python 3.14.3); one reply at a time; index build and model loading excluded; stages run one after another. 2250 gold ranks checked against the evaluation: all equal.

| System | Language | n | Median ms | p95 ms | Max ms | p95 as share of 3 s budget |
|---|---|---:|---:|---:|---:|---:|
| Language-routed fusion | English | 250 | 69.1 | 105.0 | 189.0 | 3.5% |
| Language-routed fusion | Roman Urdu | 250 | 39.3 | 57.7 | 97.5 | 1.9% |
| Language-routed fusion | Urdu | 250 | 91.7 | 202.0 | 496.5 | 6.7% |
| Language-routed fusion | All | 750 | 69.3 | 158.3 | 496.5 | 5.3% |
| Three-way fusion | English | 250 | 88.0 | 188.2 | 305.7 | 6.3% |
| Three-way fusion | Roman Urdu | 250 | 96.7 | 207.8 | 282.8 | 6.9% |
| Three-way fusion | Urdu | 250 | 93.4 | 209.3 | 499.7 | 7.0% |
| Three-way fusion | All | 750 | 92.3 | 205.7 | 499.7 | 6.9% |
| BM25F+mE5-small | English | 250 | 50.8 | 144.6 | 252.9 | 4.8% |
| BM25F+mE5-small | Roman Urdu | 250 | 57.2 | 168.3 | 215.9 | 5.6% |
| BM25F+mE5-small | Urdu | 250 | 56.7 | 165.7 | 369.7 | 5.5% |
| BM25F+mE5-small | All | 750 | 55.0 | 161.5 | 369.7 | 5.4% |
| mE5-small | English | 250 | 35.4 | 58.5 | 117.8 | 1.9% |
| mE5-small | Roman Urdu | 250 | 35.9 | 53.8 | 93.2 | 1.8% |
| mE5-small | Urdu | 250 | 35.3 | 47.2 | 144.2 | 1.6% |
| mE5-small | All | 750 | 35.4 | 53.9 | 144.2 | 1.8% |
| BM25F (app) | English | 250 | 13.8 | 101.3 | 211.1 | 3.4% |
| BM25F (app) | Roman Urdu | 250 | 18.2 | 131.4 | 159.9 | 4.4% |
| BM25F (app) | Urdu | 250 | 20.4 | 120.3 | 297.7 | 4.0% |
| BM25F (app) | All | 750 | 17.3 | 117.9 | 297.7 | 3.9% |
