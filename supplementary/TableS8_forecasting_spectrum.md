Supplementary Table S8. Forecast performance for spectrum-restricted 3GC coverage (exploratory, deviation D2), descriptive.

| Test set   | Model                                          |   n |   CRPS (pp) |   MAE (pp) |   95% PI coverage | Mean 95% PI width (pp)   | P minus model, CRPS (95% CI)   | Holm p      |
|:-----------|:-----------------------------------------------|----:|------------:|-----------:|------------------:|:-------------------------|:-------------------------------|:------------|
| internal   | Persistence                                    | 135 |        1.36 |       1.87 |              0.93 | -                        | -0.02 (-0.13 to 0.07)          | descriptive |
| internal   | Mean of last 3 years                           | 135 |        1.46 |       2.08 |              0.94 | -                        | -0.13 (-0.26 to -0.00)         | descriptive |
| internal   | Local linear trend                             | 135 |        1.97 |       2.69 |              0.91 | -                        | -0.64 (-1.20 to -0.19)         | descriptive |
| internal   | Damped-trend ETS                               | 135 |        1.57 |       2.02 |              0.68 | -                        | -0.23 (-0.52 to 0.03)          | descriptive |
| internal   | ARIMA (AICc)                                   | 135 |        1.53 |       2    |              0.77 | -                        | -0.19 (-0.42 to -0.01)         | descriptive |
| internal   | Gradient boosting (LightGBM)                   | 135 |        1.89 |       2.3  |              0.88 | -                        | -0.55 (-0.84 to -0.30)         | descriptive |
| internal   | Component damped-trend model, pooled drift (P) | 135 |        1.33 |       1.76 |              0.98 | -                        | -                              | -           |
| external   | Persistence                                    |  36 |        0.83 |       0.98 |              0.92 | -                        | -0.01 (-0.16 to 0.16)          | descriptive |
| external   | Mean of last 3 years                           |  36 |        0.8  |       1.03 |              1    | -                        | 0.01 (-0.08 to 0.12)           | descriptive |
| external   | Local linear trend                             |  36 |        0.88 |       1.14 |              1    | -                        | -0.07 (-0.37 to 0.23)          | descriptive |
| external   | Damped-trend ETS                               |  36 |        0.69 |       0.9  |              0.86 | -                        | 0.12 (-0.12 to 0.37)           | descriptive |
| external   | ARIMA (AICc)                                   |  36 |        0.82 |       1.14 |              0.83 | -                        | -0.00 (-0.17 to 0.20)          | descriptive |
| external   | Gradient boosting (LightGBM)                   |  36 |        1.02 |       1.43 |              1    | -                        | -0.21 (-0.58 to 0.09)          | descriptive |
| external   | Component damped-trend model, pooled drift (P) |  36 |        0.81 |       0.84 |              1    | -                        | -                              | -           |
