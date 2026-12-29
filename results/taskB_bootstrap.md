# Task B: paired bootstrap significance

Paired bootstrap over queries, 1000 resamples (seed 7); diff = A − B; 95% percentile CI; two-sided p = 2·min(P(diff* ≤ 0), P(diff* ≥ 0)). With 1000 resamples the smallest reportable p is 0.000 (read as p < 0.001). No multiple-comparison correction is applied; with ~10 comparisons per cell, treat p < 0.005 as the conservative (Bonferroni-style) threshold. Noisy rows share base queries with standard rows; Roman and Urdu rows are translations of each other, so cells are not independent.

Setting `goal+ex`, subset `all`.

## mixed: roman

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.341 | 0.349 | -0.008 | [-0.038, +0.023] | 0.658 |
| Proximal nodes [classical] | BM25 | MRR | 0.413 | 0.430 | -0.017 | [-0.039, +0.004] | 0.144 |
| Overlapped lists [classical] | BM25 | R@1 | 0.328 | 0.349 | -0.021 | [-0.051, +0.010] | 0.236 |
| Overlapped lists [classical] | BM25 | MRR | 0.414 | 0.430 | -0.016 | [-0.037, +0.006] | 0.140 |
| BM25 [classical] | BM25 | R@1 | 0.351 | 0.349 | +0.003 | [-0.008, +0.013] | 0.864 |
| BM25 [classical] | BM25 | MRR | 0.432 | 0.430 | +0.002 | [-0.004, +0.009] | 0.552 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.313 | 0.349 | -0.036 | [-0.064, -0.008] | 0.022 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.396 | 0.430 | -0.034 | [-0.052, -0.015] | 0.000 |
| Term overlap [classical] | BM25 | R@1 | 0.264 | 0.349 | -0.085 | [-0.123, -0.049] | 0.000 |
| Term overlap [classical] | BM25 | MRR | 0.344 | 0.430 | -0.086 | [-0.115, -0.059] | 0.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.103 | 0.349 | -0.246 | [-0.295, -0.200] | 0.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.119 | 0.430 | -0.312 | [-0.354, -0.269] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.103 | 0.349 | -0.246 | [-0.290, -0.200] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.122 | 0.430 | -0.309 | [-0.349, -0.267] | 0.000 |
| BIM [classical] | BM25 | R@1 | 0.328 | 0.349 | -0.021 | [-0.051, +0.010] | 0.240 |
| BIM [classical] | BM25 | MRR | 0.402 | 0.430 | -0.028 | [-0.050, -0.006] | 0.010 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.328 | 0.349 | -0.021 | [-0.051, +0.008] | 0.216 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.406 | 0.430 | -0.024 | [-0.044, -0.005] | 0.012 |
| VSM cosine [classical] | BM25 | R@1 | 0.338 | 0.349 | -0.010 | [-0.041, +0.018] | 0.524 |
| VSM cosine [classical] | BM25 | MRR | 0.423 | 0.430 | -0.007 | [-0.027, +0.011] | 0.406 |
| GVSM [classical] | BM25 | R@1 | 0.318 | 0.349 | -0.031 | [-0.069, +0.008] | 0.112 |
| GVSM [classical] | BM25 | MRR | 0.399 | 0.430 | -0.031 | [-0.059, -0.005] | 0.022 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.233 | 0.349 | -0.115 | [-0.162, -0.067] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.338 | 0.430 | -0.092 | [-0.125, -0.060] | 0.000 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.249 | 0.349 | -0.100 | [-0.133, -0.062] | 0.000 |
| LSI (k=50) [classical] | BM25 | MRR | 0.344 | 0.430 | -0.086 | [-0.114, -0.056] | 0.000 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.338 | 0.349 | -0.010 | [-0.041, +0.018] | 0.538 |
| TF-IDF sum [classical] | BM25 | MRR | 0.419 | 0.430 | -0.011 | [-0.034, +0.009] | 0.246 |
| BM25F (app) | BM25 | R@1 | 0.356 | 0.349 | +0.008 | [-0.013, +0.028] | 0.512 |
| BM25F (app) | BM25 | MRR | 0.437 | 0.430 | +0.007 | [-0.006, +0.019] | 0.288 |
| Translit+BM25 | BM25 | R@1 | 0.292 | 0.349 | -0.056 | [-0.095, -0.021] | 0.002 |
| Translit+BM25 | BM25 | MRR | 0.371 | 0.430 | -0.059 | [-0.086, -0.034] | 0.000 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.362 | 0.349 | +0.013 | [-0.018, +0.046] | 0.448 |
| Char n-gram TF-IDF | BM25 | MRR | 0.451 | 0.430 | +0.021 | [+0.000, +0.044] | 0.042 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.215 | 0.349 | -0.133 | [-0.177, -0.085] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.272 | 0.430 | -0.158 | [-0.200, -0.116] | 0.000 |
| mE5-small | BM25 | R@1 | 0.297 | 0.349 | -0.051 | [-0.092, -0.008] | 0.024 |
| mE5-small | BM25 | MRR | 0.382 | 0.430 | -0.048 | [-0.082, -0.011] | 0.014 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.356 | 0.349 | +0.008 | [-0.026, +0.046] | 0.724 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.451 | 0.430 | +0.021 | [-0.003, +0.049] | 0.098 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.354 | 0.349 | +0.005 | [-0.033, +0.049] | 0.828 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.438 | 0.430 | +0.008 | [-0.019, +0.038] | 0.560 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.267 | 0.349 | -0.082 | [-0.123, -0.038] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.355 | 0.430 | -0.075 | [-0.108, -0.042] | 0.000 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | R@1 | 0.362 | 0.356 | +0.005 | [-0.033, +0.041] | 0.858 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | MRR | 0.451 | 0.451 | +0.000 | [-0.027, +0.029] | 0.978 |

