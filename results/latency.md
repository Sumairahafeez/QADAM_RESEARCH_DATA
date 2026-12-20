# Latency per query (Task B, setting `goal+ex`, mixed index of 386 intents, Roman queries)

Machine: AMD64 Family 25 Model 80 Stepping 0, AuthenticAMD (12 logical cores), Windows, Python 3.14.3, CPU only. Single process, one query at a time. *Scoring* = time to score all intents for one query (embeddings: one matrix-vector product over pre-encoded intents; hybrids: both components + fusion, with the query embedding already computed). *Encode* = sentence-transformers encode of one query, batch size 1, median of 50. Index build time is excluded.

| Method | Scoring median ms | Scoring mean ms | + query encode (median ms) | Total median ms |
|---|---:|---:|---:|---:|
| BM25 | 3.776 | 3.695 | 0.0 | 3.78 |
| BM25F (app) | 10.093 | 32.287 | 0.0 | 10.09 |
| Translit+BM25 | 0.318 | 0.363 | 0.0 | 0.32 |
| Char n-gram TF-IDF | 2.860 | 2.960 | 0.0 | 2.86 |
| MiniLM-L12 (multilingual) | 0.281 | 0.295 | 29.9 | 30.16 |
| mE5-small | 0.263 | 0.268 | 29.7 | 29.98 |
| Hybrid RRF: BM25F(app)+mE5-small | 10.663 | 32.820 | 29.7 | 40.38 |
| Hybrid RRF: Translit+BM25+mE5-small | 0.744 | 0.789 | 29.7 | 30.46 |
| Hybrid RRF: BM25F(app)+MiniLM | 10.193 | 32.623 | 29.9 | 40.07 |
