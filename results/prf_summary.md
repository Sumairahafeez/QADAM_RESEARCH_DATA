# Accuracy, precision, recall, F1 for all methods

Methods marked [classical] are the FYP's classical IR models (`QADAM-BACKEND/scripts/eval_models.py`, imported unchanged). Task B: the top-1 intent is the prediction; Accuracy = R@1; precision, recall and F1 are macro averages over gold intents. Task A: Accuracy = Hit@1, P/R/F1 at 10. Best value per column in bold. Every cell, both settings, all/clean subsets: `results/prf_summary.csv`.

### Task A: 79 human queries (Accuracy = Hit@1; P/R/F1 @10)



| Method | n | Accuracy | Precision | Recall | F1 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| Hybrid RRF: FieldBM25(app)+mE5-small | 79 | 0.886 | **0.304** | **0.821** | **0.416** | 0.926 |
| Hybrid RRF: FieldBM25(app)+MiniLM | 79 | **0.911** | 0.301 | 0.815 | 0.413 | **0.940** |
| Char n-gram TF-IDF | 79 | 0.848 | 0.282 | 0.785 | 0.390 | 0.897 |
| Hybrid RRF: Translit+BM25+mE5-small | 79 | 0.886 | 0.285 | 0.771 | 0.390 | 0.914 |
| mE5-small | 79 | 0.823 | 0.285 | 0.772 | 0.389 | 0.889 |
| LSI (k=50) [classical] | 79 | 0.759 | 0.282 | 0.748 | 0.385 | 0.794 |
| GVSM [classical] | 79 | 0.734 | 0.281 | 0.747 | 0.384 | 0.787 |
| Field BM25 (app) | 79 | 0.873 | 0.277 | 0.769 | 0.382 | 0.908 |
| BM25, one field | 79 | 0.873 | 0.275 | 0.764 | 0.378 | 0.908 |
| MiniLM-L12 (multilingual) | 79 | 0.734 | 0.261 | 0.720 | 0.359 | 0.800 |
| Field BM25 (no prefix/typo) [classical] | 79 | 0.772 | 0.247 | 0.688 | 0.341 | 0.805 |
| BM25 [classical] | 79 | 0.797 | 0.247 | 0.686 | 0.340 | 0.819 |
| Extended Boolean (p=2) [classical] | 79 | 0.722 | 0.246 | 0.685 | 0.339 | 0.785 |
| Proximal nodes [classical] | 79 | 0.797 | 0.244 | 0.684 | 0.338 | 0.823 |
| TF-IDF cosine | 79 | 0.734 | 0.244 | 0.679 | 0.336 | 0.780 |
| VSM cosine [classical] | 79 | 0.734 | 0.244 | 0.679 | 0.336 | 0.780 |
| BIM [classical] | 79 | 0.759 | 0.242 | 0.675 | 0.333 | 0.802 |
| Overlapped lists [classical] | 79 | 0.709 | 0.241 | 0.670 | 0.331 | 0.775 |
| Non-overlapped lists [classical] | 79 | 0.759 | 0.238 | 0.672 | 0.329 | 0.803 |
| TF-IDF sum [classical] | 79 | 0.608 | 0.238 | 0.666 | 0.328 | 0.716 |
| Translit+BM25 | 79 | 0.772 | 0.237 | 0.647 | 0.324 | 0.822 |
| Fuzzy (OR) [classical] | 79 | 0.582 | 0.232 | 0.657 | 0.321 | 0.695 |
| Term overlap [classical] | 79 | 0.747 | 0.227 | 0.645 | 0.314 | 0.792 |
| Fuzzy (AND) [classical] | 79 | 0.696 | 0.142 | 0.433 | 0.197 | 0.737 |

### Task B mixed: roman (goal+ex, clean; macro P/R/F1 over intents)



