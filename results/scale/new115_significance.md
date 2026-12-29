# Routed fusion vs each simpler system, same replies (new115)

Paired bootstrap over scenarios, 10,000 resamples, seed 7. Difference = routed - other. p is two-sided and not corrected for multiple comparisons.

## within, Acc@1

| Language | Compared with | Routed [95% CI] | Other | Difference [95% CI] | p | Better / worse replies |
|---|---|---:|---:|---:|---:|---:|
| English | Char n-gram TF-IDF | 0.968 [0.950, 0.984] | 0.840 | +0.128 [+0.091, +0.168] | 0.0002 | 53 / 5 |
| English | Hybrid RRF: BM25F(app)+MiniLM | 0.968 [0.950, 0.984] | 0.912 | +0.056 [+0.034, +0.079] | 0.0002 | 22 / 1 |
| English | Hybrid RRF: BM25F(app)+mE5-small | 0.968 [0.950, 0.984] | 0.931 | +0.037 [+0.013, +0.063] | 0.0024 | 19 / 5 |
| English | Hybrid RRF: Translit+BM25+mE5-small | 0.968 [0.950, 0.984] | 0.901 | +0.067 [+0.042, +0.094] | 0.0002 | 28 / 3 |
| English | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.968 [0.950, 0.984] | 0.933 | +0.035 [+0.016, +0.056] | 0.0004 | 16 / 3 |
| English | MiniLM-L12 (multilingual) | 0.968 [0.950, 0.984] | 0.936 | +0.032 [+0.016, +0.050] | 0.0002 | 12 / 0 |
| English | mE5-small | 0.968 [0.950, 0.984] | 0.949 | +0.019 [+0.000, +0.037] | 0.0574 | 10 / 3 |
| Roman Urdu | Char n-gram TF-IDF | 0.889 [0.850, 0.924] | 0.863 | +0.025 [+0.006, +0.047] | 0.0204 | 12 / 4 |
| Roman Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.889 [0.850, 0.924] | 0.869 | +0.019 [-0.012, +0.052] | 0.2852 | 20 / 14 |
| Roman Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.889 [0.850, 0.924] | 0.898 | -0.010 [-0.035, +0.016] | 0.5367 | 8 / 11 |
| Roman Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.889 [0.850, 0.924] | 0.892 | -0.003 [-0.028, +0.020] | 0.9043 | 6 / 7 |
| Roman Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.889 [0.850, 0.924] | 0.898 | -0.010 [-0.031, +0.010] | 0.4474 | 5 / 8 |
| Roman Urdu | MiniLM-L12 (multilingual) | 0.889 [0.850, 0.924] | 0.761 | +0.127 [+0.075, +0.180] | 0.0002 | 57 / 17 |
| Roman Urdu | mE5-small | 0.889 [0.850, 0.924] | 0.885 | +0.003 [-0.029, +0.035] | 0.9291 | 15 / 14 |
| Urdu | Char n-gram TF-IDF | 0.941 [0.915, 0.965] | 0.840 | +0.101 [+0.070, +0.133] | 0.0002 | 41 / 3 |
| Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.941 [0.915, 0.965] | 0.912 | +0.029 [+0.011, +0.049] | 0.0028 | 13 / 2 |
| Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.941 [0.915, 0.965] | 0.933 | +0.008 [-0.008, +0.024] | 0.3874 | 6 / 3 |
| Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.941 [0.915, 0.965] | 0.901 | +0.040 [+0.018, +0.062] | 0.0004 | 20 / 5 |
| Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.941 [0.915, 0.965] | 0.923 | +0.019 [+0.005, +0.034] | 0.0128 | 8 / 1 |
| Urdu | MiniLM-L12 (multilingual) | 0.941 [0.915, 0.965] | 0.899 | +0.043 [+0.021, +0.065] | 0.0002 | 18 / 2 |
| Urdu | mE5-small | 0.941 [0.915, 0.965] | 0.949 | -0.008 [-0.027, +0.010] | 0.4984 | 5 / 8 |

