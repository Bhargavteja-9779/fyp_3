# Rubric scoring notes

Full text source: PMC JATS XML (Europe PMC REST fullTextXML returned HTTP 500 for all PMCIDs; the identical PMC JATS was retrieved via NCBI efetch db=pmc). All 22 papers scored from full text (source=fulltext). Counts: figures/tables from body fig/table-wrap elements, references from back-matter ref-list, words from body text. n_settings_countries blank where not stated numerically. n_baselines = comparator models/groups visible; n_seeds_or_bootstrap = resampling repeats (repeated CV / k folds), no paper reports seeds or bootstrap.

## REF01 (PMID 41211403, PMC12588909) total 22
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 2, 2, 1, 1, 2, 2, 2, 2, 3, 3]
Secondary GBD 2021 data only (Methods); Joinpoint AAPC with UIs; no validation, sensitivity or comparators; Data availability: GBD + supplement; 3 figs/1 table, 49 refs.
Justification: Routine GBD 2021 descriptive burden/Joinpoint analysis of K. pneumoniae LRTI; no comparators or sensitivity work.

## REF02 (PMID 40206160, PMC11979147) total 23
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 2, 2, 1, 2, 2, 2, 2, 2, 3, 3]
Methods: EAPC from ln(ASIR) regression, auto.arima (0,2,0); Fig 6 "Sensitivity analysis results of ARIMA model" (restricting to post-2008 definition); no tables; R packages named, no code link.
Justification: GBD EAPC + auto.arima forecast of DR-TB; one ARIMA sensitivity figure (Fig 6) but no held-out validation.

## REF03 (PMID 41048305, PMC12491277) total 23
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 2, 2, 2, 1, 2, 2, 2, 2, 3, 3]
Methods: EAPC, UI-overlap used as significance test (weak); ARIMA and ES both run, no accuracy comparison reported; 8 figs, 2 tables; no code.
Justification: GBD smoking-attributable MDR-TB burden with ARIMA vs ES forecasts to 2050; no validation of forecasts.

## REF04 (PMID 40994747, PMC12454390) total 33
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 4, 1, 4, 4, 3, 3, 2, 3, 3]
Methods: multi-source data (GHDx, World Bank, VIIRS, NASA NDVI, OWID, UN/WHO/NCEI); VIF check; "three sensitivity analyses" (lower/upper UI, UHC replaced by SDI); RR with 95% CI; no code.
Justification: Builds composite satellite+socioeconomic urbanization index and uses two-way fixed-effects models with three sensitivity analyses across 178 countries.

## REF05 (PMID 41098749, PMC12518272) total 28
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 2, 1, 2, 3, 3, 3, 2, 3, 3]
Methods: Joinpoint inflection points, Moran I (queen contiguity), Getis-Ord with Bonferroni z>2.58, BAPC with MCMC Gelman-Rubin; sex/age subgroup analyses; no external validation; 7 figs, 61 refs.
Justification: Combines Joinpoint, Moran/Getis-Ord with Bonferroni-corrected hotspots and BAPC projection; still descriptive GBD secondary analysis.

## REF06 (PMID 40071114, PMC11893982) total 26
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 2, 2, 1, 3, 2, 2, 2, 3, 3]
Methodology: prospective cohort Nov 2022-Jun 2023, 80 cases/117 controls (87 non-infected, 30 susceptible); Section "Inferential statistics" mean-difference tests; non-probability sampling; 5 tables, 21 refs; no data sharing.
Justification: Prospective two-hospital cohort costing AMR with case vs susceptible vs non-infected controls; small n=193-197, few adjustments.

## REF07 (PMID 42935590, PMC13696391) total 23
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 3, 2, 1, 1, 2, 2, 2, 2, 3, 3]
Methods: LIMS data Apr 2022-Jul 2023, WHONET/SPSS, first isolate per patient, resistance n/N with 95% CI; Discussion/limitations single site; 5 tables.
Justification: Single-hospital retrospective blood-culture AMR descriptive study in PNG; useful LMIC gap but routine analysis.

