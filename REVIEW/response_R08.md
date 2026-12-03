# Response to R08 (reproduction)

| id | response | evidence |
|---|---|---|
| R08-1 | README now has an "Order of analyses behind the archived results" section listing release1-3, revision1-9, dev_fix, D3/D5 scripts, rescore, worked example, reviewer controls, then table/figure/docx builders. | README.md |
| R08-2 | Quick mode writes only its own run records (results/runs/dev_quick/, results/dev_quick_summary.csv). README documents that `git diff` will show timing and last-digit float changes there. Paper outputs regenerate identically, as R08 confirmed. Bitwise identity of timing records is not achievable, so this stays a documented limitation. | README.md |
| R08-3 | Hard-coded /home/user/fyp_3 paths replaced by paths relative to the script. A grep finds no remaining absolute paths, and both scripts run. | scripts/r05_controls.py, scripts/r07_controls.py |
| R08-4 | The full run is now marked optional and placed after table generation. README warns that it rewrites dev_selected_configs.json and must be compared with the committed copy, not used for a new release. | README.md |
| R08-5 | README notes how to identify the release (checksums, dataset id) if dataset 2080 is withdrawn. An archival copy is planned with the Zenodo deposit; the Zenodo DOI is an author-only item in AUTHOR_VERIFICATION_CHECKLIST.md. | README.md |
| R08-6 | README recommends a fresh venv. A transitive lockfile is not added; direct dependencies are pinned. | README.md |
| R08-7 | Seed policy is stated in README (fixed seeds; 10 GBM seeds full, 2 quick). | README.md |
| R08-8 | New results/archived_reanalysis_log.csv lists every script that reads archived test predictions, what it reads, and that it makes no new predictions. The test-access log stays at the 3 release runs. Manuscript 2.8 already labels these re-analyses. | results/archived_reanalysis_log.csv |
