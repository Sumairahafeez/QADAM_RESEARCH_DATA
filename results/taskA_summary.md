# Task A: scenario search (79 team-written queries, 113 scenarios)

Relevant = grade ≥ 1. Hit@k = a relevant scenario in the top k. MRR cut at rank 10. R@10 and nDCG@10 as defined in the repo's `scripts/eval_search.py`. Rows marked `[eval_models, top-10]` are the repo's classic-model rankers, which return top-10 lists only. Δ = paired bootstrap vs Field BM25 (app) (1000 resamples); * p < 0.05, ** p < 0.005. Type sizes: en 40, ru 17, vocab 7, ur 6, typo 5, prefix 4: the per-type numbers, especially Urdu (6), are far too small for firm conclusions.

## Query type: all (n = 79)

| Method | Hit@1 | Hit@5 | MRR@10 | R@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| Hybrid RRF: FieldBM25(app)+MiniLM | 0.911 | 0.987 | 0.940 | 0.815 | 0.831 |
| Hybrid RRF: FieldBM25(app)+mE5-small | 0.886 | 0.987 | 0.926 | 0.821 | 0.823 |
| Hybrid RRF: Translit+BM25+mE5-small | 0.886 | 0.949 | 0.914 | 0.771 | 0.787 |
| Field BM25 (app) | 0.873 | 0.962 | 0.908 | 0.769 | 0.793 |
| BM25, one field | 0.873 | 0.962 | 0.908 | 0.764 | 0.788 |
| Char n-gram TF-IDF | 0.848 | 0.962 | 0.897 | 0.785 | 0.788 |
| mE5-small | 0.823 | 0.962 | 0.889 | 0.772 | 0.770 |
| Proximal nodes [eval_models, top-10] | 0.797 | 0.861 | 0.823* | 0.684 | 0.706 |
| Translit+BM25 | 0.772* | 0.899 | 0.822* | 0.647 | 0.690 |
| BM25 [eval_models, top-10] | 0.797 | 0.861 | 0.819** | 0.686 | 0.703 |
| Field BM25 (no prefix/typo) [eval_models, top-10] | 0.772** | 0.861 | 0.805** | 0.688 | 0.703 |
| Non-overlapped lists [eval_models, top-10] | 0.759* | 0.861 | 0.803* | 0.672 | 0.681 |
| BIM [eval_models, top-10] | 0.759* | 0.848 | 0.802** | 0.675 | 0.685 |
| MiniLM-L12 (multilingual) | 0.734* | 0.861 | 0.800* | 0.720 | 0.698 |
| LSI (k=50) [eval_models, top-10] | 0.759** | 0.835 | 0.794** | 0.748 | 0.730 |
| Term overlap [eval_models, top-10] | 0.747** | 0.848 | 0.792** | 0.645 | 0.652 |
| GVSM [eval_models, top-10] | 0.734** | 0.848 | 0.787** | 0.747 | 0.730 |
| Extended Boolean (p=2) [eval_models, top-10] | 0.722** | 0.861 | 0.785** | 0.685 | 0.688 |
| TF-IDF cosine | 0.734* | 0.848 | 0.780** | 0.679 | 0.686 |
| VSM cosine [eval_models, top-10] | 0.734* | 0.848 | 0.780** | 0.679 | 0.686 |
| Overlapped lists [eval_models, top-10] | 0.709** | 0.861 | 0.775** | 0.670 | 0.672 |
| Fuzzy (AND) [eval_models, top-10] | 0.696** | 0.785 | 0.737** | 0.433 | 0.532 |
| TF-IDF sum [eval_models, top-10] | 0.608** | 0.848 | 0.716** | 0.666 | 0.645 |
| Fuzzy (OR) [eval_models, top-10] | 0.582** | 0.848 | 0.695** | 0.657 | 0.623 |

## Query type: ru (n = 17)