## mixed: urdu

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.333 | 0.362 | -0.028 | [-0.059, +0.005] | 0.094 |
| Proximal nodes [classical] | BM25 | MRR | 0.408 | 0.435 | -0.027 | [-0.048, -0.005] | 0.018 |
| Overlapped lists [classical] | BM25 | R@1 | 0.351 | 0.362 | -0.010 | [-0.038, +0.021] | 0.554 |
| Overlapped lists [classical] | BM25 | MRR | 0.424 | 0.435 | -0.011 | [-0.031, +0.008] | 0.264 |
| BM25 [classical] | BM25 | R@1 | 0.356 | 0.362 | -0.005 | [-0.018, +0.008] | 0.512 |
| BM25 [classical] | BM25 | MRR | 0.433 | 0.435 | -0.002 | [-0.009, +0.005] | 0.640 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.300 | 0.362 | -0.062 | [-0.090, -0.033] | 0.000 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.383 | 0.435 | -0.052 | [-0.071, -0.032] | 0.000 |
| Term overlap [classical] | BM25 | R@1 | 0.267 | 0.362 | -0.095 | [-0.131, -0.059] | 0.000 |
| Term overlap [classical] | BM25 | MRR | 0.345 | 0.435 | -0.089 | [-0.115, -0.064] | 0.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.087 | 0.362 | -0.274 | [-0.323, -0.228] | 0.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.101 | 0.435 | -0.334 | [-0.379, -0.290] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.092 | 0.362 | -0.269 | [-0.313, -0.223] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.105 | 0.435 | -0.330 | [-0.372, -0.288] | 0.000 |
| BIM [classical] | BM25 | R@1 | 0.321 | 0.362 | -0.041 | [-0.069, -0.013] | 0.010 |
| BIM [classical] | BM25 | MRR | 0.400 | 0.435 | -0.035 | [-0.055, -0.015] | 0.000 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.318 | 0.362 | -0.044 | [-0.074, -0.015] | 0.004 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.406 | 0.435 | -0.028 | [-0.047, -0.009] | 0.000 |
| VSM cosine [classical] | BM25 | R@1 | 0.344 | 0.362 | -0.018 | [-0.046, +0.008] | 0.224 |
| VSM cosine [classical] | BM25 | MRR | 0.426 | 0.435 | -0.009 | [-0.026, +0.008] | 0.298 |
| GVSM [classical] | BM25 | R@1 | 0.287 | 0.362 | -0.074 | [-0.113, -0.038] | 0.000 |
| GVSM [classical] | BM25 | MRR | 0.367 | 0.435 | -0.068 | [-0.097, -0.038] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.154 | 0.362 | -0.208 | [-0.256, -0.159] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.269 | 0.435 | -0.166 | [-0.202, -0.129] | 0.000 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.233 | 0.362 | -0.128 | [-0.167, -0.085] | 0.000 |
| LSI (k=50) [classical] | BM25 | MRR | 0.328 | 0.435 | -0.107 | [-0.139, -0.073] | 0.000 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.338 | 0.362 | -0.023 | [-0.051, +0.005] | 0.130 |
| TF-IDF sum [classical] | BM25 | MRR | 0.415 | 0.435 | -0.020 | [-0.038, -0.001] | 0.030 |
| BM25F (app) | BM25 | R@1 | 0.362 | 0.362 | +0.000 | [-0.018, +0.018] | 1.000 |
| BM25F (app) | BM25 | MRR | 0.438 | 0.435 | +0.003 | [-0.007, +0.013] | 0.570 |
| Translit+BM25 | BM25 | R@1 | 0.269 | 0.362 | -0.092 | [-0.131, -0.054] | 0.000 |
| Translit+BM25 | BM25 | MRR | 0.353 | 0.435 | -0.081 | [-0.111, -0.054] | 0.000 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.349 | 0.362 | -0.013 | [-0.038, +0.010] | 0.360 |
| Char n-gram TF-IDF | BM25 | MRR | 0.434 | 0.435 | -0.001 | [-0.019, +0.017] | 0.892 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.377 | 0.362 | +0.015 | [-0.031, +0.069] | 0.558 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.461 | 0.435 | +0.026 | [-0.011, +0.066] | 0.162 |
| mE5-small | BM25 | R@1 | 0.415 | 0.362 | +0.054 | [+0.013, +0.100] | 0.008 |
| mE5-small | BM25 | MRR | 0.509 | 0.435 | +0.075 | [+0.041, +0.111] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.405 | 0.362 | +0.044 | [+0.013, +0.077] | 0.004 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.487 | 0.435 | +0.052 | [+0.032, +0.074] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.379 | 0.362 | +0.018 | [-0.018, +0.054] | 0.376 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.465 | 0.435 | +0.030 | [+0.002, +0.058] | 0.036 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.397 | 0.362 | +0.036 | [+0.000, +0.069] | 0.060 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.481 | 0.435 | +0.046 | [+0.021, +0.071] | 0.000 |
| mE5-small (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | R@1 | 0.415 | 0.405 | +0.010 | [-0.026, +0.051] | 0.630 |
| mE5-small (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | MRR | 0.509 | 0.487 | +0.023 | [-0.003, +0.052] | 0.084 |

## mixed: roman-noisy

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.277 | 0.300 | -0.023 | [-0.044, +0.003] | 0.074 |
| Proximal nodes [classical] | BM25 | MRR | 0.342 | 0.361 | -0.019 | [-0.036, -0.002] | 0.036 |
| Overlapped lists [classical] | BM25 | R@1 | 0.262 | 0.300 | -0.038 | [-0.069, -0.008] | 0.022 |
| Overlapped lists [classical] | BM25 | MRR | 0.343 | 0.361 | -0.018 | [-0.038, +0.003] | 0.082 |
| BM25 [classical] | BM25 | R@1 | 0.297 | 0.300 | -0.003 | [-0.010, +0.005] | 0.748 |
| BM25 [classical] | BM25 | MRR | 0.360 | 0.361 | -0.001 | [-0.006, +0.004] | 0.708 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.267 | 0.300 | -0.033 | [-0.059, -0.005] | 0.022 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.338 | 0.361 | -0.023 | [-0.041, -0.003] | 0.030 |
| Term overlap [classical] | BM25 | R@1 | 0.246 | 0.300 | -0.054 | [-0.085, -0.021] | 0.000 |
| Term overlap [classical] | BM25 | MRR | 0.310 | 0.361 | -0.051 | [-0.075, -0.026] | 0.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.126 | 0.300 | -0.174 | [-0.215, -0.131] | 0.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.144 | 0.361 | -0.217 | [-0.254, -0.177] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.126 | 0.300 | -0.174 | [-0.213, -0.131] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.143 | 0.361 | -0.217 | [-0.253, -0.177] | 0.000 |
| BIM [classical] | BM25 | R@1 | 0.272 | 0.300 | -0.028 | [-0.054, -0.003] | 0.046 |
| BIM [classical] | BM25 | MRR | 0.337 | 0.361 | -0.024 | [-0.042, -0.004] | 0.018 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.274 | 0.300 | -0.026 | [-0.051, +0.000] | 0.080 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.339 | 0.361 | -0.022 | [-0.041, -0.003] | 0.030 |
| VSM cosine [classical] | BM25 | R@1 | 0.272 | 0.300 | -0.028 | [-0.054, -0.005] | 0.016 |
| VSM cosine [classical] | BM25 | MRR | 0.344 | 0.361 | -0.017 | [-0.034, -0.002] | 0.026 |
| GVSM [classical] | BM25 | R@1 | 0.259 | 0.300 | -0.041 | [-0.072, -0.010] | 0.004 |
| GVSM [classical] | BM25 | MRR | 0.335 | 0.361 | -0.026 | [-0.051, -0.003] | 0.026 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.174 | 0.300 | -0.126 | [-0.164, -0.082] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.269 | 0.361 | -0.092 | [-0.122, -0.064] | 0.000 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.210 | 0.300 | -0.090 | [-0.128, -0.056] | 0.000 |
| LSI (k=50) [classical] | BM25 | MRR | 0.296 | 0.361 | -0.065 | [-0.093, -0.038] | 0.000 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.264 | 0.300 | -0.036 | [-0.064, -0.008] | 0.016 |
| TF-IDF sum [classical] | BM25 | MRR | 0.344 | 0.361 | -0.017 | [-0.036, +0.000] | 0.058 |
| BM25F (app) | BM25 | R@1 | 0.310 | 0.300 | +0.010 | [-0.015, +0.038] | 0.504 |
| BM25F (app) | BM25 | MRR | 0.395 | 0.361 | +0.035 | [+0.012, +0.057] | 0.000 |
| Translit+BM25 | BM25 | R@1 | 0.295 | 0.300 | -0.005 | [-0.044, +0.031] | 0.816 |
| Translit+BM25 | BM25 | MRR | 0.373 | 0.361 | +0.012 | [-0.019, +0.046] | 0.506 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.338 | 0.300 | +0.038 | [+0.005, +0.072] | 0.022 |
| Char n-gram TF-IDF | BM25 | MRR | 0.425 | 0.361 | +0.065 | [+0.036, +0.093] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.126 | 0.300 | -0.174 | [-0.221, -0.126] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.181 | 0.361 | -0.179 | [-0.223, -0.132] | 0.000 |
| mE5-small | BM25 | R@1 | 0.231 | 0.300 | -0.069 | [-0.115, -0.023] | 0.002 |
| mE5-small | BM25 | MRR | 0.314 | 0.361 | -0.047 | [-0.090, -0.004] | 0.030 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.318 | 0.300 | +0.018 | [-0.026, +0.056] | 0.436 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.411 | 0.361 | +0.050 | [+0.017, +0.083] | 0.006 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.326 | 0.300 | +0.026 | [-0.015, +0.069] | 0.286 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.413 | 0.361 | +0.053 | [+0.016, +0.088] | 0.010 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.195 | 0.300 | -0.105 | [-0.149, -0.062] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.292 | 0.361 | -0.069 | [-0.105, -0.031] | 0.000 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: Translit+BM25+mE5-small | R@1 | 0.338 | 0.326 | +0.013 | [-0.028, +0.056] | 0.624 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: Translit+BM25+mE5-small | MRR | 0.425 | 0.413 | +0.012 | [-0.021, +0.045] | 0.496 |

## roman->roman

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.338 | 0.356 | -0.018 | [-0.046, +0.010] | 0.240 |
| Proximal nodes [classical] | BM25 | MRR | 0.416 | 0.436 | -0.020 | [-0.039, -0.002] | 0.032 |
| Overlapped lists [classical] | BM25 | R@1 | 0.341 | 0.356 | -0.015 | [-0.044, +0.015] | 0.334 |
| Overlapped lists [classical] | BM25 | MRR | 0.422 | 0.436 | -0.014 | [-0.035, +0.005] | 0.156 |
| BM25 [classical] | BM25 | R@1 | 0.354 | 0.356 | -0.003 | [-0.015, +0.010] | 0.874 |
| BM25 [classical] | BM25 | MRR | 0.436 | 0.436 | +0.000 | [-0.007, +0.007] | 0.946 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.300 | 0.356 | -0.056 | [-0.087, -0.026] | 0.002 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.389 | 0.436 | -0.047 | [-0.068, -0.025] | 0.000 |
| Term overlap [classical] | BM25 | R@1 | 0.269 | 0.356 | -0.087 | [-0.123, -0.054] | 0.000 |
| Term overlap [classical] | BM25 | MRR | 0.354 | 0.436 | -0.082 | [-0.108, -0.057] | 0.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.108 | 0.356 | -0.249 | [-0.295, -0.203] | 0.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.125 | 0.436 | -0.311 | [-0.353, -0.268] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.105 | 0.356 | -0.251 | [-0.295, -0.205] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.127 | 0.436 | -0.309 | [-0.348, -0.268] | 0.000 |
| BIM [classical] | BM25 | R@1 | 0.326 | 0.356 | -0.031 | [-0.056, -0.005] | 0.020 |
| BIM [classical] | BM25 | MRR | 0.405 | 0.436 | -0.031 | [-0.050, -0.013] | 0.000 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.323 | 0.356 | -0.033 | [-0.062, -0.008] | 0.012 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.409 | 0.436 | -0.027 | [-0.044, -0.010] | 0.000 |
| VSM cosine [classical] | BM25 | R@1 | 0.338 | 0.356 | -0.018 | [-0.044, +0.005] | 0.178 |
| VSM cosine [classical] | BM25 | MRR | 0.427 | 0.436 | -0.009 | [-0.024, +0.006] | 0.216 |
| GVSM [classical] | BM25 | R@1 | 0.287 | 0.356 | -0.069 | [-0.108, -0.031] | 0.000 |
| GVSM [classical] | BM25 | MRR | 0.375 | 0.436 | -0.062 | [-0.091, -0.032] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.210 | 0.356 | -0.146 | [-0.190, -0.100] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.325 | 0.436 | -0.112 | [-0.144, -0.080] | 0.000 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.254 | 0.356 | -0.103 | [-0.141, -0.064] | 0.000 |
| LSI (k=50) [classical] | BM25 | MRR | 0.345 | 0.436 | -0.091 | [-0.123, -0.059] | 0.000 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.328 | 0.356 | -0.028 | [-0.059, +0.000] | 0.080 |
| TF-IDF sum [classical] | BM25 | MRR | 0.411 | 0.436 | -0.026 | [-0.046, -0.006] | 0.002 |
| BM25F (app) | BM25 | R@1 | 0.351 | 0.356 | -0.005 | [-0.023, +0.013] | 0.716 |
| BM25F (app) | BM25 | MRR | 0.436 | 0.436 | +0.000 | [-0.012, +0.012] | 0.964 |
| Translit+BM25 | BM25 | R@1 | 0.305 | 0.356 | -0.051 | [-0.085, -0.015] | 0.010 |
| Translit+BM25 | BM25 | MRR | 0.382 | 0.436 | -0.054 | [-0.080, -0.026] | 0.000 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.367 | 0.356 | +0.010 | [-0.023, +0.041] | 0.550 |
| Char n-gram TF-IDF | BM25 | MRR | 0.452 | 0.436 | +0.015 | [-0.006, +0.039] | 0.158 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.231 | 0.356 | -0.126 | [-0.172, -0.074] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.285 | 0.436 | -0.151 | [-0.191, -0.105] | 0.000 |
| mE5-small | BM25 | R@1 | 0.300 | 0.356 | -0.056 | [-0.098, -0.013] | 0.012 |
| mE5-small | BM25 | MRR | 0.382 | 0.436 | -0.054 | [-0.091, -0.017] | 0.006 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.364 | 0.356 | +0.008 | [-0.031, +0.046] | 0.684 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.451 | 0.436 | +0.015 | [-0.011, +0.043] | 0.248 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.346 | 0.356 | -0.010 | [-0.051, +0.031] | 0.666 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.434 | 0.436 | -0.002 | [-0.031, +0.028] | 0.954 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.274 | 0.356 | -0.082 | [-0.123, -0.036] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.362 | 0.436 | -0.075 | [-0.108, -0.040] | 0.000 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | R@1 | 0.367 | 0.364 | +0.003 | [-0.038, +0.041] | 0.990 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | MRR | 0.452 | 0.451 | +0.001 | [-0.029, +0.030] | 1.000 |

## urdu->roman

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Proximal nodes [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| Overlapped lists [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Overlapped lists [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25 [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25 [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.021 | 0.022 | -0.001 | [-0.004, +0.000] | 0.708 |
| Term overlap [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Term overlap [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.021 | 0.022 | -0.001 | [-0.004, +0.000] | 0.708 |
| BIM [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BIM [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| VSM cosine [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| VSM cosine [classical] | BM25 | MRR | 0.021 | 0.022 | -0.001 | [-0.004, +0.000] | 0.708 |
| GVSM [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.013, +0.005] | 0.838 |
| GVSM [classical] | BM25 | MRR | 0.021 | 0.022 | -0.001 | [-0.006, +0.003] | 0.838 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.015 | 0.021 | -0.005 | [-0.013, +0.000] | 0.260 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.020 | 0.022 | -0.003 | [-0.006, +0.000] | 0.260 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| LSI (k=50) [classical] | BM25 | MRR | 0.020 | 0.022 | -0.002 | [-0.007, +0.000] | 0.330 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| TF-IDF sum [classical] | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25F (app) | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25F (app) | BM25 | MRR | 0.022 | 0.022 | +0.000 | [+0.000, +0.000] | 1.000 |
| Translit+BM25 | BM25 | R@1 | 0.213 | 0.021 | +0.192 | [+0.151, +0.231] | 0.000 |
| Translit+BM25 | BM25 | MRR | 0.289 | 0.022 | +0.266 | [+0.227, +0.306] | 0.000 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [-0.010, +0.010] | 1.000 |
| Char n-gram TF-IDF | BM25 | MRR | 0.025 | 0.022 | +0.003 | [-0.004, +0.012] | 0.716 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.097 | 0.021 | +0.077 | [+0.049, +0.105] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.148 | 0.022 | +0.125 | [+0.099, +0.154] | 0.000 |
| mE5-small | BM25 | R@1 | 0.182 | 0.021 | +0.162 | [+0.123, +0.200] | 0.000 |
| mE5-small | BM25 | MRR | 0.234 | 0.022 | +0.212 | [+0.176, +0.247] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.182 | 0.021 | +0.162 | [+0.123, +0.200] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.234 | 0.022 | +0.212 | [+0.176, +0.247] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.208 | 0.021 | +0.187 | [+0.149, +0.226] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.293 | 0.022 | +0.271 | [+0.235, +0.308] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.105 | 0.021 | +0.085 | [+0.059, +0.113] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.153 | 0.022 | +0.131 | [+0.105, +0.159] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small (best vs runner-up) | Translit+BM25 | R@1 | 0.208 | 0.213 | -0.005 | [-0.044, +0.033] | 0.912 |
| Hybrid RRF: Translit+BM25+mE5-small (best vs runner-up) | Translit+BM25 | MRR | 0.293 | 0.289 | +0.005 | [-0.028, +0.035] | 0.788 |

## roman-noisy->roman

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.279 | 0.297 | -0.018 | [-0.038, +0.005] | 0.134 |
| Proximal nodes [classical] | BM25 | MRR | 0.348 | 0.364 | -0.016 | [-0.031, +0.000] | 0.052 |
| Overlapped lists [classical] | BM25 | R@1 | 0.267 | 0.297 | -0.031 | [-0.056, -0.003] | 0.038 |
| Overlapped lists [classical] | BM25 | MRR | 0.348 | 0.364 | -0.016 | [-0.034, +0.001] | 0.080 |
| BM25 [classical] | BM25 | R@1 | 0.295 | 0.297 | -0.003 | [-0.010, +0.005] | 0.814 |
| BM25 [classical] | BM25 | MRR | 0.362 | 0.364 | -0.002 | [-0.007, +0.003] | 0.412 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.262 | 0.297 | -0.036 | [-0.067, -0.005] | 0.038 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.340 | 0.364 | -0.024 | [-0.043, -0.004] | 0.016 |
| Term overlap [classical] | BM25 | R@1 | 0.249 | 0.297 | -0.049 | [-0.077, -0.021] | 0.000 |
| Term overlap [classical] | BM25 | MRR | 0.316 | 0.364 | -0.048 | [-0.070, -0.026] | 0.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.128 | 0.297 | -0.169 | [-0.208, -0.128] | 0.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.147 | 0.364 | -0.217 | [-0.253, -0.177] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.121 | 0.297 | -0.177 | [-0.215, -0.136] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.145 | 0.364 | -0.219 | [-0.255, -0.180] | 0.000 |
| BIM [classical] | BM25 | R@1 | 0.272 | 0.297 | -0.026 | [-0.049, -0.003] | 0.028 |
| BIM [classical] | BM25 | MRR | 0.341 | 0.364 | -0.022 | [-0.037, -0.006] | 0.012 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.272 | 0.297 | -0.026 | [-0.049, -0.003] | 0.034 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.342 | 0.364 | -0.022 | [-0.036, -0.006] | 0.016 |
| VSM cosine [classical] | BM25 | R@1 | 0.274 | 0.297 | -0.023 | [-0.044, -0.005] | 0.018 |
| VSM cosine [classical] | BM25 | MRR | 0.351 | 0.364 | -0.013 | [-0.025, -0.001] | 0.034 |
| GVSM [classical] | BM25 | R@1 | 0.262 | 0.297 | -0.036 | [-0.069, -0.003] | 0.036 |
| GVSM [classical] | BM25 | MRR | 0.335 | 0.364 | -0.029 | [-0.054, -0.005] | 0.022 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.179 | 0.297 | -0.118 | [-0.159, -0.077] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.276 | 0.364 | -0.088 | [-0.117, -0.058] | 0.000 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.200 | 0.297 | -0.097 | [-0.133, -0.059] | 0.000 |
| LSI (k=50) [classical] | BM25 | MRR | 0.288 | 0.364 | -0.076 | [-0.102, -0.047] | 0.000 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.264 | 0.297 | -0.033 | [-0.064, -0.005] | 0.036 |
| TF-IDF sum [classical] | BM25 | MRR | 0.345 | 0.364 | -0.019 | [-0.037, -0.000] | 0.046 |
| BM25F (app) | BM25 | R@1 | 0.313 | 0.297 | +0.015 | [-0.010, +0.041] | 0.284 |
| BM25F (app) | BM25 | MRR | 0.399 | 0.364 | +0.035 | [+0.013, +0.056] | 0.006 |
| Translit+BM25 | BM25 | R@1 | 0.308 | 0.297 | +0.010 | [-0.028, +0.051] | 0.724 |
| Translit+BM25 | BM25 | MRR | 0.384 | 0.364 | +0.020 | [-0.012, +0.054] | 0.222 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.346 | 0.297 | +0.049 | [+0.018, +0.082] | 0.004 |
| Char n-gram TF-IDF | BM25 | MRR | 0.433 | 0.364 | +0.070 | [+0.042, +0.098] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.128 | 0.297 | -0.169 | [-0.215, -0.123] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.181 | 0.364 | -0.183 | [-0.227, -0.137] | 0.000 |
| mE5-small | BM25 | R@1 | 0.223 | 0.297 | -0.074 | [-0.121, -0.023] | 0.004 |
| mE5-small | BM25 | MRR | 0.303 | 0.364 | -0.061 | [-0.105, -0.015] | 0.006 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.300 | 0.297 | +0.003 | [-0.038, +0.044] | 0.956 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.400 | 0.364 | +0.036 | [+0.004, +0.071] | 0.034 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.315 | 0.297 | +0.018 | [-0.028, +0.067] | 0.444 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.410 | 0.364 | +0.046 | [+0.011, +0.084] | 0.022 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.203 | 0.297 | -0.095 | [-0.138, -0.054] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.296 | 0.364 | -0.068 | [-0.105, -0.032] | 0.000 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: Translit+BM25+mE5-small | R@1 | 0.346 | 0.315 | +0.031 | [-0.015, +0.072] | 0.186 |
| Char n-gram TF-IDF (best vs runner-up) | Hybrid RRF: Translit+BM25+mE5-small | MRR | 0.433 | 0.410 | +0.023 | [-0.010, +0.055] | 0.164 |

## urdu->urdu

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.333 | 0.362 | -0.028 | [-0.059, +0.003] | 0.092 |
| Proximal nodes [classical] | BM25 | MRR | 0.408 | 0.436 | -0.028 | [-0.049, -0.007] | 0.012 |
| Overlapped lists [classical] | BM25 | R@1 | 0.351 | 0.362 | -0.010 | [-0.041, +0.021] | 0.582 |
| Overlapped lists [classical] | BM25 | MRR | 0.424 | 0.436 | -0.012 | [-0.033, +0.008] | 0.266 |
| BM25 [classical] | BM25 | R@1 | 0.359 | 0.362 | -0.003 | [-0.015, +0.008] | 0.828 |
| BM25 [classical] | BM25 | MRR | 0.438 | 0.436 | +0.002 | [-0.005, +0.008] | 0.598 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.285 | 0.362 | -0.077 | [-0.110, -0.049] | 0.000 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.374 | 0.436 | -0.062 | [-0.085, -0.042] | 0.000 |
| Term overlap [classical] | BM25 | R@1 | 0.267 | 0.362 | -0.095 | [-0.131, -0.059] | 0.000 |
| Term overlap [classical] | BM25 | MRR | 0.345 | 0.436 | -0.091 | [-0.118, -0.065] | 0.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.087 | 0.362 | -0.274 | [-0.323, -0.226] | 0.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.101 | 0.436 | -0.335 | [-0.380, -0.292] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.090 | 0.362 | -0.272 | [-0.318, -0.226] | 0.000 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.104 | 0.436 | -0.332 | [-0.374, -0.290] | 0.000 |
| BIM [classical] | BM25 | R@1 | 0.321 | 0.362 | -0.041 | [-0.072, -0.013] | 0.006 |
| BIM [classical] | BM25 | MRR | 0.400 | 0.436 | -0.036 | [-0.056, -0.017] | 0.000 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.318 | 0.362 | -0.044 | [-0.074, -0.013] | 0.004 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.407 | 0.436 | -0.029 | [-0.049, -0.011] | 0.002 |
| VSM cosine [classical] | BM25 | R@1 | 0.341 | 0.362 | -0.021 | [-0.051, +0.005] | 0.166 |
| VSM cosine [classical] | BM25 | MRR | 0.428 | 0.436 | -0.008 | [-0.026, +0.008] | 0.324 |
| GVSM [classical] | BM25 | R@1 | 0.279 | 0.362 | -0.082 | [-0.121, -0.046] | 0.000 |
| GVSM [classical] | BM25 | MRR | 0.362 | 0.436 | -0.074 | [-0.102, -0.044] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.208 | 0.362 | -0.154 | [-0.200, -0.108] | 0.000 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.319 | 0.436 | -0.117 | [-0.149, -0.082] | 0.000 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.221 | 0.362 | -0.141 | [-0.182, -0.095] | 0.000 |
| LSI (k=50) [classical] | BM25 | MRR | 0.316 | 0.436 | -0.120 | [-0.152, -0.085] | 0.000 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.338 | 0.362 | -0.023 | [-0.054, +0.008] | 0.150 |
| TF-IDF sum [classical] | BM25 | MRR | 0.416 | 0.436 | -0.021 | [-0.041, -0.002] | 0.036 |
| BM25F (app) | BM25 | R@1 | 0.359 | 0.362 | -0.003 | [-0.021, +0.018] | 0.896 |
| BM25F (app) | BM25 | MRR | 0.437 | 0.436 | +0.001 | [-0.009, +0.011] | 0.822 |
| Translit+BM25 | BM25 | R@1 | 0.292 | 0.362 | -0.069 | [-0.108, -0.033] | 0.000 |
| Translit+BM25 | BM25 | MRR | 0.371 | 0.436 | -0.065 | [-0.095, -0.040] | 0.000 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.351 | 0.362 | -0.010 | [-0.038, +0.015] | 0.512 |
| Char n-gram TF-IDF | BM25 | MRR | 0.433 | 0.436 | -0.003 | [-0.022, +0.015] | 0.682 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.362 | 0.362 | +0.000 | [-0.044, +0.049] | 1.000 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.449 | 0.436 | +0.013 | [-0.022, +0.052] | 0.498 |
| mE5-small | BM25 | R@1 | 0.423 | 0.362 | +0.062 | [+0.021, +0.108] | 0.004 |
| mE5-small | BM25 | MRR | 0.509 | 0.436 | +0.073 | [+0.040, +0.109] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.392 | 0.362 | +0.031 | [+0.003, +0.064] | 0.044 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.479 | 0.436 | +0.043 | [+0.023, +0.064] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.395 | 0.362 | +0.033 | [-0.005, +0.069] | 0.102 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.470 | 0.436 | +0.034 | [+0.006, +0.061] | 0.010 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.382 | 0.362 | +0.021 | [-0.013, +0.056] | 0.252 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.471 | 0.436 | +0.035 | [+0.011, +0.059] | 0.004 |
| mE5-small (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | R@1 | 0.423 | 0.392 | +0.031 | [-0.003, +0.067] | 0.078 |
| mE5-small (best vs runner-up) | Hybrid RRF: BM25F(app)+mE5-small | MRR | 0.509 | 0.479 | +0.030 | [+0.006, +0.057] | 0.010 |

## roman->urdu

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Proximal nodes [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| Overlapped lists [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Overlapped lists [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25 [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25 [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.022 | 0.023 | -0.001 | [-0.004, +0.000] | 0.708 |
| Term overlap [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Term overlap [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.022 | 0.023 | -0.001 | [-0.004, +0.000] | 0.708 |
| BIM [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BIM [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| VSM cosine [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.010, +0.005] | 0.816 |
| VSM cosine [classical] | BM25 | MRR | 0.022 | 0.023 | -0.001 | [-0.005, +0.003] | 0.816 |
| GVSM [classical] | BM25 | R@1 | 0.023 | 0.021 | +0.003 | [+0.000, +0.008] | 0.784 |
| GVSM [classical] | BM25 | MRR | 0.025 | 0.023 | +0.002 | [+0.000, +0.005] | 0.008 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.022 | 0.023 | -0.001 | [-0.004, +0.000] | 0.708 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.018 | 0.021 | -0.003 | [-0.008, +0.000] | 0.708 |
| LSI (k=50) [classical] | BM25 | MRR | 0.022 | 0.023 | -0.001 | [-0.007, +0.003] | 0.764 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| TF-IDF sum [classical] | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25F (app) | BM25 | R@1 | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25F (app) | BM25 | MRR | 0.023 | 0.023 | +0.000 | [+0.000, +0.000] | 1.000 |
| Translit+BM25 | BM25 | R@1 | 0.195 | 0.021 | +0.174 | [+0.136, +0.213] | 0.000 |
| Translit+BM25 | BM25 | MRR | 0.277 | 0.023 | +0.253 | [+0.216, +0.291] | 0.000 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.023 | 0.021 | +0.003 | [-0.008, +0.013] | 0.844 |
| Char n-gram TF-IDF | BM25 | MRR | 0.027 | 0.023 | +0.004 | [-0.004, +0.013] | 0.454 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.077 | 0.021 | +0.056 | [+0.031, +0.085] | 0.000 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.125 | 0.023 | +0.102 | [+0.077, +0.131] | 0.000 |
| mE5-small | BM25 | R@1 | 0.144 | 0.021 | +0.123 | [+0.092, +0.156] | 0.000 |
| mE5-small | BM25 | MRR | 0.215 | 0.023 | +0.192 | [+0.160, +0.226] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.144 | 0.021 | +0.123 | [+0.092, +0.159] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.214 | 0.023 | +0.191 | [+0.159, +0.225] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.197 | 0.021 | +0.177 | [+0.138, +0.218] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.293 | 0.023 | +0.270 | [+0.233, +0.309] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.079 | 0.021 | +0.059 | [+0.036, +0.085] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.130 | 0.023 | +0.106 | [+0.084, +0.133] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small (best vs runner-up) | Translit+BM25 | R@1 | 0.197 | 0.195 | +0.003 | [-0.033, +0.041] | 0.912 |
| Hybrid RRF: Translit+BM25+mE5-small (best vs runner-up) | Translit+BM25 | MRR | 0.293 | 0.277 | +0.017 | [-0.013, +0.048] | 0.272 |

## roman-noisy->urdu

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
| Proximal nodes [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| Proximal nodes [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Overlapped lists [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| Overlapped lists [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25 [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25 [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Extended Boolean (p=2) [classical] | BM25 | R@1 | 0.015 | 0.018 | -0.003 | [-0.008, +0.000] | 0.708 |
| Extended Boolean (p=2) [classical] | BM25 | MRR | 0.019 | 0.021 | -0.001 | [-0.004, +0.000] | 0.708 |
| Term overlap [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| Term overlap [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Boolean (AND) [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| Boolean (AND) [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Fuzzy (AND) [classical] | BM25 | R@1 | 0.015 | 0.018 | -0.003 | [-0.008, +0.000] | 0.708 |
| Fuzzy (AND) [classical] | BM25 | MRR | 0.019 | 0.021 | -0.001 | [-0.004, +0.000] | 0.708 |
| BIM [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| BIM [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| Non-overlapped lists [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| Non-overlapped lists [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| VSM cosine [classical] | BM25 | R@1 | 0.015 | 0.018 | -0.003 | [-0.010, +0.005] | 0.816 |
| VSM cosine [classical] | BM25 | MRR | 0.019 | 0.021 | -0.001 | [-0.005, +0.003] | 0.816 |
| GVSM [classical] | BM25 | R@1 | 0.021 | 0.018 | +0.003 | [+0.000, +0.008] | 0.784 |
| GVSM [classical] | BM25 | MRR | 0.022 | 0.021 | +0.002 | [+0.000, +0.005] | 0.036 |
| Fuzzy (OR) [classical] | BM25 | R@1 | 0.015 | 0.018 | -0.003 | [-0.008, +0.000] | 0.708 |
| Fuzzy (OR) [classical] | BM25 | MRR | 0.019 | 0.021 | -0.001 | [-0.004, +0.000] | 0.708 |
| LSI (k=50) [classical] | BM25 | R@1 | 0.015 | 0.018 | -0.003 | [-0.008, +0.000] | 0.708 |
| LSI (k=50) [classical] | BM25 | MRR | 0.019 | 0.021 | -0.001 | [-0.007, +0.003] | 0.764 |
| TF-IDF sum [classical] | BM25 | R@1 | 0.018 | 0.018 | +0.000 | [+0.000, +0.000] | 1.000 |
| TF-IDF sum [classical] | BM25 | MRR | 0.021 | 0.021 | +0.000 | [+0.000, +0.000] | 1.000 |
| BM25F (app) | BM25 | R@1 | 0.021 | 0.018 | +0.003 | [+0.000, +0.008] | 0.742 |
| BM25F (app) | BM25 | MRR | 0.023 | 0.021 | +0.003 | [+0.000, +0.008] | 0.742 |
| Translit+BM25 | BM25 | R@1 | 0.197 | 0.018 | +0.179 | [+0.141, +0.218] | 0.000 |
| Translit+BM25 | BM25 | MRR | 0.280 | 0.021 | +0.259 | [+0.221, +0.297] | 0.000 |
| Char n-gram TF-IDF | BM25 | R@1 | 0.023 | 0.018 | +0.005 | [-0.008, +0.018] | 0.536 |
| Char n-gram TF-IDF | BM25 | MRR | 0.027 | 0.021 | +0.006 | [-0.003, +0.015] | 0.220 |
| MiniLM-L12 (multilingual) | BM25 | R@1 | 0.046 | 0.018 | +0.028 | [+0.010, +0.051] | 0.008 |
| MiniLM-L12 (multilingual) | BM25 | MRR | 0.082 | 0.021 | +0.062 | [+0.042, +0.084] | 0.000 |
| mE5-small | BM25 | R@1 | 0.146 | 0.018 | +0.128 | [+0.095, +0.162] | 0.000 |
| mE5-small | BM25 | MRR | 0.202 | 0.021 | +0.181 | [+0.149, +0.213] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | R@1 | 0.144 | 0.018 | +0.126 | [+0.092, +0.159] | 0.000 |
| Hybrid RRF: BM25F(app)+mE5-small | BM25 | MRR | 0.200 | 0.021 | +0.179 | [+0.148, +0.212] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | R@1 | 0.195 | 0.018 | +0.177 | [+0.141, +0.215] | 0.000 |
| Hybrid RRF: Translit+BM25+mE5-small | BM25 | MRR | 0.279 | 0.021 | +0.259 | [+0.224, +0.298] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | R@1 | 0.051 | 0.018 | +0.033 | [+0.018, +0.054] | 0.000 |
| Hybrid RRF: BM25F(app)+MiniLM | BM25 | MRR | 0.091 | 0.021 | +0.070 | [+0.053, +0.090] | 0.000 |
| Translit+BM25 (best vs runner-up) | Hybrid RRF: Translit+BM25+mE5-small | R@1 | 0.197 | 0.195 | +0.003 | [-0.036, +0.038] | 0.954 |
| Translit+BM25 (best vs runner-up) | Hybrid RRF: Translit+BM25+mE5-small | MRR | 0.280 | 0.279 | +0.000 | [-0.030, +0.029] | 0.946 |
