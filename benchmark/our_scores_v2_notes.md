# OURS_v2 scores (journal-reader view; counts approximate)

1 novelty = 3. Frechet bounds plus a triple-resistance indicator is a neat, checkable idea, but the method is elementary partial identification applied to a known index. The decomposition is standard Kitagawa. The authors themselves call the contribution "methodological and specific".
2 gap = 3. The argument that independence is unverified for aggregate combination coverage is clear and well referenced. The clinical need for aggregate-only combination coverage is less convincing, and the second gap (mix vs resistance) is thin.
3 data = 3. One surveillance source (EARS-Net, 31 countries, 416 country-years, 14 years). Isolate-level validation is a single Swiss hospital in one year, 365 isolates, with pseudo-units. There is a temporal test and 6 held-out countries for forecasting only.
4 baselines = 4. Independence is the key comparator for the bounds. Six forecasting baselines, a tuning budget for B6 and P, six ablations, and probabilistic persistence were compared. No comparison with other aggregate-coverage methods.
5 sensitivity = 4. S1-S9, overdispersion inflation, threshold variants, conservative denominator variant, ablations. Several are null by construction (S2, S4). Table 5 omits S6, S7 and S9.
6 statistics = 4. Monte Carlo UIs, cluster bootstrap, Holm correction, kappa, calibration. Weaker points: isolates assumed independent, a factor-1.9 overdispersion ad hoc, floors on bootstrap p, 6 external countries, and no multiplicity control for the many exploratory tests.
7 robustness = 3. Regional and size-tertile breakdowns, an error check on DRIAMS, and exclusion analyses. There is little subgroup error analysis by pathogen, and the representativeness assumption of the triple-resistance subset was untested in real data.
8 insight = 3. Co-resistance is 3-9 times its independence value, and pathogen mix matters; both are plausible and expected. The decomposition is an accounting identity without drivers.
9 reproducibility = 3. Scripts, pinned data release and logged splits exist in the repository. The manuscript points to a placeholder for the repository URL or DOI, and author and AI verification sections are unfinished.
10 significance = 2. The headline gap between independence and bounds is about 2 points median (max 8). Primary decision analyses were degenerate or inconclusive, forecasting was null, and coverage covers only 8 pathogens and invasive isolates, with no clinical link.
11 clarity = 4. Well structured, honest limits, and readable figures (heatmap, Fig 8, Fig 4, Fig 6). Dense, with many exploratory add-ons; Table 4 is long and Fig 7 and Fig 5 are not in the supplied review of this assessment beyond the legends.

Total 36/55.

## Five weaknesses that most lower the scores
1. Small practical effect and narrow significance: independence overstates combination coverage by only about 2 points median, with no link to clinical decisions or outcomes. Coverage is of eight surveillance pathogens only.
2. The pre-registered decision-rule and forecasting analyses were uninformative or null (degenerate all-pathogen rule, failed success criterion), so much of the paper is exploratory rescue (D2-D5), and the locked test was accessed three times.
3. Thin external validation of the central claim: the check uses one Swiss hospital, one year and 365 isolates in pseudo-surveillance units, and the key assumption that the triple-resistance subset is representative is untestable there.
4. Modest methodological novelty: elementary Frechet bounds and Kitagawa decomposition, one surveillance source, and no comparison with other approaches to joint resistance such as copula or correlation-based models.
5. Reproducibility and completeness gaps: the repository or Zenodo link is a placeholder, author, ethics, funding and human-verification sections are unfinished, and heavy AI authorship is not yet backed by described human checking.