| Method | Hit@1 | Hit@5 | MRR@10 | R@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| Hybrid RRF: Translit+BM25+mE5-small | 0.882 | 0.941 | 0.901 | 0.697 | 0.725 |
| Proximal nodes [eval_models, top-10] | 0.882 | 0.882 | 0.889 | 0.659 | 0.717 |
| BM25 [eval_models, top-10] | 0.882 | 0.882 | 0.888 | 0.700 | 0.716 |
| Hybrid RRF: FieldBM25(app)+MiniLM | 0.824 | 0.941 | 0.868 | 0.681 | 0.665 |
| Char n-gram TF-IDF | 0.824 | 0.941 | 0.865 | 0.782 | 0.760 |
| Field BM25 (app) | 0.824 | 0.882 | 0.863 | 0.713 | 0.711 |
| BM25, one field | 0.824 | 0.882 | 0.863 | 0.713 | 0.712 |
| Field BM25 (no prefix/typo) [eval_models, top-10] | 0.824 | 0.882 | 0.853 | 0.684 | 0.698 |
| LSI (k=50) [eval_models, top-10] | 0.824 | 0.882 | 0.843 | 0.801 | 0.752 |
| Extended Boolean (p=2) [eval_models, top-10] | 0.765 | 0.882 | 0.830 | 0.691 | 0.700 |
| mE5-small | 0.765 | 0.882 | 0.826 | 0.662 | 0.667 |
| Hybrid RRF: FieldBM25(app)+mE5-small | 0.765 | 0.941 | 0.825 | 0.736 | 0.698 |
| Overlapped lists [eval_models, top-10] | 0.765 | 0.882 | 0.824 | 0.684 | 0.693 |
| GVSM [eval_models, top-10] | 0.765 | 0.882 | 0.824 | 0.813 | 0.756 |
| TF-IDF cosine | 0.765 | 0.882 | 0.820 | 0.691 | 0.702 |
| VSM cosine [eval_models, top-10] | 0.765 | 0.882 | 0.820 | 0.691 | 0.702 |
| Non-overlapped lists [eval_models, top-10] | 0.765 | 0.882 | 0.815 | 0.659 | 0.659 |
| BIM [eval_models, top-10] | 0.765 | 0.824 | 0.808 | 0.659 | 0.656 |
| Term overlap [eval_models, top-10] | 0.706 | 0.824 | 0.778* | 0.644 | 0.616 |
| TF-IDF sum [eval_models, top-10] | 0.647 | 0.882 | 0.771 | 0.691 | 0.677 |
| Fuzzy (OR) [eval_models, top-10] | 0.647 | 0.882 | 0.752* | 0.668 | 0.629 |
| Translit+BM25 | 0.647 | 0.824 | 0.727 | 0.596 | 0.600 |
| Fuzzy (AND) [eval_models, top-10] | 0.647 | 0.706 | 0.683* | 0.287 | 0.424 |
| MiniLM-L12 (multilingual) | 0.588* | 0.765 | 0.667** | 0.477 | 0.473 |

## Query type: ur (n = 6)

