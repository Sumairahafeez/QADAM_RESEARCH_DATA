# Task B (goal+ex) after clean-up

Removed: 64 English Roman queries (manual audit) + 13 queries whose gold step fits no step of the scenario (Gemini 'none', all gpt-oss-20b), and their noisy versions. Paired bootstrap (1000, seed 7) of MRR vs BM25F (app); * = p < 0.05.

| Cell | Method | n (full→clean) | R@1 | R@5 | MRR full | MRR clean | Δ vs BM25F | p |
|---|---|---|---:|---:|---:|---:|---:|---:|
| mixed: roman | BM25 | 390→357 | 0.347 | 0.518 | 0.430 | **0.429** | -0.007 | 0.260 |
| mixed: roman | BM25F (app) | 390→357 | 0.356 | 0.535 | 0.437 | **0.436** | +0.000 | 1.000 |
| mixed: roman | Char n-gram TF-IDF | 390→357 | 0.359 | 0.538 | 0.451 | **0.448** | +0.012 | 0.328 |
| mixed: roman | Translit+BM25 | 390→357 | 0.297 | 0.454 | 0.371 | **0.372** | -0.064* | 0.000 |
| mixed: roman | mE5-small | 390→357 | 0.286 | 0.451 | 0.382 | **0.369** | -0.067* | 0.000 |
| mixed: roman | MiniLM-L12 (multilingual) | 390→357 | 0.190 | 0.286 | 0.272 | **0.244** | -0.192* | 0.000 |
| mixed: roman | Hybrid RRF: BM25F(app)+mE5-small | 390→357 | 0.350 | 0.529 | 0.451 | **0.445** | +0.008 | 0.500 |
| mixed: roman | Hybrid RRF: Translit+BM25+mE5-small | 390→357 | 0.345 | 0.521 | 0.438 | **0.430** | -0.006 | 0.672 |
| mixed: roman-noisy | BM25 | 390→357 | 0.294 | 0.420 | 0.361 | **0.356** | -0.038* | 0.000 |
| mixed: roman-noisy | BM25F (app) | 390→357 | 0.308 | 0.490 | 0.395 | **0.394** | +0.000 | 1.000 |
| mixed: roman-noisy | Char n-gram TF-IDF | 390→357 | 0.333 | 0.510 | 0.425 | **0.419** | +0.026 | 0.056 |
| mixed: roman-noisy | Translit+BM25 | 390→357 | 0.300 | 0.454 | 0.373 | **0.374** | -0.019 | 0.202 |
| mixed: roman-noisy | mE5-small | 390→357 | 0.213 | 0.364 | 0.314 | **0.296** | -0.098* | 0.000 |
| mixed: roman-noisy | MiniLM-L12 (multilingual) | 390→357 | 0.112 | 0.204 | 0.181 | **0.164** | -0.229* | 0.000 |
| mixed: roman-noisy | Hybrid RRF: BM25F(app)+mE5-small | 390→357 | 0.308 | 0.499 | 0.411 | **0.402** | +0.008 | 0.568 |
| mixed: roman-noisy | Hybrid RRF: Translit+BM25+mE5-small | 390→357 | 0.314 | 0.501 | 0.413 | **0.403** | +0.010 | 0.568 |
| mixed: urdu | BM25 | 390→387 | 0.364 | 0.525 | 0.435 | **0.438** | -0.003 | 0.586 |
| mixed: urdu | BM25F (app) | 390→387 | 0.364 | 0.530 | 0.438 | **0.441** | +0.000 | 1.000 |
| mixed: urdu | Char n-gram TF-IDF | 390→387 | 0.349 | 0.532 | 0.434 | **0.434** | -0.007 | 0.486 |
| mixed: urdu | Translit+BM25 | 390→387 | 0.271 | 0.442 | 0.353 | **0.355** | -0.086* | 0.000 |
| mixed: urdu | mE5-small | 390→387 | 0.413 | 0.625 | 0.509 | **0.508** | +0.067* | 0.000 |
| mixed: urdu | MiniLM-L12 (multilingual) | 390→387 | 0.375 | 0.535 | 0.461 | **0.459** | +0.018 | 0.336 |
| mixed: urdu | Hybrid RRF: BM25F(app)+mE5-small | 390→387 | 0.408 | 0.576 | 0.487 | **0.489** | +0.048* | 0.000 |
| mixed: urdu | Hybrid RRF: Translit+BM25+mE5-small | 390→387 | 0.382 | 0.537 | 0.465 | **0.467** | +0.026 | 0.082 |
| roman->urdu | BM25 | 390→357 | 0.020 | 0.025 | 0.023 | **0.022** | +0.000 | 1.000 |
| roman->urdu | BM25F (app) | 390→357 | 0.020 | 0.025 | 0.023 | **0.022** | +0.000 | 1.000 |
| roman->urdu | Char n-gram TF-IDF | 390→357 | 0.022 | 0.031 | 0.027 | **0.027** | +0.004 | 0.498 |
| roman->urdu | Translit+BM25 | 390→357 | 0.207 | 0.398 | 0.277 | **0.292** | +0.270* | 0.000 |
| roman->urdu | mE5-small | 390→357 | 0.123 | 0.238 | 0.215 | **0.190** | +0.167* | 0.000 |
| roman->urdu | MiniLM-L12 (multilingual) | 390→357 | 0.056 | 0.120 | 0.125 | **0.098** | +0.076* | 0.000 |
| roman->urdu | Hybrid RRF: BM25F(app)+mE5-small | 390→357 | 0.123 | 0.241 | 0.214 | **0.189** | +0.167* | 0.000 |
| roman->urdu | Hybrid RRF: Translit+BM25+mE5-small | 390→357 | 0.190 | 0.387 | 0.293 | **0.289** | +0.267* | 0.000 |
| urdu->roman | BM25 | 390→387 | 0.021 | 0.026 | 0.022 | **0.023** | +0.000 | 1.000 |
| urdu->roman | BM25F (app) | 390→387 | 0.021 | 0.026 | 0.022 | **0.023** | +0.000 | 1.000 |
| urdu->roman | Char n-gram TF-IDF | 390→387 | 0.018 | 0.028 | 0.025 | **0.023** | +0.000 | 1.000 |
| urdu->roman | Translit+BM25 | 390→387 | 0.214 | 0.380 | 0.289 | **0.291** | +0.268* | 0.000 |
| urdu->roman | mE5-small | 390→387 | 0.181 | 0.266 | 0.234 | **0.233** | +0.211* | 0.000 |
| urdu->roman | MiniLM-L12 (multilingual) | 390→387 | 0.096 | 0.178 | 0.148 | **0.146** | +0.124* | 0.000 |
| urdu->roman | Hybrid RRF: BM25F(app)+mE5-small | 390→387 | 0.181 | 0.266 | 0.234 | **0.234** | +0.211* | 0.000 |
| urdu->roman | Hybrid RRF: Translit+BM25+mE5-small | 390→387 | 0.209 | 0.362 | 0.293 | **0.295** | +0.272* | 0.000 |