## REF08 (PMID 43021967, PMC13755271) total 30
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 3, 1, 1, 2, 2, 4, 4, 4, 3]
Methods: two-phase design, Illumina WGS, cgMLST/SeqSphere, ResFinder; 86 hospitals, 12 regions; Data availability ENA PRJEB123727; descriptive, no statistical tests; 4 figs.
Justification: National network WGS response to VRE rise (1,958 cases, 317 genomes, cgMLST) with public ENA deposit; descriptive.

## REF09 (PMID 42368942, PMC13294266) total 22
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 2, 2, 1, 1, 3, 2, 2, 2, 2, 3]
Methods 2.x: duplicate removal (14-day rule), Kruskal-Wallis + Dunn with Bonferroni; limitations single-centre; 5 figs, 3 tables; data on request.
Justification: Large single-hospital departmental resistance trends with Kruskal-Wallis/Dunn-Bonferroni; routine surveillance.

## REF10 (PMID 41694533, PMC12894405) total 27
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 2, 3, 2, 3, 2, 2, 2, 2, 3]
Methods 2.2: four models, ADF tests, AIC, Ljung-Box residual checks; metrics RMSE/MAE/MAPE/sMAPE/MASE; one univariate series 2014-2023, 2024 forecast; 7 figs, only 21 refs; no code.
Justification: Head-to-head of SARIMA, ETS, Prophet, NNETAR on one hospital monthly series with holdout and 5 error metrics; single series, no CV.

## REF11 (PMID 42221622, PMC13219042) total 29
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 3, 2, 1, 3, 3, 3, 2, 3, 3]
Methods 2.1: GLASS dashboard 2022, EFSA/ECDC, VigiBase, EudraVigilance Vet; correlation/regression-type comparisons; Data availability: VigiBase restricted; 51 refs, 3 figs.
Justification: Cross-compares pharmacovigilance reports with GLASS and EFSA/ECDC resistance data across human/animal domains; novel but correlational.

## REF12 (PMID 42293611, PMC13253955) total 26
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 3, 1, 1, 2, 2, 3, 2, 3, 3]
Methods 2.1: VigiBase + EudraVigilance Vet, MedDRA/VeDDRA PTs, ATC J01/QJ01 filter; 4 tables, 36 refs; VigiBase data restricted.
Justification: Descriptive One Health pharmacovigilance search (VigiBase, EV Vet) for potential resistance reports; novel angle, descriptive only.

## REF13 (PMID 41810308, PMC12968256) total 23
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 2, 2, 1, 1, 3, 2, 2, 2, 3, 3]
Methods: hospital information system 2014-2023, DST solid media, ORs with 95% CI, multivariable logistic; only 2,734 words, 34 refs; raw data on request; hospital-based not population.
Justification: Single-centre 10-year DR-TB epidemiology (6,597 cases) with logistic risk factors and spatial mapping; routine and short.

## REF14 (PMID 39737463, PMC11683071) total 20
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 3, 1, 1, 1, 1, 1, 3, 1, 3, 3]
No Methods/Results section (sections: Objectives of surveillance, changing epidemiology, ...); 58 refs, 1 table; assessed against surveillance prioritisation criteria; no empirical data.
Justification: Position/review argument for automated mandatory bacteraemia surveillance; no data, analysis or comparators.

## REF15 (PMID 42100514, PMC13143881) total 32
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 2, 4, 2, 3, 2, 4, 2, 3, 4]
Methods 2.1 TRIPOD; 281/120 random split; seven algorithms tuned by 5-fold CV repeated 3x; AUC + Brier + calibration; SHAP; RF imputation; "available on reasonable request"; 7 figs, 7 tables.
Justification: Interpretable LASSO+XGBoost CRKP risk model vs six other tuned learners with SHAP and nomogram; single centre, n=401, split-sample, no external validation.

