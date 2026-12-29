# new115 replies that also occur word for word in the 113 selection scenarios

Text compared after lower-casing and removing punctuation.

| System | Language | Replies | Repeated | Within Acc, all | Within Acc, repeats removed | Global Acc, all | Global Acc, repeats removed |
|---|---|---:|---:|---:|---:|---:|---:|
| MERGED: language-routed fusion | English | 375 | 58 (15.5%) | 0.968 | 0.962 | 0.811 | 0.785 |
| MERGED: language-routed fusion | Roman Urdu | 314 | 52 (16.6%) | 0.889 | 0.874 | 0.723 | 0.691 |
| MERGED: language-routed fusion | Urdu | 375 | 59 (15.7%) | 0.941 | 0.930 | 0.755 | 0.731 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | English | 375 | 58 (15.5%) | 0.933 | 0.934 | 0.773 | 0.741 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Roman Urdu | 314 | 52 (16.6%) | 0.898 | 0.885 | 0.720 | 0.691 |
| MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | Urdu | 375 | 59 (15.7%) | 0.923 | 0.918 | 0.757 | 0.737 |
| BM25F(app)+mE5-small | English | 375 | 58 (15.5%) | 0.931 | 0.924 | 0.749 | 0.716 |
| BM25F(app)+mE5-small | Roman Urdu | 314 | 52 (16.6%) | 0.898 | 0.885 | 0.678 | 0.637 |
| BM25F(app)+mE5-small | Urdu | 375 | 59 (15.7%) | 0.933 | 0.921 | 0.744 | 0.722 |
| mE5-small | English | 375 | 58 (15.5%) | 0.949 | 0.943 | 0.803 | 0.773 |
| mE5-small | Roman Urdu | 314 | 52 (16.6%) | 0.885 | 0.870 | 0.627 | 0.580 |
| mE5-small | Urdu | 375 | 59 (15.7%) | 0.949 | 0.940 | 0.765 | 0.744 |
