# Supplementary Material 2. Forecasting models as implemented

## Model P (component-wise damped local trend with heuristic shrinkage of drift)
For each country c and each component j of the estimand (a pathogen-drug resistance proportion on the logit scale, or a pathogen share as log-ratio to E. coli), with observations y_t up to the origin T (from 2005, or 2012 for Acinetobacter):
1. Own drift b_c: ordinary least-squares slope over the last W years; v_c its estimated variance.
2. Pooled drift across internal countries (years <= T): mu = mean(b), tau^2 = max(var(b) - mean(v), 1e-6), sigma = median innovation standard deviation (first differences minus drift) across countries.
3. Weight on own drift lambda = tau^2 / (tau^2 + v_c), then modified by the shrinkage multiplier kappa: lambda' = 1 - min(1, (1 - lambda) kappa).
4. Drift d = lambda' b_c + (1 - lambda') mu, with variance lambda'^2 v_c + (1 - lambda')^2 tau^2 / 4 (the factor 1/4 is a heuristic, not derived).
5. Forecast draws: y_{T+h} = y_T* + d* (phi + phi^2 + ... + phi^h) + e, with d* ~ N(d, var(d)), e ~ N(0, sigma^2 h), and y_T* drawn from the Jeffreys beta posterior at T (measurement-error layer). The pooled sigma replaces the country's own innovation sd.
6. Draws of all components are recombined into the coverage lower bound through the estimand code.
Because sampling noise enters both through y_T* and through sigma (which is estimated from observed series that already contain sampling noise), predictive intervals are wider than nominal; this is consistent with the observed 95% interval coverage above 0.9.
This is a heuristic shrinkage scheme, not a formal empirical-Bayes model.

Tuning grid (development data only): W in {4, 6, 8}; phi in {0.5, 0.7, 0.85, 1.0}; kappa in {0, 0.5, 1, 2, 4}; 30 of the 60 combinations sampled without replacement (seed 20261201). Selected: W = 8, phi = 0.5, kappa = 4. With kappa = 4, lambda' = 0 whenever lambda <= 0.75, i.e. the selected configuration is in practice full pooling of drift (development CRPS 2.063 versus 2.064 for the explicit full-pooling ablation); the selected values lie at the edge of the grid in all three dimensions.

## Baselines
B1 persistence; B2 mean of last three years; B3 local linear trend (window 4-6, selected 6); predictive distributions Gaussian on the logit scale with sd estimated from pooled h-step errors of the same method at earlier origins (corrected per deviation D8). B4 damped-trend exponential smoothing and B5 ARIMA (orders p, q in {0,1}, d in {0,1}, AICc) use their own predictive variances. B6 LightGBM quantile regression (5%, 50%, 95%), averaged over 10 seeds; features: last three values and slope of the coverage series, horizon, origin year, and the origin-year values of every resistance component and pathogen share. Deviation from the pre-registration: the pre-registered "last 3 values of each component" were implemented as origin-year values only; 30 configurations were drawn with replacement (28 unique).

## Development results (internal countries, origins 2016-2019, targets <= 2022, R1)
See results/dev_summary.csv and, for B1-B3 after the D8 correction, results/dev_fix_summary.csv.
