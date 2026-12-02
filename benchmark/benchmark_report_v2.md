# Benchmark report v2

Reference set: 22 Frontiers in Public Health papers (benchmark/reference_set.csv).

| item            |   ours |   ref_median |   ref_p75 | ge_median   | ge_p75   |
|:----------------|-------:|-------------:|----------:|:------------|:---------|
| novelty         |      3 |          3   |         3 | True        | True     |
| gap             |      3 |          3   |         3 | True        | True     |
| data            |      3 |          2   |         3 | True        | True     |
| baselines       |      4 |          1   |         2 | True        | True     |
| sensitivity     |      4 |          1   |         1 | True        | True     |
| statistics      |      4 |          2.5 |         3 | True        | True     |
| robustness      |      3 |          2   |         2 | True        | True     |
| insight         |      3 |          2.5 |         3 | True        | True     |
| reproducibility |      3 |          2   |         2 | True        | True     |
| significance    |      2 |          3   |         3 | False       | False    |
| clarity         |      4 |          3   |         3 | True        | True     |

Totals: ours 36 vs reference median 26, p75 29.
Items below reference median: ['significance']. Novelty >= p75: True. Other items >= p75: 9.
Redundancy check: No reference paper has regimen coverage, syndromic antibiograms or coverage indices as its main contribution (benchmark/rubric_scores.csv main_contribution; scorer keyword scan).

GATE: FAIL
