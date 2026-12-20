# Task B, Roman cells without the manually confirmed English queries

64 of the 776 Roman replies are fully English (manual audit, `data/roman_english_audit.csv`); they and their noisy versions are removed here.

| Setting | Cell | Method | n | R@1 | R@5 | MRR |
|---|---|---|---:|---:|---:|---:|
| goal+ex | mixed: roman | BM25 | 358 | 0.349 | 0.520 | 0.431 |
| goal+ex | mixed: roman | BM25F (app) | 358 | 0.358 | 0.536 | 0.438 |
| goal+ex | mixed: roman | Translit+BM25 | 358 | 0.299 | 0.455 | 0.374 |
| goal+ex | mixed: roman | Char n-gram TF-IDF | 358 | 0.360 | 0.539 | 0.450 |
| goal+ex | mixed: roman | MiniLM-L12 (multilingual) | 358 | 0.193 | 0.288 | 0.246 |
| goal+ex | mixed: roman | mE5-small | 358 | 0.288 | 0.453 | 0.371 |
| goal+ex | mixed: roman | Hybrid RRF: BM25F(app)+mE5-small | 358 | 0.352 | 0.531 | 0.446 |
| goal+ex | mixed: roman | Hybrid RRF: Translit+BM25+mE5-small | 358 | 0.346 | 0.522 | 0.431 |
| goal+ex | mixed: roman | Hybrid RRF: BM25F(app)+MiniLM | 358 | 0.249 | 0.422 | 0.337 |
| goal+ex | mixed: roman-noisy | BM25 | 358 | 0.296 | 0.422 | 0.358 |
| goal+ex | mixed: roman-noisy | BM25F (app) | 358 | 0.310 | 0.492 | 0.395 |
| goal+ex | mixed: roman-noisy | Translit+BM25 | 358 | 0.302 | 0.455 | 0.376 |
| goal+ex | mixed: roman-noisy | Char n-gram TF-IDF | 358 | 0.335 | 0.511 | 0.421 |
| goal+ex | mixed: roman-noisy | MiniLM-L12 (multilingual) | 358 | 0.112 | 0.204 | 0.164 |
| goal+ex | mixed: roman-noisy | mE5-small | 358 | 0.215 | 0.366 | 0.298 |
| goal+ex | mixed: roman-noisy | Hybrid RRF: BM25F(app)+mE5-small | 358 | 0.310 | 0.500 | 0.403 |
| goal+ex | mixed: roman-noisy | Hybrid RRF: Translit+BM25+mE5-small | 358 | 0.316 | 0.503 | 0.405 |
| goal+ex | mixed: roman-noisy | Hybrid RRF: BM25F(app)+MiniLM | 358 | 0.184 | 0.349 | 0.279 |
| goal+ex | roman->roman | BM25 | 358 | 0.358 | 0.511 | 0.432 |
| goal+ex | roman->roman | BM25F (app) | 358 | 0.346 | 0.525 | 0.429 |
| goal+ex | roman->roman | Translit+BM25 | 358 | 0.304 | 0.464 | 0.378 |
| goal+ex | roman->roman | Char n-gram TF-IDF | 358 | 0.360 | 0.525 | 0.442 |
| goal+ex | roman->roman | MiniLM-L12 (multilingual) | 358 | 0.193 | 0.279 | 0.243 |
| goal+ex | roman->roman | mE5-small | 358 | 0.279 | 0.447 | 0.363 |
| goal+ex | roman->roman | Hybrid RRF: BM25F(app)+mE5-small | 358 | 0.355 | 0.517 | 0.441 |
| goal+ex | roman->roman | Hybrid RRF: Translit+BM25+mE5-small | 358 | 0.332 | 0.522 | 0.423 |
| goal+ex | roman->roman | Hybrid RRF: BM25F(app)+MiniLM | 358 | 0.254 | 0.416 | 0.337 |
| goal+ex | roman-noisy->roman | BM25 | 358 | 0.296 | 0.422 | 0.358 |
| goal+ex | roman-noisy->roman | BM25F (app) | 358 | 0.310 | 0.489 | 0.391 |
| goal+ex | roman-noisy->roman | Translit+BM25 | 358 | 0.307 | 0.464 | 0.381 |
| goal+ex | roman-noisy->roman | Char n-gram TF-IDF | 358 | 0.330 | 0.508 | 0.417 |
| goal+ex | roman-noisy->roman | MiniLM-L12 (multilingual) | 358 | 0.112 | 0.196 | 0.162 |
| goal+ex | roman-noisy->roman | mE5-small | 358 | 0.212 | 0.372 | 0.291 |
| goal+ex | roman-noisy->roman | Hybrid RRF: BM25F(app)+mE5-small | 358 | 0.291 | 0.486 | 0.388 |
| goal+ex | roman-noisy->roman | Hybrid RRF: Translit+BM25+mE5-small | 358 | 0.302 | 0.503 | 0.399 |
| goal+ex | roman-noisy->roman | Hybrid RRF: BM25F(app)+MiniLM | 358 | 0.184 | 0.346 | 0.276 |
| goal+ex | roman->urdu | BM25 | 358 | 0.020 | 0.025 | 0.022 |
| goal+ex | roman->urdu | BM25F (app) | 358 | 0.020 | 0.025 | 0.022 |
| goal+ex | roman->urdu | Translit+BM25 | 358 | 0.207 | 0.399 | 0.293 |
| goal+ex | roman->urdu | Char n-gram TF-IDF | 358 | 0.022 | 0.031 | 0.027 |
| goal+ex | roman->urdu | MiniLM-L12 (multilingual) | 358 | 0.056 | 0.120 | 0.098 |
| goal+ex | roman->urdu | mE5-small | 358 | 0.123 | 0.240 | 0.190 |
| goal+ex | roman->urdu | Hybrid RRF: BM25F(app)+mE5-small | 358 | 0.123 | 0.243 | 0.190 |
| goal+ex | roman->urdu | Hybrid RRF: Translit+BM25+mE5-small | 358 | 0.193 | 0.388 | 0.291 |
| goal+ex | roman->urdu | Hybrid RRF: BM25F(app)+MiniLM | 358 | 0.059 | 0.131 | 0.103 |
| goal+ex | roman-noisy->urdu | BM25 | 358 | 0.017 | 0.022 | 0.020 |
| goal+ex | roman-noisy->urdu | BM25F (app) | 358 | 0.020 | 0.025 | 0.022 |
| goal+ex | roman-noisy->urdu | Translit+BM25 | 358 | 0.209 | 0.402 | 0.296 |
| goal+ex | roman-noisy->urdu | Char n-gram TF-IDF | 358 | 0.022 | 0.031 | 0.027 |
| goal+ex | roman-noisy->urdu | MiniLM-L12 (multilingual) | 358 | 0.028 | 0.070 | 0.057 |
| goal+ex | roman-noisy->urdu | mE5-small | 358 | 0.117 | 0.207 | 0.173 |
| goal+ex | roman-noisy->urdu | Hybrid RRF: BM25F(app)+mE5-small | 358 | 0.115 | 0.209 | 0.171 |
| goal+ex | roman-noisy->urdu | Hybrid RRF: Translit+BM25+mE5-small | 358 | 0.190 | 0.349 | 0.277 |
| goal+ex | roman-noisy->urdu | Hybrid RRF: BM25F(app)+MiniLM | 358 | 0.034 | 0.087 | 0.066 |
