# new115: 115 scenarios, 399 intents (268 after merging duplicates)

Queries: English 375, Roman Urdu 314, Urdu 375. K = 5.

Pool and fusions selected on `s113`; applied here unchanged.

Route: English -> mE5-small + MiniLM; Roman Urdu -> Translit+BM25+mE5-small + Char n-gram TF-IDF; Urdu -> BM25F(app)+mE5-small + mE5-small + MiniLM

Pools: *Global* columns rank all merged intents of the set; *Within-scenario* ranks only the active scenario's steps.

| System | Language | Global Acc | Global P@5 | Global R@5 | Global MRR | Global nDCG@5 | Within-scenario Acc | Raw global Acc |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MERGED: language-routed fusion | English | 0.811 | 0.194 | 0.968 | 0.878 | 0.898 | 0.968 | 0.565 |
| MERGED: language-routed fusion | Roman Urdu | 0.723 | 0.173 | 0.866 | 0.794 | 0.806 | 0.889 | 0.490 |
| MERGED: language-routed fusion | Urdu | 0.755 | 0.188 | 0.941 | 0.834 | 0.857 | 0.941 | 0.531 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | English | 0.773 | 0.184 | 0.920 | 0.841 | 0.856 | 0.933 | 0.512 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Roman Urdu | 0.720 | 0.176 | 0.879 | 0.790 | 0.807 | 0.898 | 0.497 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Urdu | 0.757 | 0.185 | 0.923 | 0.831 | 0.849 | 0.923 | 0.539 |
| BM25F(app)+mE5-small | English | 0.749 | 0.181 | 0.904 | 0.817 | 0.835 | 0.931 | 0.491 |
| BM25F(app)+mE5-small | Roman Urdu | 0.678 | 0.173 | 0.863 | 0.766 | 0.785 | 0.898 | 0.452 |
| BM25F(app)+mE5-small | Urdu | 0.744 | 0.181 | 0.904 | 0.817 | 0.834 | 0.933 | 0.523 |
| mE5-small | English | 0.803 | 0.187 | 0.936 | 0.863 | 0.877 | 0.949 | 0.555 |
| mE5-small | Roman Urdu | 0.627 | 0.160 | 0.799 | 0.699 | 0.715 | 0.885 | 0.408 |
| mE5-small | Urdu | 0.765 | 0.184 | 0.920 | 0.834 | 0.851 | 0.949 | 0.549 |
| BM25F(app)+MiniLM | English | 0.733 | 0.180 | 0.899 | 0.807 | 0.824 | 0.912 | 0.480 |
| BM25F(app)+MiniLM | Roman Urdu | 0.640 | 0.161 | 0.806 | 0.716 | 0.730 | 0.869 | 0.420 |
| BM25F(app)+MiniLM | Urdu | 0.731 | 0.180 | 0.901 | 0.804 | 0.823 | 0.912 | 0.504 |
