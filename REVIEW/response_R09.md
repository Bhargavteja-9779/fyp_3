# Response to R09 (writing and presentation) and round-3 responses to open verifier items

Author responses; closure by an independent verifier only.

## R09
| id | change | where |
|---|---|---|
| R09-1 | Author-only. Names, affiliations, CRediT, funding, COI, related manuscripts, repository DOI, ethics waiver and the human-verification text can only be supplied by the authors. All are listed in AUTHOR_VERIFICATION_CHECKLIST.md. | manuscript declarations |
| R09-2 | 2.2 now names the estimands: all-pathogen coverage (primary, the default meaning of "coverage"), spectrum coverage and common-base coverage. It also defines L/U, UI and CI. The abstract and the Figure 2 caption state the base of the 2.0 percentage-point excess (all eight pathogens). The Table 5 caption names its base. | 2.2; Abstract; Figure 2 legend; Table 5 |
| R09-3 | Title now states the finding. Results reordered: 3.1 is informativeness and the independence error, and the old Figure 8 is now Figure 2. Secondary sections kept short; the rule-comparison paragraph was split and shortened. Moving secondary analyses wholly to the Supplement was not done: they were pre-registered aims and reporting them in the main text avoids selective reporting. | title; 3.1-3.2; figures renumbered |
| R09-4 | Citations corrected: seymour2017, ortegahuedo2020, wong2016, williams2024 and vihta2024 reworded or moved; pezzani2021 removed; leung2025 moved to the practice paragraph. All 77 citation occurrences were audited against abstracts (REVIEW/citation_audit.csv), and the 6 PARTIAL items were fixed (tandogdu2019, waterlow2024, auzin2022, bracher2021, leclerc2020, vihta2024). 2.9 and the AI statement now distinguish existence checks from claim checks. | Introduction, 2.2, 2.6, 2.7, Discussion; REVIEW/citation_audit.csv |
| R09-5 | One Okabe-Ito colour per model across Figures 7 and 8; labels identical to Table 4; no duplicate greens. | scripts/make_figures.py; figures |
| R09-6 | P is renamed everywhere to "component damped-trend model, pooled drift (P)". The Table 4 caption gives the selected settings and states that they amount to full pooling. | 2.7; Table 4 |
| R09-7 | Figure 2 redrawn: (a) one [L, U] interval per country-year, with the independence value as a point and no area fill; (b) a histogram of independence minus U with the median. Independence never falls below L (0 of 416); the earlier apparent cases were an artefact of interpolation in the area fill. | Figure 2; legend |
| R09-8 | Figure 1 uses section names instead of A-codes, lists both exclusions with reasons, names the external countries, and gives test-case counts and a DRIAMS side box. | Figure 1; legend |
| R09-9 | 2.1 names both exclusions (FR 2023; LI 2022, 3 of 8 pathogens, 21 isolates). The Figure 4 legend now says "Liechtenstein from 2023". | 2.1; Figure 4 legend |
| R09-10 | 2.8 describes DRIAMS-C (second Swiss hospital laboratory, 2018, same source and licence, cited). Data availability lists DRIAMS-B and -C. "Hospital laboratory" is used throughout. Deviations run D1-D9 in order, and D2-D9 are marked exploratory. | 2.1, 2.8, 3.1, Data availability, data/DATASETS.md |
| R09-11 | Abstract restructured as Background/Methods/Results/Conclusions (273 words). It names the design, uses plain wording for partial identification, and keeps fewer numbers. | Abstract |
| R09-12 | The longest sentences were split (no main-text sentence now exceeds 60 words except lists of citations). "Lowered by -0.7" was replaced by absolute values. The S1-S13 list was shortened by referring to Table 5. | throughout |
| R09-13 | Table 5 headers now use regimen names instead of R-codes. "-0.0" is printed as 0.0. "Aminopenicillin" is used consistently, and S3 is labelled in the text. | Table 5; 3.6 |
| R09-14 | "Independent reviewers" removed. The leave-one-country-out and size-restricted analyses are described in 2.9 as post hoc robustness analyses. | 2.9; 3.1; Discussion |
| R09-15 | Figure 6 (rule agreement) uses colour-blind-safe contrasting hues and alpha, with n per group in the legend. The legend gives the rule definitions and base. | Figure 6 |
| R09-16 | All legends rewritten: base, n, period, interval type. Heatmap: dark text and a colour-bar title, and the legend explains why no cell reaches 90%. The dashed line is in the Figure 4 legend. Missing decomposition bars (Greece; Norway's invisible mix component) are noted. | figure legends; figures |
| R09-17 | STROBE/RECORD checklist expanded: 12a-e, 13b, 14b and 16a-c are separate items, as are RECORD 1.1-1.3, 6.1-6.3 and 12.1-12.3. Repository pointers were replaced by manuscript sections, and line numbers are inserted in the supplement build. Item 6 is aligned with Methods. The note explains why TRIPOD does not apply. | supplementary/S1_STROBE_RECORD_checklist.md |
| R09-18 | Reference formatter: e-locators (article numbers) added where Crossref has them, ISO/NLM abbreviations for JASA, J Econom and Euro Surveill, and the publisher city for Manski 2003. DOIs are case-insensitive and printed as registered by Crossref. Ref Sergounioti 2026 has no volume in Crossref (in press). | scripts/verify_refs.py; references |
| R09-19 | Running title: "Bounding combination antibiotic coverage" (4 words). | title page |
| R09-20 | "Fréchet" spelling; L/U, UI and CI defined in 2.2; "percentage points" used in the text. | 2.2; throughout |
| R09-21 | Measured runtime reported: 4 seconds for 416 country-years and five regimens on one core (results/revision10/runtime.json). | Discussion; scripts/time_bounds.py |
| R09-22 | Acknowledgements now include a sentence on AI use. | Acknowledgements |

## Round 3 on items left open by verification2_R04-R07.md
| id | change | where |
|---|---|---|
| R04-16 | The source-mode check guarantees that every number in manuscript.md comes from a named placeholder or the provenance-annotated allowlist. The rendered value check is therefore secondary. Small integers in the allowlist are design constants (horizons, number of pathogens, thresholds), each with a provenance comment. Tables and supplementary tables are generated by scripts from results files. SM1 is the verbatim protocol record, and its numbers are protocol specifications, not results. We ask that the remaining part be accepted as a limitation. | scripts/check_numbers.py; manuscript/number_allowlist.txt |
| R04-18 | 2.7 now defines the p-value as a two-sided percentile-bootstrap p. | 2.7 |
| R05-4 | Table 4 adds the mean 95% PI width. The false sentence (V2-1) was replaced by the actual external coverage range (97-100%) and widths (6-15 percentage points). | 3.5; Table 4 |
| R05-6 | revision10.py repeats S8 with aminoglycoside I counted as resistant (median excess 1.9 vs 2.0) and R2 with the same change (median L 77.6 vs 77.6). Supplementary Table S13 gives the annual S8 excess and dependence ratio with 2019-2021 marked. 2.2 explains why R was used for S. pneumoniae (S11/S12 use 1-(R+I) and non-wild-type). The limitations now state that interpretive standards per country-year are unavailable and that the post-2021 decline in the dependence ratio may partly reflect breakpoint changes. | 2.2, 3.6, Limitations; results/revision10; Table S13 |
| R05-8 | Table 5 has a row for weights from the smallest tested count, computed with the release procedure (same seeds and draws). The decomposition result (18 of 28) is now archived in results/review_controls/r05_decomposition_controls.json and enters via numbers.json. | Table 5; 3.2; results/revision10, results/review_controls |
| R07-5 | get_data.py --driams verifies the DRIAMS archives against the MD5 checksums published by Zenodo; these are documented in data/DATASETS.md. | scripts/get_data.py; data/DATASETS.md |
| V2-1 | Fixed (see R05-4). | 3.5 |
| V2-2 | 3.4 separates the Table 3 values from the S12 grid and states that they differ by Monte Carlo error. | 3.4 |
| V2-3 | 3.2 gives both the point-estimate counts (1/15/20/24) and the UI-based counts (1/13/19/23). | 3.2 |
| V2-4 | 2.3 now refers to Supplementary Material 3. | 2.3 |
| V2-5 | The weight variant was recomputed with the release procedure, so the comparison is against the published 67.2% (70.1% with smallest-count weights). | 3.2; revision10.py |
| V2-6 | 2.9 states that the S1-S13 labels are distinct from supplementary table numbers. Supplementary tables are always written with the "Supplementary Table" prefix. | 2.9 |
