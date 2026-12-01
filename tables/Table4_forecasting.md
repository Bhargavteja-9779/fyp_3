Table 4. Forecast performance for the lower bound of 3GC coverage (R1), horizons 1-3 years pooled. Negative differences favour P. CIs by country-cluster bootstrap; Holm correction over six comparisons.

| Target                                 | Test set   | Model                                    |   n |   CRPS (pp) |   MAE (pp) |   95% PI coverage | P minus model, CRPS (95% CI)   | Holm p   |
|:---------------------------------------|:-----------|:-----------------------------------------|----:|------------:|-----------:|------------------:|:-------------------------------|:---------|
| pre-registered (all-pathogen L)        | internal   | Persistence                              | 135 |        1.34 |       1.75 |              0.99 | 0.15 (0.02 to 0.28)            | 0.069    |
| pre-registered (all-pathogen L)        | internal   | Mean of last 3 years                     | 135 |        1.77 |       2.52 |              0.98 | -0.28 (-0.57 to -0.04)         | 0.069    |
| pre-registered (all-pathogen L)        | internal   | Local linear trend                       | 135 |        2.9  |       3.95 |              0.88 | -1.42 (-2.10 to -0.80)         | 0.003    |
| pre-registered (all-pathogen L)        | internal   | Damped-trend ETS                         | 135 |        1.85 |       2.7  |              0.84 | -0.37 (-0.69 to -0.10)         | 0.028    |
| pre-registered (all-pathogen L)        | internal   | ARIMA (AICc)                             | 135 |        1.53 |       2.02 |              0.89 | -0.05 (-0.38 to 0.25)          | 0.797    |
| pre-registered (all-pathogen L)        | internal   | Gradient boosting (LightGBM)             | 135 |        2.02 |       2.8  |              0.91 | -0.54 (-0.87 to -0.24)         | 0.003    |
| pre-registered (all-pathogen L)        | internal   | Component model with partial pooling (P) | 135 |        1.49 |       2.05 |              0.98 | -                              | -        |
| pre-registered (all-pathogen L)        | external   | Persistence                              |  36 |        0.84 |       0.74 |              1    | 0.08 (-0.06 to 0.20)           | 0.771    |
| pre-registered (all-pathogen L)        | external   | Mean of last 3 years                     |  36 |        0.91 |       0.92 |              1    | 0.01 (-0.08 to 0.12)           | 1.000    |
| pre-registered (all-pathogen L)        | external   | Local linear trend                       |  36 |        1.29 |       1.59 |              1    | -0.37 (-0.53 to -0.22)         | 0.003    |
| pre-registered (all-pathogen L)        | external   | Damped-trend ETS                         |  36 |        0.74 |       1.03 |              0.97 | 0.18 (0.02 to 0.32)            | 0.092    |
| pre-registered (all-pathogen L)        | external   | ARIMA (AICc)                             |  36 |        0.61 |       0.76 |              1    | 0.31 (0.07 to 0.52)            | 0.060    |
| pre-registered (all-pathogen L)        | external   | Gradient boosting (LightGBM)             |  36 |        1.11 |       1.51 |              1    | -0.19 (-0.81 to 0.30)          | 1.000    |
| pre-registered (all-pathogen L)        | external   | Component model with partial pooling (P) |  36 |        0.92 |       1.1  |              1    | -                              | -        |
| exploratory D2 (spectrum-restricted L) | internal   | Persistence                              | 135 |        1.36 |       1.87 |              0.93 | -0.02 (-0.13 to 0.07)          | 0.672    |
| exploratory D2 (spectrum-restricted L) | internal   | Mean of last 3 years                     | 135 |        1.46 |       2.08 |              0.94 | -0.13 (-0.26 to -0.00)         | 0.144    |
| exploratory D2 (spectrum-restricted L) | internal   | Local linear trend                       | 135 |        1.97 |       2.69 |              0.91 | -0.64 (-1.20 to -0.19)         | 0.003    |
| exploratory D2 (spectrum-restricted L) | internal   | Damped-trend ETS                         | 135 |        1.57 |       2.02 |              0.68 | -0.23 (-0.52 to 0.03)          | 0.182    |
| exploratory D2 (spectrum-restricted L) | internal   | ARIMA (AICc)                             | 135 |        1.53 |       2    |              0.77 | -0.19 (-0.42 to -0.01)         | 0.112    |
| exploratory D2 (spectrum-restricted L) | internal   | Gradient boosting (LightGBM)             | 135 |        1.89 |       2.3  |              0.88 | -0.55 (-0.84 to -0.30)         | 0.003    |
| exploratory D2 (spectrum-restricted L) | internal   | Component model with partial pooling (P) | 135 |        1.33 |       1.76 |              0.98 | -                              | -        |
| exploratory D2 (spectrum-restricted L) | external   | Persistence                              |  36 |        0.83 |       0.98 |              0.92 | -0.01 (-0.16 to 0.16)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Mean of last 3 years                     |  36 |        0.8  |       1.03 |              1    | 0.01 (-0.08 to 0.12)           | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Local linear trend                       |  36 |        0.88 |       1.14 |              1    | -0.07 (-0.37 to 0.23)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Damped-trend ETS                         |  36 |        0.69 |       0.9  |              0.86 | 0.12 (-0.12 to 0.37)           | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | ARIMA (AICc)                             |  36 |        0.82 |       1.14 |              0.83 | -0.00 (-0.17 to 0.20)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Gradient boosting (LightGBM)             |  36 |        1.02 |       1.43 |              1    | -0.21 (-0.58 to 0.09)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Component model with partial pooling (P) |  36 |        0.81 |       0.84 |              1    | -                              | -        |
