# Verification round 3 (R00-R03), open rows only

| ID | Status | Justification |
|---|---|---|
| R00-4 | closed | Supplementary_Material.docx holds SM1 (protocol, deviations, map), STROBE/RECORD table with line numbers that match Final_Manuscript.pdf (e.g. 2.1 = line 82, 3.1 = line 241), Tables S2-S11 and Fig S1. Main text cites S1, S6 (line 77), S4 and S5 (line 89). Residual: STROBE item 12 names "PREREGISTRATION sections 7-10", which SM1 reproduces verbatim. |
| R00-8 | open | refs_formatted.json is abbreviated, but manuscript_rendered.md and the Final_Manuscript.docx reference list were not regenerated: still "The Lancet Infectious Diseases", "Critical Care Medicine", "Expert Review of Anti-infective Therapy", "Journal of Antimicrobial Chemotherapy", "Clinical Microbiology and Infection" next to "Crit Care", "Antimicrob Agents Chemother". The "Round 2 change" is not in the submitted manuscript. Re-render and re-export. |
| R00-10 | closed | All 8 wp:docPr in Final_Manuscript.docx carry descr text; TIFFs RGB/300 dpi. Minor: the single Fig S1 image in Supplementary_Material.docx has no descr. |
| R01-10 | limitation | Table S11 gives the direction of bias per omitted group and regimen; Discussion (line 121) summarises it. Typical shares by community/hospital onset are not in EARS-Net and the authors say so; accepted as data-based impossibility. |
| R02-2 | closed | 3.3 (line 89): among the 14 countries with a <1.7-fold change in reported isolates the mix component was larger in 9; matches results/revision5/statistics.json stable_subset (n 14, mix_dominant 9). |
| R02-11 | closed | matrix.csv has 69 rows including Hashiguchi 2019, Alvarez-Uria 2018 (IJID), Colson 2019, Wong 2016, de Kraker 2013; refs 55-57 now consistent; reviewer forward-citation hits included. |
| R03-6 | closed | A6 at 0.95 reported as not estimable (3.5, line 101; statistics.json A6_thr95 not estimable); R2/R3 forecast metrics in Table S9(a) (identical to revision5/forecast_R2_R3.csv); S6/S7 for all regimens in Table S10(a) (match S6S7_table). Defect to fix: the SM1 map rows "A5 secondary" and "A6" still point to results/release CSV and say "not in main text", i.e. the claimed map correction was not made. |
| R03-9 | closed | Exact sign-flip p 0.094/0.344 and "descriptively" in 3.5; per-country differences in Table S9(b) (P worse than ARIMA in 5 of 6; mean 0.31 matches); tuning-optimism sentence present. |
| R03-12 | closed | Bounds (median 0.27, max 6.5 pp; 30 country-years) match statistics.json incomplete_mix; S6/S7 for all regimens in Table S10(a), max change 0.5-0.6 pp. |
