# Latency per query (Task B, setting `goal+ex`, mixed index of 386 intents, Roman queries)

Machine: AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (12 logical cores), Windows, Python 3.14.3, CPU only. Single process, one query at a time. *Scoring* = time to score all intents for one query (embeddings: one matrix-vector product over pre-encoded intents; hybrids: both components + fusion, with the query embedding already computed). *Encode* = sentence-transformers encode of one query, batch size 1, median of 50. Index build time is excluded.

| Method | Scoring median ms | Scoring mean ms | + query encode (median ms) | Total median ms |
|---|---:|---:|---:|---:|
| Proximal nodes [classical] | 6.194 | 6.765 | 0.0 | 6.19 |
| Overlapped lists [classical] | 2.568 | 2.784 | 0.0 | 2.57 |
| BM25 [classical] | 1.892 | 1.995 | 0.0 | 1.89 |
| Extended Boolean (p=2) [classical] | 0.465 | 0.496 | 0.0 | 0.47 |
| Term overlap [classical] | 1.012 | 1.089 | 0.0 | 1.01 |
| Boolean (AND) [classical] | 0.471 | 0.500 | 0.0 | 0.47 |
| Fuzzy (AND) [classical] | 0.312 | 0.334 | 0.0 | 0.31 |
| BIM [classical] | 1.142 | 1.249 | 0.0 | 1.14 |
| Non-overlapped lists [classical] | 2.497 | 2.740 | 0.0 | 2.50 |
| VSM cosine [classical] | 0.748 | 0.794 | 0.0 | 0.75 |
| GVSM [classical] | 37.029 | 38.903 | 0.0 | 37.03 |
| Fuzzy (OR) [classical] | 0.404 | 0.421 | 0.0 | 0.40 |
| LSI (k=50) [classical] | 0.593 | 0.612 | 0.0 | 0.59 |
| TF-IDF sum [classical] | 2.051 | 2.278 | 0.0 | 2.05 |
| BM25 | 2.554 | 2.526 | 0.0 | 2.55 |
| BM25F (app) | 6.646 | 21.608 | 0.0 | 6.65 |
| Translit+BM25 | 0.208 | 0.223 | 0.0 | 0.21 |
| Char n-gram TF-IDF | 2.848 | 3.015 | 0.0 | 2.85 |
| MiniLM-L12 (multilingual) | 0.299 | 0.312 | 29.3 | 29.63 |
| mE5-small | 0.271 | 0.269 | 35.0 | 35.23 |
| Hybrid RRF: BM25F(app)+mE5-small | 7.318 | 21.123 | 35.0 | 42.27 |
| Hybrid RRF: Translit+BM25+mE5-small | 0.664 | 0.679 | 35.0 | 35.62 |
| Hybrid RRF: BM25F(app)+MiniLM | 7.239 | 21.467 | 29.3 | 36.57 |
