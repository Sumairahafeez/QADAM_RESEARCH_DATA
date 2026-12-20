# Task B: paired bootstrap significance

Paired bootstrap over queries, 1000 resamples (seed 7); diff = A − B; 95% percentile CI; two-sided p = 2·min(P(diff* ≤ 0), P(diff* ≥ 0)). With 1000 resamples the smallest reportable p is 0.000 (read as p < 0.001). No multiple-comparison correction is applied; with ~10 comparisons per cell, treat p < 0.005 as the conservative (Bonferroni-style) threshold. Noisy rows share base queries with standard rows; Roman and Urdu rows are translations of each other, so cells are not independent.

Setting `goal+ex`, subset `all`.

## mixed: roman

| A | B | Metric | A | B | diff | 95% CI | p |
|---|---|---|---:|---:|---:|---|---:|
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
