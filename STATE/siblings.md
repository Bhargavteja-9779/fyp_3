# Sibling projects (rechecked 2026-12-01T17:05:26Z)
| repo | most advanced branch | phase/step | journal | topic | core method + primary data |
|---|---|---|---|---|---|
| fyp_1 | claude/zealous-shannon-53s4xk | P4 4.1 literature matrix | Frontiers in Public Health | Real-time reliability of European AMR surveillance: revisions of EARS-Net country estimates between annual releases, mechanisms, consequences for trend flags and forecast evaluation | release-vintage revision analysis; EARS-Net vintages |
| fyp_2 | claude/amazing-albattani-bepjw7 | P6 G.1 pipeline | Frontiers in Public Health (ID Epidemiology & Prevention) | Coherence of EU 2030 AMC and AMR targets: lagged asymmetric country-panel models of consumption -> resistant BSI incidence (MRSA, 3GC-R E. coli, CR K. pneumoniae), out-of-sample, target scenarios | country panel regression; ESAC-Net + EARS-Net incidence |
| fyp_4..13 | not present (list_repos) | - | - | - | - |

amr_3 (this repo) chose C11: national syndromic coverage of empiric regimens for BSI. Separation:
- Research question differs from both (regimen coverage / empiric therapy decision, not revisions or targets).
- Shares EARS-Net as data source with both; core method differs (coverage estimand with partial-identification bounds; threshold early warning). To avoid fyp_1 overlap, this project does NOT use release vintages or revision analysis. To avoid fyp_2 overlap, consumption enters only as an optional forecasting covariate, never as a causal exposure, and EU target attainment is not analysed.
- Same journal as both siblings (allowed by E.2b).