| Method | n | Accuracy | Precision | Recall | F1 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| Hybrid RRF: BM25F(app)+mE5-small | 357 | 0.350 | **0.300** | 0.346 | **0.311** | 0.445 |
| Char n-gram TF-IDF | 357 | **0.359** | 0.284 | **0.356** | 0.302 | **0.448** |
| Hybrid RRF: Translit+BM25+mE5-small | 357 | 0.345 | 0.284 | 0.341 | 0.297 | 0.430 |
| BM25 [classical] | 357 | 0.350 | 0.277 | 0.346 | 0.294 | 0.431 |
| BM25F (app) | 357 | 0.356 | 0.275 | 0.352 | 0.293 | 0.436 |
| VSM cosine [classical] | 357 | 0.336 | 0.276 | 0.333 | 0.289 | 0.421 |
| BM25 | 357 | 0.347 | 0.268 | 0.343 | 0.286 | 0.429 |
| GVSM [classical] | 357 | 0.314 | 0.268 | 0.310 | 0.277 | 0.396 |
| Proximal nodes [classical] | 357 | 0.339 | 0.253 | 0.337 | 0.275 | 0.411 |
| Overlapped lists [classical] | 357 | 0.331 | 0.249 | 0.329 | 0.268 | 0.415 |
| TF-IDF sum [classical] | 357 | 0.333 | 0.250 | 0.330 | 0.267 | 0.412 |
| Extended Boolean (p=2) [classical] | 357 | 0.314 | 0.255 | 0.308 | 0.267 | 0.397 |
| Non-overlapped lists [classical] | 357 | 0.328 | 0.243 | 0.324 | 0.265 | 0.406 |
| BIM [classical] | 357 | 0.328 | 0.243 | 0.324 | 0.264 | 0.402 |
| mE5-small | 357 | 0.286 | 0.247 | 0.285 | 0.255 | 0.369 |
| Translit+BM25 | 357 | 0.297 | 0.226 | 0.293 | 0.242 | 0.372 |
| Term overlap [classical] | 357 | 0.272 | 0.201 | 0.268 | 0.219 | 0.352 |
| Hybrid RRF: BM25F(app)+MiniLM | 357 | 0.246 | 0.205 | 0.248 | 0.215 | 0.335 |
| LSI (k=50) [classical] | 357 | 0.249 | 0.186 | 0.244 | 0.201 | 0.344 |
| Fuzzy (OR) [classical] | 357 | 0.230 | 0.168 | 0.225 | 0.180 | 0.332 |
| MiniLM-L12 (multilingual) | 357 | 0.190 | 0.157 | 0.192 | 0.166 | 0.244 |
| Fuzzy (AND) [classical] | 357 | 0.106 | 0.095 | 0.103 | 0.095 | 0.126 |
| Boolean (AND) [classical] | 357 | 0.106 | 0.092 | 0.103 | 0.094 | 0.124 |

### Task B mixed: roman-noisy (goal+ex, clean; macro P/R/F1 over intents)



| Method | n | Accuracy | Precision | Recall | F1 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| Char n-gram TF-IDF | 357 | **0.333** | **0.266** | **0.330** | **0.282** | **0.419** |
| Hybrid RRF: Translit+BM25+mE5-small | 357 | 0.314 | 0.255 | 0.313 | 0.270 | 0.403 |
| Hybrid RRF: BM25F(app)+mE5-small | 357 | 0.308 | 0.252 | 0.304 | 0.264 | 0.402 |
| BM25F (app) | 357 | 0.308 | 0.240 | 0.306 | 0.256 | 0.394 |
| BM25 | 357 | 0.294 | 0.231 | 0.291 | 0.245 | 0.356 |
| Translit+BM25 | 357 | 0.300 | 0.228 | 0.295 | 0.244 | 0.374 |
| BM25 [classical] | 357 | 0.291 | 0.226 | 0.288 | 0.241 | 0.355 |
| VSM cosine [classical] | 357 | 0.266 | 0.216 | 0.264 | 0.227 | 0.339 |
| Extended Boolean (p=2) [classical] | 357 | 0.261 | 0.216 | 0.257 | 0.224 | 0.333 |
| Proximal nodes [classical] | 357 | 0.269 | 0.206 | 0.265 | 0.222 | 0.337 |
| GVSM [classical] | 357 | 0.252 | 0.212 | 0.251 | 0.221 | 0.328 |
| Non-overlapped lists [classical] | 357 | 0.266 | 0.205 | 0.262 | 0.220 | 0.333 |
| BIM [classical] | 357 | 0.263 | 0.204 | 0.260 | 0.218 | 0.331 |
| Overlapped lists [classical] | 357 | 0.258 | 0.193 | 0.257 | 0.208 | 0.340 |
| TF-IDF sum [classical] | 357 | 0.255 | 0.190 | 0.252 | 0.204 | 0.335 |
| Term overlap [classical] | 357 | 0.238 | 0.180 | 0.234 | 0.195 | 0.304 |
| mE5-small | 357 | 0.213 | 0.170 | 0.211 | 0.180 | 0.296 |
| LSI (k=50) [classical] | 357 | 0.196 | 0.148 | 0.193 | 0.158 | 0.285 |
| Hybrid RRF: BM25F(app)+MiniLM | 357 | 0.185 | 0.143 | 0.186 | 0.154 | 0.278 |
| Fuzzy (OR) [classical] | 357 | 0.168 | 0.130 | 0.166 | 0.136 | 0.262 |
| Fuzzy (AND) [classical] | 357 | 0.115 | 0.099 | 0.110 | 0.101 | 0.131 |
| Boolean (AND) [classical] | 357 | 0.112 | 0.097 | 0.107 | 0.100 | 0.130 |
| MiniLM-L12 (multilingual) | 357 | 0.112 | 0.095 | 0.112 | 0.099 | 0.164 |

