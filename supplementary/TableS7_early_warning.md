Supplementary Table S7. Early-warning metrics (exploratory D2/D4) for spectrum-restricted coverage below 90%; P versus probabilistic persistence; probabilities smoothed (k+0.5)/(n+1); CIs by country-cluster bootstrap. All-pathogen targets: not estimable (all test cases below 90%). Calibration slopes far from 1 for R2 reflect near-perfect separation.

| Target      | Set      |   n |   events |   Brier P |   Brier persistence | Brier diff 95% CI   |   AUROC P |   AUROC persistence |   Calibration-in-the-large P |   Calibration slope P |
|:------------|:---------|----:|---------:|----------:|--------------------:|:--------------------|----------:|--------------------:|-----------------------------:|----------------------:|
| spectrum_R1 | internal | 135 |       97 |     0.035 |               0.034 | -0.006 to 0.010     |     0.997 |               0.995 |                         0.38 |                  5.52 |
| spectrum_R1 | external |  36 |       19 |     0.107 |               0.141 | -0.093 to 0.009     |     0.946 |               0.929 |                         0.63 |                  1.35 |
| spectrum_R2 | internal | 135 |       78 |     0.012 |               0.01  | -0.002 to 0.008     |     1     |               1     |                         0.1  |                205.98 |
| spectrum_R2 | external |  36 |       12 |     0     |               0     | -0.000 to 0.001     |     1     |               1     |                        -1.1  |                  6.52 |
