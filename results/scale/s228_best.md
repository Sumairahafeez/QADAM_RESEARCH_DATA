# s228: 228 scenarios, 785 intents (496 after merging duplicates)

Queries: English 765, Roman Urdu 652, Urdu 765. K = 5.

Pool and fusions selected on `s113`; applied here unchanged.

Route: English -> mE5-small + MiniLM; Roman Urdu -> Translit+BM25+mE5-small + Char n-gram TF-IDF; Urdu -> BM25F(app)+mE5-small + mE5-small + MiniLM

Pools: *Global* columns rank all merged intents of the set; *Within-scenario* ranks only the active scenario's steps.

| System | Language | Global Acc | Global P@5 | Global R@5 | Global MRR | Global nDCG@5 | Within-scenario Acc | Raw global Acc |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MERGED: language-routed fusion | English | 0.712 | 0.178 | 0.888 | 0.792 | 0.810 | 0.936 | 0.452 |
| MERGED: language-routed fusion | Roman Urdu | 0.652 | 0.163 | 0.813 | 0.726 | 0.741 | 0.859 | 0.405 |
| MERGED: language-routed fusion | Urdu | 0.664 | 0.172 | 0.859 | 0.755 | 0.772 | 0.923 | 0.418 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | English | 0.673 | 0.167 | 0.833 | 0.748 | 0.761 | 0.911 | 0.397 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Roman Urdu | 0.609 | 0.163 | 0.813 | 0.698 | 0.719 | 0.862 | 0.356 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Urdu | 0.671 | 0.171 | 0.854 | 0.751 | 0.770 | 0.903 | 0.426 |
| BM25F(app)+mE5-small | English | 0.644 | 0.162 | 0.808 | 0.720 | 0.733 | 0.898 | 0.370 |
| BM25F(app)+mE5-small | Roman Urdu | 0.604 | 0.159 | 0.793 | 0.687 | 0.704 | 0.871 | 0.362 |
| BM25F(app)+mE5-small | Urdu | 0.664 | 0.166 | 0.831 | 0.740 | 0.755 | 0.912 | 0.425 |
| mE5-small | English | 0.671 | 0.170 | 0.852 | 0.750 | 0.768 | 0.915 | 0.412 |
| mE5-small | Roman Urdu | 0.537 | 0.139 | 0.696 | 0.612 | 0.622 | 0.850 | 0.299 |
| mE5-small | Urdu | 0.668 | 0.170 | 0.850 | 0.749 | 0.766 | 0.935 | 0.429 |
| Translit+BM25+mE5-small | English | 0.609 | 0.156 | 0.780 | 0.690 | 0.704 | 0.864 | 0.336 |
| Translit+BM25+mE5-small | Roman Urdu | 0.603 | 0.153 | 0.767 | 0.681 | 0.693 | 0.868 | 0.357 |
| Translit+BM25+mE5-small | Urdu | 0.631 | 0.161 | 0.804 | 0.713 | 0.727 | 0.882 | 0.383 |
