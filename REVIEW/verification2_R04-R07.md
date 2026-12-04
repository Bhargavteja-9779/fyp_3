# Verification round 2: issues R04-R07 left open after verification_R04-R07.md

Independent verifier. Scope: the 16 issues with status "open" in REVIEW/issues.csv, checked against
REVIEW/response_R04-R07_round2.md and the files on disk at HEAD 8c30345. The manuscript, tables, supplement and
results/revision8-9 are unchanged since ec050de, the commit with the responses. The R08 commit 8c30345 is out of scope.
Numbers were recomputed read-only from results/revision8/statistics.json, results/revision9/statistics.json,
results/revision9/rule_grid.csv, results/revision8/TableS2_common_base_2025.csv, supplementary/TableS6_coverage_country_year.csv
and tables/Table4_forecasting.md. `python scripts/check_numbers.py manuscript/manuscript_rendered.md` reports
"410 numbers, 0 untraced".

Every number quoted in the response matches the results files and manuscript_rendered.md:
- R04-11 fractions: 213/838, 152/189, 900/927 and 366/366.
- FR 2023: S. pneumoniae only, 1,181 isolates.
- R05-4: by horizon 0.07, 0.151 and 0.37; leave-one-country-out 0.116-0.173.
- R05-6: aminoglycoside I counted as R gives 3.54 and 2.57.
- R05-8: 70.05 vs 67.59, 83.50 vs 84.12, 1.55 and 1.34.
- R06-6: 0 coverage-only and 68 resistance-only flags.
- R07-3: 52.5%, rho -0.92, grid kappa 0.00-0.76.
- R07-4: point-L counts 1, 15, 20 and 24 of 30, 6 with none.
- R07-5: E. coli 4.82/5.36 vs 4.17/3.07.
- R07-6: C(29,6) = 475,020 subsets, 55.0% worse.

I checked the SM3 worked example (AT 2025) by hand. L = 0.8399 and U = 0.8601, consistent with S6, where AT 2025 R2 is 0.8395/0.8597.