## REF16 (PMID 42517130, PMC13403328) total 27
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 3, 3, 1, 2, 2, 2, 2, 3, 3]
Methods 2.5: ten models, 80/20 train-test, accuracy/F1/ROC-AUC, masked missing labels; Table 1 model comparison (boosting best); no CIs or repeated resampling; no external site.
Justification: Ten ML models for AST prediction in 2,646 Klebsiella isolates from three hospitals, simple 80/20 split, no uncertainty; AMR trends descriptive.

## REF17 (PMID 40636857, PMC12238009) total 24
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 2, 2, 3, 1, 2, 2, 3, 2, 2, 3]
Methods 2.x: 750 patients Tiantan Hospital 2020-2023; 6 ensemble + 3 single algorithms; 10-fold CV; SHAP Fig 3; Discussion: hyperparameter tuning and imbalance handling deferred; 23 refs.
Justification: Nine classifiers with 10-fold CV and SHAP on 750 single-centre patients; no external validation or tuning (stated as future work).

## REF18 (PMID 40145005, PMC11937033) total 29
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 3, 1, 1, 4, 3, 3, 2, 3, 3]
Methods: national IPD surveillance, EU case definition, univariable then multivariable logistic with AIC; Table 3 ORs with CIs (e.g. 19F OR 16.67); limitations noted (PCR, logistics); 34 refs.
Justification: National IPD surveillance 2012-2022 with multivariable logistic modelling of resistance by serotype; population-based but single country, descriptive framing.

## REF19 (PMID 43031611, PMC13759483) total 20
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [1, 2, 1, 1, 1, 3, 2, 2, 2, 2, 3]
Methods 2.1: NHSN definitions applied retrospectively; exact 95% CIs on rates per 1,000 device-days; weight-stratified analysis (3.2); 0 figs, 4 tables, 14 refs, ~2,200 words.
Justification: Short single-NICU descriptive DA-HAI surveillance with exact CIs; no figures, 14 references.

## REF20 (PMID 42818750, PMC13623892) total 29
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 3, 1, 1, 2, 2, 4, 4, 3, 3]
Methods 2.1-2.4: two NELs covering all regions, short-read WGS, AMRFinderPlus, MOB-suite plasmid clustering vs NCBI references; Data: ENA PRJEB115612; 44 refs, 4 figs.
Justification: First national WGS snapshot of CP-E. coli in Slovenia with plasmid analysis and ENA deposit; descriptive.

## REF21 (PMID 41179770, PMC12571798) total 30
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [3, 3, 2, 3, 1, 4, 3, 3, 2, 3, 3]
Methods 2.x: retrospective 2015-2021, standard Cox plus three extended models for dependent events; HRs with CI; exclusions (4 deaths, 11 lost) stated; data restricted; 2 figs, 2 tables.
Justification: Recurrent-event Cox extensions (AG, PWP-TT, etc.) vs standard Cox for MDR-TB readmission in a single city; appropriate method choice, small cohort.

## REF22 (PMID 42110296, PMC13149477) total 22
Scores nov/gap/data/base/sens/stat/rob/ins/repro/sig/clar = [2, 2, 2, 1, 1, 2, 2, 2, 2, 3, 3]
Methods: complete enumeration of culture-positive specimens 2020-2024, 8 departments, duplicates removed; 5 figs, 5 tables, 29 refs; ethical approval; data on request.
Justification: Single teaching-hospital five-year ESKAPE resistance descriptive study in Rwanda; routine.

## Per-item median and 75th percentile (n=22, computed from rubric_scores.csv, linear interpolation)

| item | median | p75 |
|---|---|---|
| novelty | 3.00 | 3.00 |
| gap | 3.00 | 3.00 |
| data | 2.00 | 3.00 |
| baselines | 1.00 | 2.00 |
| sensitivity | 1.00 | 1.00 |
| statistics | 2.50 | 3.00 |
| robustness | 2.00 | 2.00 |
| insight | 2.50 | 3.00 |
| reproducibility | 2.00 | 2.00 |
| significance | 3.00 | 3.00 |
| clarity | 3.00 | 3.00 |
| total | 26.00 | 29.00 |
