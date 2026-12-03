Table 4. Forecast performance for the lower bound of 3GC coverage (R1), horizons 1-3 years pooled. Negative differences favour P. CIs by country-cluster bootstrap (2,000 resamples); Holm correction over six comparisons for the pre-registered internal test only; (floor) = smallest attainable value 6/2,000. External rows (6 countries) are descriptive; the exact sign-flip test, per-country external differences, per-horizon and leave-one-country-out results were added during review (post hoc re-analyses of archived test predictions) and are reported in the text; exploratory spectrum-restricted results are in Supplementary Table S8.

| Test set   | Model                                    |   n |   CRPS (pp) |   MAE (pp) |   95% PI coverage | P minus model, CRPS (95% CI)   | Holm p        |
|:-----------|:-----------------------------------------|----:|------------:|-----------:|------------------:|:-------------------------------|:--------------|
| internal   | Persistence                              | 135 |        1.34 |       1.75 |              0.99 | 0.15 (0.02 to 0.28)            | 0.069         |
| internal   | Mean of last 3 years                     | 135 |        1.77 |       2.52 |              0.98 | -0.28 (-0.57 to -0.04)         | 0.069         |
| internal   | Local linear trend                       | 135 |        2.9  |       3.95 |              0.88 | -1.42 (-2.10 to -0.80)         | 0.003 (floor) |
| internal   | Damped-trend ETS                         | 135 |        1.85 |       2.7  |              0.84 | -0.37 (-0.69 to -0.10)         | 0.028         |
| internal   | ARIMA (AICc)                             | 135 |        1.53 |       2.02 |              0.89 | -0.05 (-0.38 to 0.25)          | 0.797         |
| internal   | Gradient boosting (LightGBM)             | 135 |        2.02 |       2.8  |              0.91 | -0.54 (-0.87 to -0.24)         | 0.003 (floor) |
| internal   | Component model with partial pooling (P) | 135 |        1.49 |       2.05 |              0.98 | -                              | -             |
| external   | Persistence                              |  36 |        0.84 |       0.74 |              1    | 0.08 (-0.06 to 0.20)           | descriptive   |
| external   | Mean of last 3 years                     |  36 |        0.91 |       0.92 |              1    | 0.01 (-0.08 to 0.12)           | descriptive   |
| external   | Local linear trend                       |  36 |        1.29 |       1.59 |              1    | -0.37 (-0.53 to -0.22)         | descriptive   |
| external   | Damped-trend ETS                         |  36 |        0.74 |       1.03 |              0.97 | 0.18 (0.02 to 0.32)            | descriptive   |
| external   | ARIMA (AICc)                             |  36 |        0.61 |       0.76 |              1    | 0.31 (0.07 to 0.52)            | descriptive   |
| external   | Gradient boosting (LightGBM)             |  36 |        1.11 |       1.51 |              1    | -0.19 (-0.81 to 0.30)          | descriptive   |
| external   | Component model with partial pooling (P) |  36 |        0.92 |       1.1  |              1    | -                              | -             |
