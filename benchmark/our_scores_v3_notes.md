# OURS_v3 scores (total 40/55)
1 novelty 3: partial identification (Frechet + 3-way indicator) for coverage is a neat, new-to-this-field idea, but it is a modest technical step; rest (Kitagawa, persistence forecasts) is routine.
2 gap 4: clearly argued (unobserved joint resistance, mix vs resistance); but forecasting/rule-agreement gaps are weakly motivated and later proved moot.
3 data 3: one surveillance source (EARS-Net, 31 countries, 14 y, 4.6M isolates) plus World Bank; only validation of the bounds is one Swiss hospital, one year, 2 species (DRIAMS-B, pseudo-units). Temporal lock + 6 held-out countries for forecasting only.
4 baselines 4: independence reference, 6 forecasting baselines with tuned B6/P, probabilistic persistence, 6 ablations; but only one forecasting target and no WISCA/other coverage-index comparator.
5 sensitivity 4: S1-S11 on I handling, spectrum, weights, exclusions, aminoglycoside rules, 6 ablations; S9-S11 added post hoc.
6 statistics 4: MC propagation (4000), cluster bootstrap (2000), Holm, overdispersion inflation, CIs on kappa; no multiplicity control for exploratory items, intervals ignore lab clustering, external n=6.
7 robustness 3: region/size tertile and per-country breakdowns, conservative-denominator check, subgroup of changed-status cases; limited error analysis of the bounds and no independent external validation of the tightening assumption.
8 insight 3: independence overstates coverage (m/ab ~3-4), mix > resistance in 19/28 countries; accounting-only, drivers not separated; many findings are null/structural.
9 reproducibility 5: README, pinned dataset checksums, 18 passing tests, `run_all.py --mode quick` ran end to end, make_tables regenerated 545 numbers; test-access log, preregistration commit, configs.
10 significance 3: useful warning for syndromic-coverage tools, but in vitro, 8 pathogens, ~2-9 point effects, no clinical outcomes; stewardship message is limited.
11 clarity 4: well structured, honest about deviations, good figures (checked Fig4, Fig8); dense, long, six deviations and exploratory layers burden the reader; placeholders remain.

## Five weaknesses lowering scores most
1. Validation of the central method rests on one hospital, one year, two species with pseudo-surveillance sub-samples; no multi-country or independent combined-resistance check (data, robustness, significance).
2. Heavy reliance on post-hoc/exploratory material (D2-D6, S9-S11); the pre-registered rule comparison and early warning were degenerate and the locked test was seen 3 times (statistics, clarity).
3. Forecasting arm is a null result (P does not beat persistence, success criterion failed) and the early-warning analysis is nearly uninformative (17 status changes), diluting the contribution (novelty, significance).
4. Single data source with class-level labels only; eight pathogens, intrinsic-resistance structure, I handling and weights based on reported isolates make coverage an in vitro construct with no clinical or onset-setting link (data, significance).
5. Insight is largely accounting (Kitagawa) and descriptive; mix-vs-resistance not tied to drivers, and uncertainty ignores lab clustering/external n=6 (insight, statistics).