## within, MRR

| Language | Compared with | Routed [95% CI] | Other | Difference [95% CI] | p | Better / worse replies |
|---|---|---:|---:|---:|---:|---:|
| English | Char n-gram TF-IDF | 0.984 [0.975, 0.992] | 0.906 | +0.078 [+0.055, +0.102] | 0.0002 | 56 / 5 |
| English | Hybrid RRF: BM25F(app)+MiniLM | 0.984 [0.975, 0.992] | 0.954 | +0.030 [+0.019, +0.042] | 0.0002 | 24 / 1 |
| English | Hybrid RRF: BM25F(app)+mE5-small | 0.984 [0.975, 0.992] | 0.964 | +0.020 [+0.007, +0.033] | 0.0016 | 20 / 5 |
| English | Hybrid RRF: Translit+BM25+mE5-small | 0.984 [0.975, 0.992] | 0.949 | +0.035 [+0.022, +0.048] | 0.0002 | 28 / 3 |
| English | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.984 [0.975, 0.992] | 0.966 | +0.018 [+0.008, +0.029] | 0.0004 | 17 / 3 |
| English | MiniLM-L12 (multilingual) | 0.984 [0.975, 0.992] | 0.967 | +0.017 [+0.009, +0.027] | 0.0002 | 14 / 0 |
| English | mE5-small | 0.984 [0.975, 0.992] | 0.974 | +0.010 [+0.001, +0.020] | 0.0312 | 11 / 3 |
| Roman Urdu | Char n-gram TF-IDF | 0.941 [0.920, 0.960] | 0.925 | +0.015 [+0.005, +0.026] | 0.0030 | 17 / 6 |
| Roman Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.941 [0.920, 0.960] | 0.927 | +0.014 [-0.003, +0.031] | 0.1102 | 27 / 15 |
| Roman Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.941 [0.920, 0.960] | 0.945 | -0.004 [-0.018, +0.009] | 0.5559 | 11 / 14 |
| Roman Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.941 [0.920, 0.960] | 0.942 | -0.002 [-0.015, +0.011] | 0.7919 | 8 / 10 |
| Roman Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.941 [0.920, 0.960] | 0.945 | -0.005 [-0.015, +0.006] | 0.4078 | 8 / 10 |
| Roman Urdu | MiniLM-L12 (multilingual) | 0.941 [0.920, 0.960] | 0.865 | +0.076 [+0.047, +0.105] | 0.0002 | 63 / 18 |
| Roman Urdu | mE5-small | 0.941 [0.920, 0.960] | 0.937 | +0.004 [-0.014, +0.022] | 0.6989 | 16 / 17 |
| Urdu | Char n-gram TF-IDF | 0.969 [0.956, 0.982] | 0.905 | +0.064 [+0.045, +0.085] | 0.0002 | 44 / 5 |
| Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.969 [0.956, 0.982] | 0.954 | +0.015 [+0.006, +0.025] | 0.0012 | 15 / 2 |
| Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.969 [0.956, 0.982] | 0.966 | +0.003 [-0.005, +0.012] | 0.4326 | 7 / 4 |
| Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.969 [0.956, 0.982] | 0.948 | +0.021 [+0.010, +0.033] | 0.0002 | 21 / 5 |
| Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.969 [0.956, 0.982] | 0.960 | +0.009 [+0.002, +0.017] | 0.0186 | 8 / 3 |
| Urdu | MiniLM-L12 (multilingual) | 0.969 [0.956, 0.982] | 0.947 | +0.022 [+0.011, +0.033] | 0.0002 | 20 / 3 |
| Urdu | mE5-small | 0.969 [0.956, 0.982] | 0.974 | -0.005 [-0.015, +0.005] | 0.3436 | 6 / 9 |

## global-merged, Acc@1