### Task B mixed: urdu (goal+ex, clean; macro P/R/F1 over intents)



| Method | n | Accuracy | Precision | Recall | F1 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| mE5-small | 387 | **0.413** | **0.341** | **0.412** | **0.361** | **0.508** |
| Hybrid RRF: BM25F(app)+mE5-small | 387 | 0.408 | 0.339 | 0.406 | 0.356 | 0.489 |
| Hybrid RRF: BM25F(app)+MiniLM | 387 | 0.398 | 0.323 | 0.395 | 0.344 | 0.481 |
| Hybrid RRF: Translit+BM25+mE5-small | 387 | 0.382 | 0.317 | 0.381 | 0.333 | 0.467 |
| MiniLM-L12 (multilingual) | 387 | 0.375 | 0.302 | 0.373 | 0.322 | 0.459 |
| BM25 | 387 | 0.364 | 0.288 | 0.361 | 0.306 | 0.438 |
| BM25F (app) | 387 | 0.364 | 0.287 | 0.361 | 0.306 | 0.441 |
| BM25 [classical] | 387 | 0.359 | 0.284 | 0.355 | 0.302 | 0.436 |
| Char n-gram TF-IDF | 387 | 0.349 | 0.275 | 0.345 | 0.293 | 0.434 |
| VSM cosine [classical] | 387 | 0.346 | 0.276 | 0.343 | 0.293 | 0.429 |
| Overlapped lists [classical] | 387 | 0.354 | 0.269 | 0.354 | 0.290 | 0.427 |
| TF-IDF sum [classical] | 387 | 0.341 | 0.260 | 0.340 | 0.279 | 0.418 |
| Proximal nodes [classical] | 387 | 0.336 | 0.257 | 0.334 | 0.277 | 0.410 |
| Non-overlapped lists [classical] | 387 | 0.320 | 0.248 | 0.317 | 0.265 | 0.409 |
| BIM [classical] | 387 | 0.323 | 0.244 | 0.320 | 0.262 | 0.403 |
| Extended Boolean (p=2) [classical] | 387 | 0.302 | 0.246 | 0.297 | 0.256 | 0.385 |
| GVSM [classical] | 387 | 0.289 | 0.241 | 0.288 | 0.251 | 0.369 |
| Translit+BM25 | 387 | 0.271 | 0.202 | 0.269 | 0.218 | 0.355 |
| Term overlap [classical] | 387 | 0.269 | 0.198 | 0.264 | 0.215 | 0.347 |
| LSI (k=50) [classical] | 387 | 0.235 | 0.173 | 0.231 | 0.187 | 0.330 |
| Fuzzy (OR) [classical] | 387 | 0.155 | 0.106 | 0.155 | 0.116 | 0.270 |
| Fuzzy (AND) [classical] | 387 | 0.093 | 0.079 | 0.091 | 0.081 | 0.106 |
| Boolean (AND) [classical] | 387 | 0.088 | 0.079 | 0.086 | 0.080 | 0.102 |

### Task B roman->urdu (goal+ex, clean; macro P/R/F1 over intents)



