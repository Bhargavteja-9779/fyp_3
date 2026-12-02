# OURS_v5 assessment (strict, Frontiers in Public Health standard)
Reproducibility check: `pytest -q tests` 18 passed; `scripts/make_tables.py` ran ("662 numbers; tables written"). Figures 1-8 viewed; Table S3 read.

Scores: novelty 3, gap 3, data 3, baselines 3, sensitivity 4, statistics 4, robustness 4, insight 3, reproducibility 4, significance 3, clarity 4; total 38 (v4: 37; only significance moved 2 -> 3).

1 Novelty 3: Frechet/partial-identification bounds plus the EARS-Net triple-resistance indicator is a neat but simple, application-level idea; not a new method or benchmark. Forecasting and decomposition parts are routine.
2 Gap 3: Clear argument (aggregates give no joint resistance; independence assumed in coverage indices), but prior-work claim rests on abstracts and co-resistance clustering is already well known.
3 Data 3: One surveillance source (EARS-Net, 31 countries, 14 years, 4.57M isolates) plus isolate-level check on two Swiss hospitals (DRIAMS-B, C, 2018). No non-European or independent multi-country isolate data; the validation sites are small (21 E. coli lacking cipro in C).
4 Baselines 3: Main comparator is the independence reference (and untightened Frechet bounds); forecasting has 6 baselines + probabilistic persistence, tuned on development data. Existing coverage indices are not compared on the same task.
5 Sensitivity 4: 13 labelled sensitivity analyses (S1-S13), alternative windows, thresholds, common pathogen base, leave-one-country-out, large-count restriction, conservative denominator variant. Table 5 in main text shows only 6; others in supplement.
6 Statistics 4: Jeffreys/Dirichlet Monte Carlo (4,000 draws), overdispersion widening, country-cluster bootstrap, Holm, sign-flip, kappa CIs, locked test log. Weaknesses: no clustering by laboratory, exploratory results uncorrected, 3 accesses of locked test data, ambiguous 'at least 3.8' phrasing.
7 Robustness 4: Subgroup by region, country-year, window, spectrum, DRIAMS error analysis honestly showing the tightening can fail (15.6% of DRIAMS-C E. coli subsamples).
8 Insight 3: Dependence ratio (3.8x in E. coli) and the mix-vs-resistance accounting give epidemiological insight, but decomposition is unstable and non-causal; no mechanistic or genomic interpretation.
9 Reproducibility 4: Tests pass, tables regenerate from archived results, pinned dataset identifier with checksum, scripts generate every number; deducted because repository/DOI URL is still a placeholder and AI-driven provenance needs human verification.
10 Significance 3: Quantifies decision consequences (34/246 country-years where independence said >=90% but upper bound <90%; 118/416 carbapenem-ranking reversals; 1 of 30 countries with 3GC >=90% on common base). Raises from 2 to 3. Still modest: 2 pp typical error, in vitro coverage of surveillance pathogens only, no clinical outcome or guideline link, and thresholds are conventions.
11 Clarity 4: Well structured, candid on limitations; figures legible and consistent (Fig 8 strong). Minor: Fig 1 refers to 'section 2.2' for inclusion rule (it is 2.1) and 'Atlas dataset 2080' differs from text identifier; Fig 3 x-axis extends to 2028 with empty space; Fig 2 colour cell labels low contrast; paper is long with many secondary null analyses that dilute the message.

Counts: datasets 3 (EARS-Net, DRIAMS-B, DRIAMS-C); countries 31; baselines 7 (6 forecasters + prob. persistence; independence reference also); sensitivity analyses 13; MC draws 4000 (bootstrap 2000); figures 8; tables 5; references 59; main text ~7,500 words.

## Five weaknesses
1. Effect size is small (median 2.0 pp, max 8.2) and confined to one combination (3GC + aminoglycoside) because only that triple indicator exists; generality of the remedy is asserted, not shown.
2. Validation is thin: two Swiss labs, one year, overlapping subsamples; DRIAMS-C shows the tightening assumption can fail; no comparison with existing coverage indices or WISCA on isolate data.
3. Coverage estimand is in vitro, over eight surveillance pathogens, with pathogen shares not syndrome incidence and assumption-laden S. aureus/pneumococcus rules; levels swing (e.g. 67% to 51%), no clinical or guideline anchoring, 90% threshold conventional.
4. Secondary aims (change decomposition, rule agreement, forecasting) are null, degenerate or fragile, spectrum-restricted coverage was defined post hoc after seeing test data (D2), and multiple deviations (D1-D9) plus 3 locked-test accesses weaken the pre-registration claim; they dilute the paper.
5. Reproducibility and provenance gaps: repository/DOI placeholder, AI-generated analysis with human verification statement unwritten, no laboratory-level clustering in intervals, and several decision-consequence analyses (D9) were exploratory without multiplicity control.