| Language | Compared with | Routed [95% CI] | Other | Difference [95% CI] | p | Better / worse replies |
|---|---|---:|---:|---:|---:|---:|
| English | Char n-gram TF-IDF | 0.811 [0.770, 0.851] | 0.664 | +0.147 [+0.102, +0.192] | 0.0002 | 68 / 13 |
| English | Hybrid RRF: BM25F(app)+MiniLM | 0.811 [0.770, 0.851] | 0.733 | +0.077 [+0.041, +0.115] | 0.0004 | 43 / 14 |
| English | Hybrid RRF: BM25F(app)+mE5-small | 0.811 [0.770, 0.851] | 0.749 | +0.061 [+0.024, +0.099] | 0.0020 | 39 / 16 |
| English | Hybrid RRF: Translit+BM25+mE5-small | 0.811 [0.770, 0.851] | 0.712 | +0.099 [+0.055, +0.143] | 0.0002 | 52 / 15 |
| English | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.811 [0.770, 0.851] | 0.773 | +0.037 [+0.005, +0.070] | 0.0220 | 26 / 12 |
| English | MiniLM-L12 (multilingual) | 0.811 [0.770, 0.851] | 0.805 | +0.005 [-0.022, +0.033] | 0.7799 | 16 / 14 |
| English | mE5-small | 0.811 [0.770, 0.851] | 0.803 | +0.008 [-0.019, +0.035] | 0.6367 | 15 / 12 |
| Roman Urdu | Char n-gram TF-IDF | 0.723 [0.668, 0.777] | 0.701 | +0.022 [-0.016, +0.061] | 0.2976 | 24 / 17 |
| Roman Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.723 [0.668, 0.777] | 0.640 | +0.083 [+0.031, +0.136] | 0.0016 | 44 / 18 |
| Roman Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.723 [0.668, 0.777] | 0.678 | +0.045 [+0.003, +0.088] | 0.0474 | 28 / 14 |
| Roman Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.723 [0.668, 0.777] | 0.675 | +0.048 [+0.019, +0.079] | 0.0012 | 21 / 6 |
| Roman Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.723 [0.668, 0.777] | 0.720 | +0.003 [-0.037, +0.043] | 0.9509 | 18 / 17 |
| Roman Urdu | MiniLM-L12 (multilingual) | 0.723 [0.668, 0.777] | 0.519 | +0.204 [+0.151, +0.259] | 0.0002 | 75 / 11 |
| Roman Urdu | mE5-small | 0.723 [0.668, 0.777] | 0.627 | +0.096 [+0.051, +0.142] | 0.0002 | 40 / 10 |
| Urdu | Char n-gram TF-IDF | 0.755 [0.707, 0.802] | 0.709 | +0.045 [+0.008, +0.083] | 0.0252 | 36 / 19 |
| Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.755 [0.707, 0.802] | 0.731 | +0.024 [-0.005, +0.054] | 0.1358 | 19 / 10 |
| Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.755 [0.707, 0.802] | 0.744 | +0.011 [-0.021, +0.044] | 0.5909 | 19 / 15 |
| Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.755 [0.707, 0.802] | 0.717 | +0.037 [+0.003, +0.071] | 0.0354 | 29 / 15 |
| Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.755 [0.707, 0.802] | 0.757 | -0.003 [-0.029, +0.024] | 0.8949 | 11 / 12 |
| Urdu | MiniLM-L12 (multilingual) | 0.755 [0.707, 0.802] | 0.720 | +0.035 [-0.003, +0.073] | 0.0820 | 28 / 15 |
| Urdu | mE5-small | 0.755 [0.707, 0.802] | 0.765 | -0.011 [-0.037, +0.016] | 0.4754 | 13 / 17 |

## global-merged, MRR