| Method | n | Accuracy | Precision | Recall | F1 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| Translit+BM25 | 357 | **0.207** | **0.145** | **0.204** | **0.158** | **0.292** |
| Hybrid RRF: Translit+BM25+mE5-small | 357 | 0.190 | 0.131 | 0.191 | 0.144 | 0.289 |
| Hybrid RRF: BM25F(app)+mE5-small | 357 | 0.123 | 0.080 | 0.122 | 0.088 | 0.189 |
| mE5-small | 357 | 0.123 | 0.078 | 0.122 | 0.087 | 0.190 |
| MiniLM-L12 (multilingual) | 357 | 0.056 | 0.042 | 0.057 | 0.046 | 0.098 |
| Hybrid RRF: BM25F(app)+MiniLM | 357 | 0.059 | 0.040 | 0.060 | 0.044 | 0.104 |
| GVSM [classical] | 357 | 0.022 | 0.020 | 0.023 | 0.021 | 0.024 |
| Char n-gram TF-IDF | 357 | 0.022 | 0.017 | 0.023 | 0.018 | 0.027 |
| Proximal nodes [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.018 | 0.022 |
| Overlapped lists [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.018 | 0.022 |
| Boolean (AND) [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.018 | 0.022 |
| BIM [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.018 | 0.022 |
| Non-overlapped lists [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.018 | 0.022 |
| TF-IDF sum [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.018 | 0.022 |
| BM25 | 357 | 0.020 | 0.017 | 0.020 | 0.018 | 0.022 |
| BM25 [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.017 | 0.022 |
| Term overlap [classical] | 357 | 0.020 | 0.017 | 0.020 | 0.017 | 0.022 |
| BM25F (app) | 357 | 0.020 | 0.014 | 0.020 | 0.015 | 0.022 |
| Fuzzy (AND) [classical] | 357 | 0.017 | 0.014 | 0.017 | 0.015 | 0.021 |
| VSM cosine [classical] | 357 | 0.017 | 0.014 | 0.017 | 0.015 | 0.021 |
| LSI (k=50) [classical] | 357 | 0.017 | 0.014 | 0.017 | 0.015 | 0.021 |
| Extended Boolean (p=2) [classical] | 357 | 0.017 | 0.014 | 0.017 | 0.014 | 0.021 |
| Fuzzy (OR) [classical] | 357 | 0.017 | 0.014 | 0.017 | 0.014 | 0.021 |

### Task B urdu->roman (goal+ex, clean; macro P/R/F1 over intents)



| Method | n | Accuracy | Precision | Recall | F1 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| Hybrid RRF: Translit+BM25+mE5-small | 387 | 0.209 | **0.158** | 0.207 | **0.170** | **0.295** |
| Translit+BM25 | 387 | **0.214** | 0.149 | **0.211** | 0.165 | 0.291 |
| mE5-small | 387 | 0.181 | 0.112 | 0.179 | 0.125 | 0.233 |
| Hybrid RRF: BM25F(app)+mE5-small | 387 | 0.181 | 0.111 | 0.179 | 0.124 | 0.234 |
| Hybrid RRF: BM25F(app)+MiniLM | 387 | 0.103 | 0.067 | 0.100 | 0.074 | 0.151 |
| MiniLM-L12 (multilingual) | 387 | 0.096 | 0.061 | 0.092 | 0.067 | 0.146 |
| BM25 [classical] | 387 | 0.021 | 0.019 | 0.021 | 0.019 | 0.023 |
| TF-IDF sum [classical] | 387 | 0.021 | 0.019 | 0.021 | 0.019 | 0.023 |
| BM25 | 387 | 0.021 | 0.019 | 0.021 | 0.019 | 0.023 |
| BM25F (app) | 387 | 0.021 | 0.019 | 0.021 | 0.019 | 0.023 |
| Proximal nodes [classical] | 387 | 0.021 | 0.017 | 0.021 | 0.019 | 0.023 |
| Overlapped lists [classical] | 387 | 0.021 | 0.017 | 0.021 | 0.019 | 0.023 |
| Term overlap [classical] | 387 | 0.021 | 0.017 | 0.021 | 0.019 | 0.023 |
| Boolean (AND) [classical] | 387 | 0.021 | 0.017 | 0.021 | 0.019 | 0.023 |
| BIM [classical] | 387 | 0.021 | 0.017 | 0.021 | 0.019 | 0.023 |
| Non-overlapped lists [classical] | 387 | 0.021 | 0.017 | 0.021 | 0.019 | 0.023 |
| GVSM [classical] | 387 | 0.018 | 0.017 | 0.019 | 0.018 | 0.021 |
| Char n-gram TF-IDF | 387 | 0.018 | 0.016 | 0.019 | 0.017 | 0.023 |
| Extended Boolean (p=2) [classical] | 387 | 0.018 | 0.015 | 0.019 | 0.016 | 0.021 |
| Fuzzy (AND) [classical] | 387 | 0.018 | 0.015 | 0.019 | 0.016 | 0.021 |
| VSM cosine [classical] | 387 | 0.018 | 0.015 | 0.019 | 0.016 | 0.021 |
| LSI (k=50) [classical] | 387 | 0.018 | 0.015 | 0.019 | 0.016 | 0.020 |
| Fuzzy (OR) [classical] | 387 | 0.016 | 0.013 | 0.016 | 0.014 | 0.020 |
