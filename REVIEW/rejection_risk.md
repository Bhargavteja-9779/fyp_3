# Rejection-risk report (K.6), 2026-12-09

No risk is zero and acceptance is not guaranteed.

| Area | Risk | Evidence | Severity | Mitigation | Fixed? |
|---|---|---|---|---|---|
| Novelty | Reviewers may see bounding as a simple application of Fréchet bounds | No prior AMR coverage study bounds joint resistance from aggregates (REVIEW/novelty_recheck_2026-12-09.md; R02; benchmark v5 pass) | Moderate | Contribution framed as specific and methodological (Discussion para 2), with decision consequences quantified | Partly |
| Scope of main result | Effective only for one combination with a published combined indicator | Bounds near-point for other regimens | Moderate | Title, abstract and conclusions narrowed (R13-1) | Yes |
| Methodology | Tightening assumes representativeness of isolates tested for all three classes | DRIAMS-C shows small over-tightening (<= 0.38 percentage points) | Low-moderate | Conservative variant; limitations | Yes |
| Data | Weights are reported-isolate shares; onset and polymicrobial episodes unknown; laboratory participation changed | 2.1, limitations | Moderate | Estimand defined as in vitro surveillance-pathogen coverage; sensitivity analyses S5-S7 | Disclosed |
| Confounding and bias | Breakpoint changes 2019-2021 | Annual S8 / dependence ratio (Table S13) | Low-moderate | Disclosed; AG I-as-R sensitivity | Yes |
| Statistics | Clustering within laboratories ignored; exploratory analyses without multiplicity correction | 2.4, 2.8 | Moderate | Overdispersion widening for change; all exploratory analyses labelled | Disclosed |
| Reproducibility | ECDC dataset could be withdrawn; no transitive lockfile | R08 | Low | Checksums; Zenodo deposit (author item) | Partly |
| Baselines | Forecasting model not better than persistence | Table 4 | Low (null reported honestly) | Reported as negative result | n/a |
| Generalisation | Europe only; isolate-level check in two Swiss laboratories, one year | 3.1, limitations | Moderate | Disclosed | Disclosed |
| Clinical relevance | Coverage is not a clinical outcome; 90% threshold conventional | Discussion | Moderate | Framed as surveillance practice, not treatment advice; Table S2 "not a treatment recommendation" | Disclosed |
| Writing and presentation | Some figure-legend and figure-design points from R13 (R13-6 to R13-12) not yet applied | REVIEW/review_R13.md | Minor-moderate | Deferred to first revision by author decision | No |
| Review process | Final verification of 48 fixes and the R10-R12 review rounds were not completed before submission (usage limits; author decision to submit) | REVIEW/issues.csv (status fixed-unverified) | Moderate | Authors should spot-check before submission; real peer review will follow | No |
| Formatting | Frontiers template, abstract limit and reference style not verified against the live site | journal_selection/author_guidelines.md | Low | Author checklist item | No |
| Citations | All 58 verified for existence; claim support audited against abstracts (77 occurrences, 6 partial items fixed) | manuscript/references/verification.csv; REVIEW/citation_audit.csv | Low | Authors spot-check full texts | Mostly |
| Journal specifics | Frontiers requires generative-AI disclosure and human accountability | Generative AI statement; Acknowledgements | Low | Authors must complete the human-verification text | Author item |
| Integrity and ethics | Public aggregated and CC0 isolate data; no patient data | Ethics statement | Low | Authors confirm institutional waiver | Author item |
| Biosafety (Part B2) | None: phenotypic proportions only; no genes, mutations, organisms or sequences | All analyses | Very low | - | n/a |
| Similarity | No similarity report run (no access to iThenticate) | - | Low | Text is original; sibling projects (STATE/siblings.md) address different questions | Not run |
| Timeline | Target journal median 69 days submission to acceptance (n = 60 sampled articles) against a 90-day target | journal_selection/timeline_summary.csv | - | Measured, not guaranteed | - |
