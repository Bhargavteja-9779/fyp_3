# Verification of R00-8 and R04-R07 (open rows), against files as of commit fba03d4 (D9a/D9b included)

| ID | Status | Justification |
|---|---|---|
| R00-8 | closed | manuscript_rendered.md and Final_Manuscript.docx References 1-59 (NLM abbreviations, no "et al..", no "Group*", DOIs); residual: refs 32,47,48,52 full titles, ref 36 "Eurosurveillance" vs "Euro Surveill" |
| R04-1 | closed | src/amrproj/forecast.py _pooled_error_sd; dev_fix.py; results/dev_fix_summary.csv; results/dev_fix_best.json (best dev baseline B2); manuscript 2.8 D8, 3.5; SM2 |
| R04-2 | closed | supplementary/SM2_forecasting_models.md (equations, grid, selected config, 1/4 heuristic, double noise, full pooling); manuscript 2.7 |
| R04-3 | closed | manuscript 3.5 and tables/Table4_forecasting.md (persistence nominally more accurate; 0.15, 0.02-0.28, Holm 0.069) |
| R04-4 | closed | results/revision6/common_base_2025.csv; manuscript 3.1 (common six-pathogen base; no regimen reached 90% in 6 countries); Discussion |
| R04-5 | closed | results/release3/rescore.json lead_new_crossings; scripts/rescore_ew.py; manuscript 3.5 (alert preceded the fall in 2 of 5) |
| R04-6 | closed | results/revision5/statistics.json incomplete_mix (median 0.67, max 13.0); supplementary/TableS10_S6_S7_incomplete_mix.md; manuscript 3.6 |
| R04-7 | closed | manuscript 3.1 (per-100,000 figure removed; no 11.1/27.3 anywhere in manuscript or Tables); caveat absent from SM1 D6 text (minor) |
| R04-8 | closed | scripts/make_figures.py fig_decision (reads results/release3/rescore.json); figures/Fig7_decision_curve.png; manuscript 3.5 numbers match rescore.json |
| R04-9 | closed | supplementary/SM2_forecasting_models.md Baselines (origin-year component features; 30 draws with replacement, 28 unique) |
| R04-10 | closed | results/revision1/statistics.json A2_overdispersion (phi 2.40, multiplier 1.55, 13/7); revision1.py; manuscript 2.4, 3.3 |
| R04-11 | open | manuscript 3.2, supplementary/TableS3_driams_check.md: 500 per species fixed and whole-sample ratios given, but tested fraction (213 of 838 E. coli, 152 of 189 K. pneumoniae; results/revision2/U1_driams.json n_species) is not disclosed |
| R04-12 | closed | revision1.py (L-interval straddle, 18/46) and revision4.py ecoli-side straddle; manuscript 3.4 now reports E. coli-side count (31) instead of the coverage-UI claim |
| R04-13 | closed | manuscript Abstract/3.2 ("median of at least 3.8"; pp excess with Monte Carlo limit; isolate count removed) |
| R04-14 | closed | results/numbers.json region.CY/region.Western fixed; manuscript 3.1 (Cyprus 38.2%); residual: region medians are across country-years (differences <=0.5 pp vs country medians) |
| R04-15 | closed | results/revision6/clamp.json (median 0.15%, 29.0% of cells >5%); manuscript 2.3, 3.2 |
| R04-16 | open | scripts/check_numbers.py unchanged (any-value match, tables/supplement excluded); scripts/make_tables.py captions still hard-code "6/2,000", "30 incomplete-mix" |
| R04-17 | closed | revision1.py qw_draws (4,000 draws, per-country-year seed); manuscript 2.4 |
| R04-18 | open | manuscript 3.5 and Table 4 footnote do not label sign-flip, per-country and transition analyses as post hoc/added during review (2.8 only states this generically); percentile-bootstrap p not described; data/LEAKAGE_AUDIT.md row added |
| R04-19 | closed | results/release3/rescore.json cal_slope_ci (2.0-261); manuscript 3.5 no longer reports slope; Table S7 caption |
| R05-1 | closed | results/revision6/statistics.json decomposition_variants (spectrum 4/28); manuscript Abstract, 3.3, Discussion, Conclusions |
| R05-2 | closed | results/revision6/statistics.json (windows, pre-COVID); manuscript 3.3, 2.1, Discussion; residual: step-change exclusion, population coverage and overdispersion UI for decomposition not done, claims qualified instead |
| R05-3 | closed | manuscript Abstract (midpoint claim removed), 3.2, Table S3 per species and per site; residual: specimen types/deduplication of DRIAMS and CIs of whole-sample ratios not stated |
| R05-4 | open | manuscript 3.5 wording fixed, but leave-one-country-out range, per-horizon differences in Table S9 and note on over-wide external PIs (coverage 1.00) not added |
| R05-5 | closed | manuscript Abstract/3.2 (isolate counts removed; pp excess only) |
| R05-6 | open | S12 done (results/revision6 S12; manuscript 3.6, -0.2 pp) but no repeat of S8/R2/dependence ratio with aminoglycoside I as R or annual S8 with 2019-2021 marked; reason for R vs non-wild-type not stated |
| R05-7 | closed | results/revision6/statistics.json trend_constant_countries (28 countries 69.7 to 67.1); manuscript 3.3, Figure 3 caption |
| R05-8 | open | manuscript 3.1 says smallest-count weights "changed results little (archived review controls)" with no numbers; scripts/r05_controls.py only prints, no results archived in results/review_controls; variants not in Table 5/S5 |
| R05-9 | closed | manuscript 3.1 ("gradient by country size partly reflects region"); no stored region-adjusted analysis (reviewer OLS only) |
| R05-10 | open | data/LEAKAGE_AUDIT.md design-after-access row added, but FR 2023 exclusion (1 pathogen, 1,181 isolates; results/release/inclusion.csv) is not named or explained in manuscript 2.1 or data docs |
| R05-11 | closed | manuscript 2.7 (external validation within EARS-Net, descriptive); Table S9(b) per-country differences |
| R06-1 | closed | manuscript Abstract/3.2 (isolate-count translation removed) |
| R06-2 | closed | manuscript 3.1 (per-100,000 figure removed) |
| R06-3 | closed | manuscript Discussion (margin analysis and stewardship sentence removed; common-base in vitro comparison); new D9a ranking statement is bound-based (results/revision7/statistics.json rank_flip 118) |
| R06-4 | open | supplementary/TableS2_decision_2025.md and Supplementary_Material.docx S2 still binary True/False on point medians, no UI, LI (21 isolates) not flagged, no "not recommendations" header, regimens on own spectra |
| R06-5 | closed | manuscript 3.5 (one paragraph), Discussion, Conclusions (persistence/latest value recommended); Figure 6 by horizon; Table 4 still pools horizons |
| R06-6 | open | no incremental-value analysis vs multi-threshold rule (E. coli OR K. pneumoniae OR MRSA) and no plain statement of what coverage rule adds; manuscript 3.4 and Table 3 only partly |
| R06-7 | open | manuscript 2.2-2.3 give formulas only; no worked numeric example for one country-year and no spreadsheet/CSV template |
| R06-8 | open | no plain-language reporting template or traffic-light figure; Table S2/Table 2 do not warn that regimen columns have different spectra (authors declined: "left to implementation") |
| R06-9 | closed | manuscript 2.2 (dose assumption for I), 3.6 (breakpoint-transition years), Table 5 S1 for all regimens; residual: 2019-2021 not flagged in Figure 3 |
| R06-10 | open | manuscript Abstract headline sentence (67.2%, 97.1%) lacks "in vitro"/"reported isolates of the eight pathogens" qualifier (trimmed abstract also dropped "in vitro"); omitted-pathogen bias direction not in Abstract |
| R06-11 | closed | README.md Reproduce section (--no-resume smoke run, cache note, results/release* archived) |
| R06-12 | closed | results/revision6/common_base_2025.csv (6 countries none reach 90%); manuscript 3.1 |
| R06-13 | closed | manuscript Discussion implementation paragraph (publish alongside indicators, minimum isolate counts, versioned rule tables, further combined indicators) |
| R07-1 | closed | results/revision6/statistics.json decomposition_variants; manuscript Abstract (mix claim removed), 3.3, Conclusions |
| R07-2 | closed | manuscript 3.3 (pre-2020 window: most change after 2019); results/revision6/statistics.json; residual: no country-level slopes before/after 2020 |
| R07-3 | open | manuscript 3.4 reports kappa 0.64/0.75/0.28 and E. coli dominance, but no threshold x spectra grid (4 spectra), E. coli weight share/correlation not stated, and dependence of D2 on MSSA-covered rule (100% below 90% otherwise) not stated |
| R07-4 | open | manuscript 3.1 uses common six-pathogen base at 90% only (results/revision6/common_base_2025.csv); 85/95% not given and Table S2 (own-spectrum columns, R2<R1 in EL) not rebuilt |
| R07-5 | open | Abstract claim removed and per-species/per-site Table S3, but error of L (the reported quantity) not given (3.2 reports midpoint only; earlier caveat that L alone was not better than independence for E. coli was dropped); DRIAMS-B/C download and checksum not in scripts/get_data.py |
| R07-6 | open | manuscript 3.5 keeps "worse in 5 of six" without the six-country-subset distribution (55% of draws) or leave-k-out context; persistence conclusion fine |
| R07-7 | closed | manuscript 3.5 ("lowest CRPS 2.06" claim removed), 2.7; SM2 (all three settings at grid edge, full pooling); results/dev_fix_best.json |
| R07-8 | closed | results/revision6/statistics.json S13_MSSA_not_3GC; manuscript 2.9, 3.1 (51.0%), Discussion; residual: effect on D2 not reported |
| R07-9 | closed | manuscript Abstract/3.2 (isolate count removed; pp excess with 97.5th-percentile share) |
| R07-10 | closed | manuscript 2.1 (pre-protocol feasibility check disclosed) |
| R07-11 | closed | manuscript Abstract/3.2/Discussion (independence result centred; leave-one-out and large-count checks stated qualitatively) |