| Language | Compared with | Routed [95% CI] | Other | Difference [95% CI] | p | Better / worse replies |
|---|---|---:|---:|---:|---:|---:|
| English | Char n-gram TF-IDF | 0.878 [0.851, 0.904] | 0.749 | +0.129 [+0.098, +0.161] | 0.0002 | 112 / 21 |
| English | Hybrid RRF: BM25F(app)+MiniLM | 0.878 [0.851, 0.904] | 0.807 | +0.071 [+0.046, +0.097] | 0.0002 | 77 / 24 |
| English | Hybrid RRF: BM25F(app)+mE5-small | 0.878 [0.851, 0.904] | 0.817 | +0.061 [+0.036, +0.087] | 0.0002 | 71 / 30 |
| English | Hybrid RRF: Translit+BM25+mE5-small | 0.878 [0.851, 0.904] | 0.787 | +0.091 [+0.061, +0.123] | 0.0002 | 86 / 26 |
| English | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.878 [0.851, 0.904] | 0.841 | +0.037 [+0.016, +0.059] | 0.0004 | 52 / 25 |
| English | MiniLM-L12 (multilingual) | 0.878 [0.851, 0.904] | 0.869 | +0.009 [-0.009, +0.027] | 0.3262 | 42 / 23 |
| English | mE5-small | 0.878 [0.851, 0.904] | 0.863 | +0.015 [-0.002, +0.034] | 0.0814 | 44 / 23 |
| Roman Urdu | Char n-gram TF-IDF | 0.794 [0.750, 0.837] | 0.784 | +0.011 [-0.011, +0.032] | 0.3348 | 61 / 39 |
| Roman Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.794 [0.750, 0.837] | 0.716 | +0.078 [+0.042, +0.115] | 0.0002 | 82 / 42 |
| Roman Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.794 [0.750, 0.837] | 0.766 | +0.028 [+0.001, +0.056] | 0.0454 | 59 / 41 |
| Roman Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.794 [0.750, 0.837] | 0.752 | +0.042 [+0.023, +0.062] | 0.0002 | 65 / 26 |
| Roman Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.794 [0.750, 0.837] | 0.790 | +0.004 [-0.021, +0.029] | 0.7569 | 40 / 48 |
| Roman Urdu | MiniLM-L12 (multilingual) | 0.794 [0.750, 0.837] | 0.591 | +0.204 [+0.161, +0.248] | 0.0002 | 127 / 28 |
| Roman Urdu | mE5-small | 0.794 [0.750, 0.837] | 0.699 | +0.095 [+0.060, +0.131] | 0.0002 | 85 / 36 |
| Urdu | Char n-gram TF-IDF | 0.834 [0.802, 0.867] | 0.781 | +0.054 [+0.026, +0.082] | 0.0004 | 85 / 33 |
| Urdu | Hybrid RRF: BM25F(app)+MiniLM | 0.834 [0.802, 0.867] | 0.804 | +0.030 [+0.011, +0.050] | 0.0016 | 67 / 26 |
| Urdu | Hybrid RRF: BM25F(app)+mE5-small | 0.834 [0.802, 0.867] | 0.817 | +0.017 [-0.005, +0.041] | 0.1314 | 60 / 30 |
| Urdu | Hybrid RRF: Translit+BM25+mE5-small | 0.834 [0.802, 0.867] | 0.787 | +0.048 [+0.024, +0.072] | 0.0002 | 76 / 30 |
| Urdu | MERGED: best fusion (mE5-small + BM25F(app)+MiniLM + Char n-gram TF-IDF) | 0.834 [0.802, 0.867] | 0.831 | +0.003 [-0.014, +0.021] | 0.7009 | 47 / 32 |
| Urdu | MiniLM-L12 (multilingual) | 0.834 [0.802, 0.867] | 0.794 | +0.041 [+0.015, +0.067] | 0.0038 | 72 / 30 |
| Urdu | mE5-small | 0.834 [0.802, 0.867] | 0.834 | +0.000 [-0.018, +0.018] | 0.9631 | 54 / 33 |