| ID | Status | Justification with file and location |
|---|---|---|
| R04-11 | closed | manuscript_rendered.md 3.2 para 4 gives the tested fractions per site and species (213/838, 152/189, 900/927, 366/366) and "500 overlapping sub-samples of 100". This is consistent with 2.8 D5 and the Table S3 caption. Source: results/revision8/statistics.json `driams_tested_fraction`. |
| R04-16 | open | scripts/check_numbers.py adds a strict source scan, and the captions now render from N["CAP.holm_floor"] and N["A1.incomplete_n"] (make_tables.py:62,171,375). Two of the three requested fixes are still missing. (1) Each placeholder is still not checked against its own source key: the rendered check still accepts any value anywhere in numbers.json (`rendered` set, lines 22-30). (2) Tables and supplements are still excluded (`split("## Tables")`, line 25). manuscript/number_allowlist.txt also still contains the generic integers 0-6, 8, 14 and 30, which the reviewer named. So hand-typed counts such as "of six" pass, and so does prose with no digits. V2-1 is an example: "all models covered every external observation" is untraceable and wrong. |
| R04-18 | open | Post hoc labels are now present in 3.5 ("post hoc re-analysis of archived test predictions"), in 2.8 and in the Table 4 caption. The second part of the fix was not done. The p-value is not described as a percentile-bootstrap p: 2.7 says only "tested with a country-cluster bootstrap", SM1 line 122 says "p-values from the bootstrap", and no file uses "percentile". The response does not address this part. |
| R05-10 | closed | manuscript 2.1: "France 2023 was excluded because only S. pneumoniae was reported, 1,181 isolates". data/LEAKAGE_AUDIT.md line 19 has the design-after-access row. Minor remaining point: whether ECDC flags the gap is not stated. |
| R05-4 | open | 3.5 now adds the per-horizon differences (0.07, 0.15, 0.37) and the leave-one-country-out range (0.12 to 0.17), labelled post hoc, and Table 4 gives 95% PI coverage per model. However, the new sentence "95% prediction intervals of all models covered every external observation" is false: damped-trend ETS covered 0.97 (Table 4 external row; statistics.json `external_cov95.B4` = 0.97). PI widths for R1 are not reported either; S9 gives width95 only for R2 and R3. See V2-1. |
| R05-6 | open | Added: 3.2 gives the dependence ratio with aminoglycoside I counted as R (3.5, 2.6; revision8.py block 4). Not done: (a) the S8 independence excess and the R2 bounds with aminoglycoside I as R; (b) the annual S8 series with 2019-2021 marked; (c) the reason for choosing R rather than non-wild-type for S. pneumoniae; (d) a statement that the interpretive standard and version per country-year are unavailable. No file mentions "non-wild" except the S12 definition in 2.9. The authors' reason for declining (b), that the ratio "bounds the breakpoint effect", does not hold. The ratio is a different quantity from the coverage excess (2.0 pp) and the R2 bounds, which the issue concerns. The decline is not disclosed as a limitation; Limitations says only that "breakpoint changes ... affected the I category". |
| R05-8 | open | 3.1 now gives numbers for coverage under smallest-count weights (results/revision9/statistics.json `weights_min`). The requested fix was different: add the min-N and fixed-reference weight variants of the decomposition to Table 5 or S5. Neither table has them. The "18 of 28" is a hard-coded string in revision9.py (`weights_min_decomp_mixdom`) copied from printed control output, not a recomputed or archived result; scripts/controls.json has no min-N entry. The fixed-reference variant (19/28) is absent. Side note: the "same recomputation" gives 67.6% for R1 under largest-count weights against the published 67.2% (see V2-5). |
| R06-10 | closed | The Abstract headline now reads "in vitro coverage of the eight surveillance pathogens (reported invasive isolates; omitted species would shift it)", and the closing sentence restricts to surveillance pathogens. Table S11 shows that the direction depends on the regimen, so "would shift it" is accurate. Conclusions contain no headline numbers. |
| R06-4 | closed | supplementary/TableS2_decision_2025.md and Supplementary_Material.docx (contains "NOT A TREATMENT RECOMMENDATION") now use a common six-pathogen base and three UI-based states (2.5th percentile of L / 97.5th percentile of U). LI (21 isolates) is flagged, and the table gives 85/90/95% counts. The Discussion sentence now concerns monitoring, not regimen choice. Recommended but not required: add the reviewer's clause "onset setting, syndrome, severity and local data are not represented" to the S2 header. |
| R06-6 | closed | Section 3.4 reports the incremental-value comparison against a rule flagging E. coli or K. pneumoniae 3GC-R above 10% or MRSA above 10%: 0 coverage-only and 68 resistance-only flags, and "the coverage rule added no flags beyond it". Verified in revision8.py block 3 and statistics.json `multi_rule_agreement`. Recommended: also print kappa 0.59 and discordance 19.8% (in statistics.json, not in the text) and repeat the plain statement in Discussion para 4. |
| R06-7 | closed | supplementary/SM3_worked_example.md (AT 2025, steps 1-4; arithmetic verified) and SM3_template.csv, both in Supplementary_Material.docx. Note: the response says "2.3 refers to it", but only Discussion para 6 refers to SM3 (see V2-4). |
| R06-8 | closed | Discussion para 6 gives a plain-language reporting form. Table S2 is a traffic-light classification based on the UI. The Table 2 caption warns that spectrum-restricted columns use different pathogen sets and are not comparable. The authors declined a new figure for word and figure limits, which is reasonable because the table form meets the substance of the request. |
| R07-3 | closed | supplementary/TableS12_rule_grid.md and results/revision9/rule_grid.csv give the 3 x 4 grid. 3.4 now reads "depended on the threshold and the spectrum (kappa 0.00 to 0.76)", with the E. coli share (52.5%), rho (-0.92) and the S13 statement that every country-year falls below 90% (statistics.json `S13_spectrum_share_below90` = 1.0). "Substantial" has been removed. The mixing of numbers from two sources is reported as V2-2. |
| R07-4 | closed | 3.1, the Abstract and the Discussion use the common six-pathogen base (point-L counts 1/15/20/24 of 30, 6 with none; recomputed from TableS2_common_base_2025.csv). Table S2 gives the 85/90/95% classification. The "in 10 no regimen other than R5" sentence is gone. The basis of the counts is reported as V2-3. |
| R07-5 | open | Done: the Abstract claim was removed; 3.2 gives the error of L per species and site (verified against `driams_*_err_L`); Table S3 is per species and site with widths. Residual: scripts/get_data.py `--driams` downloads DRIAMS-B/C, but data/checksums.json has no DRIAMS entry. The check `known.get(f.name) and ...` (get_data.py:80) is therefore skipped, and no checksum is verified. The requested checksum is not in place. Fix: record the SHA-256 values, or verify against the Zenodo record's published MD5. |
| R07-6 | closed | 3.5 adds "across all 475,020 possible six-country subsets of the test countries P was worse in only 55.0%, so this contrast depends on which countries were drawn (post hoc)". Verified in revision8.py block 5: 29 countries, C(29,6) = 475,020. The persistence conclusion is kept. |