| Method | Hit@1 | Hit@5 | MRR@10 | R@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| Field BM25 (app) | 1.000 | 1.000 | 1.000 | 0.769 | 0.889 |
| BM25, one field | 1.000 | 1.000 | 1.000 | 0.769 | 0.863 |
| Field BM25 (no prefix/typo) [eval_models, top-10] | 1.000 | 1.000 | 1.000 | 0.769 | 0.889 |
| Proximal nodes [eval_models, top-10] | 1.000 | 1.000 | 1.000 | 0.779 | 0.885 |
| BM25 [eval_models, top-10] | 1.000 | 1.000 | 1.000 | 0.769 | 0.864 |
| Extended Boolean (p=2) [eval_models, top-10] | 1.000 | 1.000 | 1.000 | 0.769 | 0.841 |
| Translit+BM25 | 1.000 | 1.000 | 1.000 | 0.754 | 0.871 |
| Char n-gram TF-IDF | 1.000 | 1.000 | 1.000 | 0.867 | 0.845 |
| MiniLM-L12 (multilingual) | 1.000 | 1.000 | 1.000 | 0.776 | 0.827 |
| mE5-small | 1.000 | 1.000 | 1.000 | 0.867 | 0.885 |
| Hybrid RRF: FieldBM25(app)+mE5-small | 1.000 | 1.000 | 1.000 | 0.900 | 0.917 |
| Hybrid RRF: Translit+BM25+mE5-small | 1.000 | 1.000 | 1.000 | 0.754 | 0.879 |
| Hybrid RRF: FieldBM25(app)+MiniLM | 1.000 | 1.000 | 1.000 | 0.900 | 0.902 |
| TF-IDF cosine | 0.833 | 1.000 | 0.917 | 0.769 | 0.810 |
| Term overlap [eval_models, top-10] | 0.833 | 1.000 | 0.917 | 0.746 | 0.762 |
| Fuzzy (AND) [eval_models, top-10] | 0.833 | 1.000 | 0.917 | 0.412 | 0.544 |
| BIM [eval_models, top-10] | 0.833 | 1.000 | 0.917 | 0.779 | 0.833 |
| Non-overlapped lists [eval_models, top-10] | 0.833 | 1.000 | 0.917 | 0.779 | 0.833 |
| VSM cosine [eval_models, top-10] | 0.833 | 1.000 | 0.917 | 0.769 | 0.810 |
| GVSM [eval_models, top-10] | 0.833 | 1.000 | 0.917 | 0.911 | 0.881 |
| LSI (k=50) [eval_models, top-10] | 0.833 | 1.000 | 0.917 | 0.944 | 0.895 |
| Overlapped lists [eval_models, top-10] | 0.500* | 1.000 | 0.750* | 0.769 | 0.728 |
| TF-IDF sum [eval_models, top-10] | 0.500* | 1.000 | 0.722* | 0.769 | 0.705 |
| Fuzzy (OR) [eval_models, top-10] | 0.500* | 1.000 | 0.708* | 0.769 | 0.703 |

## Query type: en (n = 40)

| Method | Hit@1 | Hit@5 | MRR@10 | R@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| Hybrid RRF: FieldBM25(app)+MiniLM | 0.975 | 1.000 | 0.988 | 0.921 | 0.931 |
| BIM [eval_models, top-10] | 0.950 | 1.000 | 0.975 | 0.885 | 0.888 |
| Non-overlapped lists [eval_models, top-10] | 0.950 | 1.000 | 0.975 | 0.879 | 0.878 |
| Hybrid RRF: FieldBM25(app)+mE5-small | 0.950 | 1.000 | 0.975 | 0.891 | 0.900 |
| Hybrid RRF: Translit+BM25+mE5-small | 0.950 | 1.000 | 0.975 | 0.858 | 0.880 |
| Proximal nodes [eval_models, top-10] | 0.950 | 1.000 | 0.971 | 0.903 | 0.896 |
| Term overlap [eval_models, top-10] | 0.950 | 1.000 | 0.969 | 0.831 | 0.846 |
| BM25 [eval_models, top-10] | 0.950 | 1.000 | 0.967 | 0.894 | 0.893 |
| MiniLM-L12 (multilingual) | 0.925 | 1.000 | 0.963 | 0.935 | 0.903 |
| Field BM25 (app) | 0.925 | 1.000 | 0.954 | 0.904 | 0.896 |
| BM25, one field | 0.925 | 1.000 | 0.954 | 0.894 | 0.886 |
| Field BM25 (no prefix/typo) [eval_models, top-10] | 0.925 | 1.000 | 0.954 | 0.904 | 0.896 |
| LSI (k=50) [eval_models, top-10] | 0.925 | 0.975 | 0.954 | 0.884 | 0.888 |
| Overlapped lists [eval_models, top-10] | 0.925 | 1.000 | 0.950 | 0.861 | 0.859 |
| mE5-small | 0.900 | 1.000 | 0.946 | 0.858 | 0.863 |
| GVSM [eval_models, top-10] | 0.900 | 1.000 | 0.944 | 0.888 | 0.893 |
| Char n-gram TF-IDF | 0.900 | 0.975 | 0.935 | 0.860 | 0.863 |
| Extended Boolean (p=2) [eval_models, top-10] | 0.875 | 1.000 | 0.933 | 0.895 | 0.874 |
| TF-IDF cosine | 0.900 | 1.000 | 0.932 | 0.880 | 0.873 |
| VSM cosine [eval_models, top-10] | 0.900 | 1.000 | 0.932 | 0.880 | 0.873 |
| Translit+BM25 | 0.875 | 1.000 | 0.920 | 0.782 | 0.819 |
| Fuzzy (AND) [eval_models, top-10] | 0.900 | 0.925 | 0.912 | 0.623 | 0.728 |
| TF-IDF sum [eval_models, top-10] | 0.775 | 0.975 | 0.864 | 0.852 | 0.817 |
| Fuzzy (OR) [eval_models, top-10] | 0.725 | 0.975 | 0.833 | 0.851 | 0.798 |

