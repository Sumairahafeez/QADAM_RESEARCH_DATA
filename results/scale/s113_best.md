# s113: 113 scenarios, 386 intents (260 after merging duplicates)

Queries: English 390, Roman Urdu 338, Urdu 390. K = 5.

Pool and fusions selected on `s113` (this set).

Route: English -> mE5-small + MiniLM; Roman Urdu -> Translit+BM25+mE5-small + Char n-gram TF-IDF; Urdu -> BM25F(app)+mE5-small + mE5-small + MiniLM

Pools: *Global* columns rank all merged intents of the set; *Within-scenario* ranks only the active scenario's steps.

| System | Language | Global Acc | Global P@5 | Global R@5 | Global MRR | Global nDCG@5 | Within-scenario Acc | Raw global Acc |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| MERGED: language-routed fusion | English | 0.690 | 0.175 | 0.874 | 0.771 | 0.791 | 0.900 | 0.436 |
| MERGED: language-routed fusion | Roman Urdu | 0.636 | 0.157 | 0.787 | 0.708 | 0.718 | 0.834 | 0.385 |
| MERGED: language-routed fusion | Urdu | 0.662 | 0.171 | 0.854 | 0.750 | 0.767 | 0.905 | 0.431 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | English | 0.644 | 0.159 | 0.797 | 0.716 | 0.725 | 0.882 | 0.369 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Roman Urdu | 0.601 | 0.159 | 0.793 | 0.685 | 0.703 | 0.828 | 0.352 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Urdu | 0.656 | 0.165 | 0.823 | 0.734 | 0.747 | 0.874 | 0.410 |
| BM25F(app)+mE5-small | English | 0.608 | 0.153 | 0.764 | 0.686 | 0.694 | 0.859 | 0.341 |
| BM25F(app)+mE5-small | Roman Urdu | 0.592 | 0.154 | 0.769 | 0.676 | 0.689 | 0.852 | 0.349 |
| BM25F(app)+mE5-small | Urdu | 0.651 | 0.159 | 0.797 | 0.723 | 0.731 | 0.882 | 0.405 |
| mE5-small | English | 0.621 | 0.165 | 0.826 | 0.715 | 0.734 | 0.882 | 0.379 |
| mE5-small | Roman Urdu | 0.527 | 0.137 | 0.686 | 0.602 | 0.610 | 0.817 | 0.287 |
| mE5-small | Urdu | 0.646 | 0.172 | 0.859 | 0.738 | 0.761 | 0.921 | 0.415 |
| Translit+BM25+mE5-small | English | 0.574 | 0.146 | 0.731 | 0.649 | 0.659 | 0.815 | 0.318 |
| Translit+BM25+mE5-small | Roman Urdu | 0.595 | 0.154 | 0.772 | 0.674 | 0.691 | 0.846 | 0.343 |
| Translit+BM25+mE5-small | Urdu | 0.628 | 0.157 | 0.787 | 0.706 | 0.717 | 0.854 | 0.379 |