Summary: 10 closed, 6 open (R04-16, R04-18, R05-4, R05-6, R05-8, R07-5), 0 limitation.

## New issues

**V2-1 (MINOR): false statement about external prediction intervals.**
- Location: manuscript 3.5 para 1 ("95% prediction intervals of all models covered every external observation, indicating that they were too wide there").
- Evidence: Table 4 external row "Damped-trend ETS" gives 95% PI coverage 0.97, and results/revision8/statistics.json `external_cov95.B4` = 0.97. The sentence is hand-written prose and the number check cannot catch it.
- Fix: write "95% prediction intervals covered every external observation for all models except damped-trend ETS (97%), indicating over-wide intervals"; report the R1 width95 per model.

**V2-2 (MINOR): Section 3.4 mixes Table 3 and Table S12 values for the same D2 cell.**
- Location: manuscript 3.4 para 2; Table 3 (D2, 90%); Table S12.
- Evidence: The text gives "kappa 0.00 to 0.76" (S12 range, whose D2 90% cell is 0.76) and, in the same sentence, "0.64, 0.75 and 0.28 ... discordance 27.2%, 15.4% and 28.4%". Of these, 0.64 and 27.2 come from S12, while 0.75 and 15.4 come from Table 3. S12 has D2 at 90% as kappa 0.76 and discordance 15.2% from fresh Monte Carlo draws. The S12 caption discloses that the values may differ by Monte Carlo error, but a reader sees two values for one cell. The lower end, 0.00, is the degenerate six-pathogen 95% cell where 100% of country-years are below the threshold. That is the same artefact the paper calls uninformative for the pre-registered rule, so it should not anchor the range.
- Fix: either rebuild S12 with the Table 3 seeds or quote all three D2 values from one source; report the range over non-degenerate cells (0.07-0.76) or mark the 0.00 cell as degenerate.

**V2-3 (MINOR): "reached 90%" counts use point medians while Table S2 classifies by UI.**
- Location: Abstract ("1 of 30"), 3.1 (1/15/20/24, 6 none), Discussion para 4 ("a carbapenem did in two thirds"), Table S2.
- Evidence: The text counts point-median L >= 90%. Table S2, which the text cites, shows UI-based "meets" counts of 1/13/19/23 at 90%: LI (R2, R3) and SI (R2) have L >= 90 but are "uncertain". The text never says that its counts are point estimates, so a reader cannot reconcile them with S2. The 85/95% counts appear only in UI form (S2) and are not in the text.
- Fix: say "median lower bound at or above 90%" in 3.1 and add the UI-based "meets" counts. Alternatively, add a point-L count row to S2.

**V2-4 (LOW): response misstates where SM3 is referenced.**
- Location: REVIEW/response_R04-R07_round2.md, row R06-7, says "2.3 refers to it"; manuscript 2.3.
- Evidence: Only Discussion para 6 (rendered line 117) mentions Supplementary Material 3.
- Fix: add "(worked example and template: Supplementary Material 3)" to 2.3.

**V2-5 (LOW): the weight-variant comparison runs on a pipeline that does not reproduce the headline value.**
- Location: manuscript 3.1 ("70.1% versus 67.6% under the same recomputation"); revision9.py block 2.
- Evidence: The recomputation with largest-count weights (1,000 draws) gives a median R1 L of 67.59%, against the published 67.2% (Table 2, 4,000 draws). A 0.4-point shift in a median of country medians is larger than expected Monte Carlo error. This suggests the revision9 call differs from the release pipeline in options or inputs, not only in seed or draw count. The comparison is internally fair, but the source of the difference is undocumented.
- Fix: run the variant through the release pipeline with 4,000 draws so that the "max" arm reproduces 67.2%, or explain the difference.

**V2-6 (LOW): label collision between "S12".**
- Location: manuscript 2.8 (D7 "... a common pathogen base, S12, S13"), 2.9 and 3.6 (sensitivity analysis S12 = pneumococcal non-wild-type limit); 3.4 ("Supplementary Table S12" = rule grid).
- Evidence: The same label refers to a sensitivity analysis and to a supplementary table with unrelated content.
- Fix: always write "sensitivity analysis S12" and "Supplementary Table S12" in full, or renumber the sensitivity analyses (for example SA1-SA13).

Biosafety (Part B2): none of the fixes or new analyses involve organisms' genetic features, sequences, mutations or protocols. All work uses aggregated phenotypic proportions and public de-identified isolate-level susceptibility categories. No concern.
