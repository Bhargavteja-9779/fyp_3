# Author verification checklist (must be completed by the human authors before submission)

Authors remain fully accountable for every statement. Tick each item personally.

## Journal and submission
- [ ] Confirm in Clarivate JCR (2025 data, June 2026 release) that Frontiers in Public Health is Q1 in Public, Environmental & Occupational Health (only third-party mirrors were available to us).
- [ ] Confirm Web of Science Master Journal List status (not on hold/suppressed) at submission time.
- [ ] Confirm the current APC (CHF 3,150 as listed on frontiersin.org on 2026-12-01) and institutional agreements.
- [ ] Confirm the Frontiers in Public Health reference style (Harvard or Vancouver) and abstract word limit; reformat if needed.
- [ ] Choose the section (Infectious Diseases: Epidemiology and Prevention) in the submission system.

## Content
- [ ] Verify the intrinsic-resistance rules in Table 1 against the current EUCAST Expected Resistant Phenotypes document (eucast.org was not accessible to our scripts).
- [ ] Verify the EARS-Net case definition and deduplication rule (first isolate per patient, pathogen and year; blood and CSF) against the current EARS-Net reporting protocol.
- [ ] Read the full text of the five closest prior studies (Leclerc 2020; Bielicki 2016, 2020; Williams 2024; Batista 2026) and confirm the manuscript describes them accurately.
- [ ] Spot-check at least 20 references against the original articles (all 59 references were machine-verified against Crossref or OpenAlex for existence and metadata only).
- [ ] Re-run `make all` on a clean machine and confirm the numbers in the manuscript match results/numbers.json.
- [ ] Confirm that the exploratory analyses (deviations D1-D6) are acceptable to the authors as reported, and that the three locked-test accesses are disclosed (results/test_access_log.csv).

## Statements
- [ ] Author list, affiliations, ORCID, corresponding author.
- [ ] CRediT contributions for every author.
- [ ] Funding statement and conflicts of interest.
- [ ] Ethics: confirm whether your institution requires a waiver for analysis of public aggregated data.
- [ ] Generative-AI statement: confirm tool, version, purpose and the verification undertaken match your use; consider uploading prompts/outputs as supplementary (Frontiers encourages this).
- [ ] Deposit code and results in a public archive (e.g. Zenodo) and insert the DOI in Data availability.
- [ ] Optional: register the pre-registration on OSF with its original commit timestamp.
- [ ] Suggested reviewers (no conflicts) in the cover letter.
- [ ] Confirm the agents included in each EARS-Net antibiotic class (third-generation cephalosporins, aminoglycosides, carbapenems, fluoroquinolones) from the current EARS-Net reporting protocol and state them in Methods 2.1 (the Atlas export gives class labels only; the ECDC protocol page could not be retrieved by our scripts).
- [ ] Add alt text for each figure in the submission system.
- [ ] Confirm the Claude Code version used (model claude-opus-5-5) for the AI statement.