## Query type: typo (n = 5)

| Method | Hit@1 | Hit@5 | MRR@10 | R@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| Field BM25 (app) | 1.000 | 1.000 | 1.000 | 0.649 | 0.804 |
| BM25, one field | 1.000 | 1.000 | 1.000 | 0.649 | 0.804 |
| Translit+BM25 | 1.000 | 1.000 | 1.000 | 0.649 | 0.797 |
| Char n-gram TF-IDF | 1.000 | 1.000 | 1.000 | 0.739 | 0.825 |
| Hybrid RRF: FieldBM25(app)+mE5-small | 1.000 | 1.000 | 1.000 | 0.768 | 0.852 |
| Hybrid RRF: Translit+BM25+mE5-small | 1.000 | 1.000 | 1.000 | 0.768 | 0.848 |
| Hybrid RRF: FieldBM25(app)+MiniLM | 1.000 | 1.000 | 1.000 | 0.714 | 0.842 |
| mE5-small | 0.800 | 1.000 | 0.900 | 0.608 | 0.649 |
| MiniLM-L12 (multilingual) | 0.200 | 0.400 | 0.320 | 0.325 | 0.280 |
| TF-IDF cosine | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| Field BM25 (no prefix/typo) [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| Proximal nodes [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| Overlapped lists [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| BM25 [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| Extended Boolean (p=2) [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| Term overlap [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| Fuzzy (AND) [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| BIM [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| Non-overlapped lists [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| VSM cosine [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| GVSM [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.175 | 0.191 |
| Fuzzy (OR) [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |
| LSI (k=50) [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.125 | 0.160 |
| TF-IDF sum [eval_models, top-10] | 0.200 | 0.200 | 0.200 | 0.075 | 0.130 |

## Query type: prefix (n = 4)

| Method | Hit@1 | Hit@5 | MRR@10 | R@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| Field BM25 (app) | 1.000 | 1.000 | 1.000 | 0.768 | 0.885 |
| BM25, one field | 1.000 | 1.000 | 1.000 | 0.768 | 0.885 |
| Char n-gram TF-IDF | 1.000 | 1.000 | 1.000 | 0.768 | 0.885 |
| Hybrid RRF: FieldBM25(app)+mE5-small | 1.000 | 1.000 | 1.000 | 0.830 | 0.898 |
| Hybrid RRF: FieldBM25(app)+MiniLM | 1.000 | 1.000 | 1.000 | 0.768 | 0.889 |
| mE5-small | 0.250 | 1.000 | 0.583 | 0.759 | 0.589 |
| Hybrid RRF: Translit+BM25+mE5-small | 0.250 | 0.500 | 0.390 | 0.759 | 0.468 |
| Translit+BM25 | 0.250 | 0.250 | 0.250 | 0.125 | 0.210 |
| MiniLM-L12 (multilingual) | 0.000 | 0.250 | 0.192 | 0.348 | 0.225 |
| TF-IDF cosine | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Field BM25 (no prefix/typo) [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Proximal nodes [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Overlapped lists [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| BM25 [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Extended Boolean (p=2) [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Term overlap [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Fuzzy (AND) [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| BIM [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Non-overlapped lists [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| VSM cosine [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GVSM [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Fuzzy (OR) [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| LSI (k=50) [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| TF-IDF sum [eval_models, top-10] | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

## Query type: vocab (n = 7)

| Method | Hit@1 | Hit@5 | MRR@10 | R@10 | nDCG@10 |
|---|---:|---:|---:|---:|---:|
| mE5-small | 0.714 | 0.857 | 0.786 | 0.587 | 0.581 |
| Hybrid RRF: Translit+BM25+mE5-small | 0.714 | 0.857 | 0.762 | 0.474 | 0.468 |
| Hybrid RRF: FieldBM25(app)+mE5-small | 0.571 | 1.000 | 0.726 | 0.587 | 0.540 |
| Hybrid RRF: FieldBM25(app)+MiniLM | 0.571 | 1.000 | 0.719 | 0.564 | 0.558 |
| MiniLM-L12 (multilingual) | 0.571 | 0.857 | 0.714 | 0.526 | 0.527 |
| Proximal nodes [eval_models, top-10] | 0.429 | 0.857 | 0.583 | 0.240 | 0.261 |
| Term overlap [eval_models, top-10] | 0.429 | 0.857 | 0.583 | 0.276 | 0.287 |
| BIM [eval_models, top-10] | 0.429 | 0.857 | 0.583 | 0.240 | 0.261 |
| Non-overlapped lists [eval_models, top-10] | 0.429 | 0.857 | 0.583 | 0.240 | 0.261 |
| Field BM25 (app) | 0.429 | 0.857 | 0.560 | 0.222 | 0.261 |
| BM25, one field | 0.429 | 0.857 | 0.560 | 0.222 | 0.275 |
| Field BM25 (no prefix/typo) [eval_models, top-10] | 0.429 | 0.857 | 0.560 | 0.222 | 0.261 |
| BM25 [eval_models, top-10] | 0.429 | 0.857 | 0.560 | 0.222 | 0.259 |
| GVSM [eval_models, top-10] | 0.429 | 0.714 | 0.560 | 0.476 | 0.407 |
| TF-IDF cosine | 0.429 | 0.714 | 0.556 | 0.240 | 0.262 |
| VSM cosine [eval_models, top-10] | 0.429 | 0.714 | 0.556 | 0.240 | 0.262 |
| Overlapped lists [eval_models, top-10] | 0.286 | 0.857 | 0.536 | 0.261 | 0.280 |
| Translit+BM25 | 0.429 | 0.714 | 0.536 | 0.207 | 0.217 |
| LSI (k=50) [eval_models, top-10] | 0.429 | 0.714 | 0.532 | 0.548 | 0.457 |
| Char n-gram TF-IDF | 0.286 | 0.857 | 0.532 | 0.335 | 0.297 |
| Extended Boolean (p=2) [eval_models, top-10] | 0.286 | 0.857 | 0.512 | 0.222 | 0.256 |
| Fuzzy (AND) [eval_models, top-10] | 0.286 | 0.857 | 0.512 | 0.222 | 0.256 |
| Fuzzy (OR) [eval_models, top-10] | 0.286 | 0.857 | 0.512 | 0.222 | 0.246 |
| TF-IDF sum [eval_models, top-10] | 0.286 | 0.857 | 0.512 | 0.261 | 0.268 |
