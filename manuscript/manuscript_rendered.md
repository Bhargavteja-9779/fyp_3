# How well do empiric antibiotic regimens cover bloodstream infection pathogens in Europe? National syndromic coverage with partial identification, 31 countries, 2012-2025

Running title: National syndromic antibiotic coverage in Europe

Authors: [AUTHOR NAMES]; Affiliations: [AFFILIATIONS]; Corresponding author: [NAME, EMAIL]

## Abstract

**Background:** Empiric antibiotic choices for bloodstream infection are made before the pathogen is known, and national guidance usually reads resistance one pathogen at a time. Published surveillance reports only marginal resistance proportions, so the coverage of combination regimens is not identified from these data, and assuming independence between resistances can mislead.

**Methods:** We used European Antimicrobial Resistance Surveillance Network data (ECDC Surveillance Atlas release with data to 2025) for eight pathogens in 416 country-years from 31 countries, 2012-2025. For five pre-specified regimens we estimated the share of invasive isolates that at least one regimen agent would cover, with sharp bounds where joint resistance is unobserved, tightened by published combined-resistance indicators. Pre-registered analyses compared coverage-based and single-pathogen threshold rules and evaluated forecasts on a locked 2023-2025 test period and six held-out countries.

**Results:** Median lower-bound coverage was 68.2% (interquartile range 53.3-76.7%) for third-generation cephalosporin monotherapy and 97.6% for carbapenem plus vancomycin. Bounds were narrow (median width 2.4 percentage points for cephalosporin plus aminoglycoside), but an independence assumption placed coverage of that combination above the data-implied upper bound in 95.4% of country-years. Cephalosporin coverage fell in 15 of 29 countries and rose in 8; shifts in pathogen mix outweighed within-pathogen resistance change in 19 of 28 countries. The pre-registered rule comparison was uninformative because intrinsic resistance kept all-pathogen cephalosporin coverage below 90% everywhere. In an exploratory analysis restricted to the regimen's intended spectrum, coverage- and Escherichia coli-based rules agreed moderately well (kappa 0.75) but disagreed in 15.4% of flagged country-years. A partially pooled forecasting model was not more accurate than persistence or ARIMA forecasts.

**Conclusions:** Aggregate surveillance can support regimen-level coverage estimates if unobserved joint resistance is bounded rather than assumed away; independence-based estimates overstate combination coverage. Coverage changes are driven by pathogen mix as much as by resistance, which single-pathogen thresholds cannot show. Estimates are restricted to eight surveillance pathogens and invasive isolates from participating laboratories.

**Keywords:** antimicrobial resistance; bloodstream infection; empiric antibiotic therapy; syndromic antibiogram; surveillance; partial identification; EARS-Net; forecasting

## 1 Introduction

Bloodstream infections caused by resistant bacteria account for a large share of the burden of antimicrobial resistance in Europe and worldwide (1-3), and that burden is projected to grow (4). Treatment usually starts before culture results are available. Empiric therapy that turns out to be inactive against the causative organism is associated with higher mortality in sepsis and bloodstream infection (5-8), and sepsis guidelines recommend prompt broad empiric treatment chosen with local resistance in mind (9,10).

National and regional prescribing guidance typically translates surveillance into empiric recommendations through single-pathogen resistance thresholds, for example avoiding an agent when resistance in the dominant pathogen exceeds 10% or 20% (11,12). Such rules ignore the mix of pathogens that cause the syndrome and the intrinsic resistance of some of them. Weighted-incidence syndromic combination antibiograms (WISCA) address this by weighting the probability that a regimen covers each pathogen by how often that pathogen causes the syndrome (13,14). WISCA has been applied to hospital and network data for paediatric and adult bloodstream infection (15-17), alongside other decision-support models for empiric therapy (18) and, with literature-derived inputs, to neonatal and paediatric sepsis regimens across Asian countries (19,20). Composite national indices such as the Drug Resistance Index aggregate resistance across drugs weighted by consumption (21,22), but have been criticised as poor measures of treatment effectiveness (23).

Two gaps limit the use of routinely published national surveillance for empiric therapy decisions. First, these data report resistance to each antibiotic class separately. For a combination regimen, coverage depends on how often isolates are resistant to both agents, which is not observed. Leclerc and colleagues showed that a national composite resistance index for infection syndromes can be built from open surveillance datasets, including the ECDC Surveillance Atlas (24), but that work assumed susceptibility where data were missing and did not address unobserved joint resistance. Second, it is unknown how coverage has evolved over time, how far changes reflect shifts in pathogen mix rather than resistance, whether coverage-based rules agree with the single-pathogen rules used in practice, and whether coverage loss can be anticipated. Existing analyses of European surveillance describe single pathogen-drug trends (25-27) or project resistance burden (28), and forecasting studies target single-drug resistance percentages (29,30).

We therefore estimated national syndromic coverage of five empiric regimens for bloodstream infection in European countries from 2012 to 2025, using partial identification (31) instead of an independence assumption. We pre-registered four questions: the level and identification bounds of coverage (Sections 3.1-3.2, Table 2, Figures 2-3, Figure 8); the change in coverage and its decomposition into pathogen mix and resistance (Section 3.3, Figure 4); the agreement between coverage-based and single-pathogen threshold rules (Section 3.4, Table 3, Figure 5); and whether coverage can be forecast with calibrated uncertainty and used for early warning (Section 3.5, Table 4, Figures 6-7).

## 2 Materials and methods

### 2.1 Design, data and reporting

This was a retrospective observational study of routinely collected, aggregated surveillance data, reported following STROBE and RECORD (32,33) (Supplementary Table S1). The study protocol, analyses, splits, models, hyperparameter budgets, statistical tests and failure criteria were registered in a time-stamped repository commit before any coverage value or forecast was computed (Supplementary Material 1). Two deviations made after the first analysis run are described in Section 2.8 and labelled throughout.

Data came from the European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), through the ECDC Surveillance Atlas of Infectious Diseases export service (release dataset "2025.AMR.YEARLY.SDW9", pinned by identifier and checksum). EARS-Net collects antimicrobial susceptibility results of invasive isolates (blood and cerebrospinal fluid) from participating laboratories, with one isolate per patient, pathogen and year. For each country, year and pathogen-antibiotic group the Atlas reports the number of isolates tested and the numbers resistant (R), susceptible with increased exposure (I) and susceptible (S). Eight pathogens are included: Escherichia coli, Klebsiella pneumoniae, Pseudomonas aeruginosa, Acinetobacter species, Staphylococcus aureus, Streptococcus pneumoniae, Enterococcus faecalis and Enterococcus faecium. We used years 2012-2025, the first year with all eight pathogens reported. A country-year was included when E. coli, K. pneumoniae and S. aureus each had at least one tested isolate and at least six of the eight pathogens were reported (Figure 1). Of 418 country-years, 416 were included, representing 4,574,454 isolates.

### 2.2 Estimand

For country c, year t and regimen r, syndromic coverage is

C(c,t,r) = sum over pathogens k of w(c,t,k) q(c,t,k,r),

where w is the share of pathogen k among invasive isolates of the eight pathogens (estimated from the largest tested count reported for that pathogen) and q is the probability that an isolate of pathogen k is not resistant to at least one regimen agent considered clinically adequate for it. Isolates reported as S or I were counted as covered. The five regimens were a third-generation cephalosporin (3GC, cefotaxime or ceftriaxone; R1), 3GC plus an aminoglycoside (R2), a carbapenem (R3), 3GC plus vancomycin (R4) and a carbapenem plus vancomycin (R5); aminopenicillin plus aminoglycoside (R6) was exploratory. Piperacillin-tazobactam could not be analysed because EARS-Net does not report it for Enterobacterales.

Pathogen-agent rules followed EUCAST expert rules on intrinsic resistance (34) (Table 1). P. aeruginosa, Acinetobacter species and enterococci were counted as not covered by 3GC; enterococci as not covered by carbapenems; aminoglycosides were counted only for Gram-negative pathogens because aminoglycoside monotherapy is not adequate for Gram-positive bacteraemia. Meticillin-susceptible S. aureus was counted as covered by 3GC and carbapenems. For S. pneumoniae, where only penicillin results are reported, 3GC and carbapenem coverage was bounded between the penicillin-susceptible proportion and 1.

### 2.3 Partial identification of combination coverage

For a combination of agents A and B with resistance proportions a and b, the proportion resistant to both is not reported. Without further assumptions it lies in [max(0, a + b - 1), min(a, b)] (Frechet bounds) (31,35). For E. coli and K. pneumoniae, EARS-Net also reports the proportion resistant to a 3GC, a fluoroquinolone and an aminoglycoside together; because such isolates are resistant to both the 3GC and the aminoglycoside, this proportion raises the lower limit of joint resistance. Coverage bounds L (lower) and U (upper) follow. L is the coverage guaranteed by the data and was used for decisions; U - L is the width of the identified set. As a pre-registered reference (S8) we also computed coverage under independence, in which joint resistance equals a times b.

### 2.4 Uncertainty

Sampling uncertainty was propagated by Monte Carlo simulation with 4,000 draws per country-year: each resistance proportion from a Jeffreys beta posterior and pathogen shares from a Dirichlet posterior. Point estimates are posterior medians of L and U; 95% uncertainty intervals (UI) span the 2.5th percentile of L and the 97.5th percentile of U. Countries are the unit of summary; European summaries are unweighted medians across countries.

### 2.5 Change and decomposition

For each country and regimen, the change in L between the means of 2012-2014 and 2023-2025 was estimated with Monte Carlo 95% UIs (countries with at least two years in each window). The change in R1 coverage was decomposed into a pathogen-mix component and a within-pathogen resistance component with the symmetric Kitagawa decomposition (36).

### 2.6 Agreement between decision rules

Each country-year was flagged by a coverage rule (L for R1 below 90%) and by a single-pathogen rule (3GC-resistant E. coli above 10%) (12). The primary statistic was the discordance proportion: country-years flagged by exactly one rule among those flagged by either. The pre-registered hypothesis was that discordance would be at least 20%. We also report Cohen's kappa, secondary thresholds (80% and 95% coverage; 20% resistance; E. coli or K. pneumoniae above 10%) and the analogous comparison for carbapenem coverage versus carbapenem-resistant K. pneumoniae. Confidence intervals came from a country-cluster bootstrap (2,000 resamples).

### 2.7 Forecasting and early warning

The forecast target was L for R1 (primary), R2 and R3, one to three years after a forecast origin T, using data up to year T only. Because year-T data are published around November of year T + 1, a one-year horizon is effectively a nowcast. Six countries (BE, DE, ES, FI, IS, IT) were drawn at random with a fixed seed before modelling and excluded from development. Development used the remaining countries with origins 2016-2019 and target years up to 2022. Hyperparameters were tuned on development data only, and then frozen. The locked test used origins 2022-2024 and target years 2023-2025, in internal and external countries.

Six baselines were compared: persistence (B1), the mean of the last three years (B2), a local linear trend (B3), damped-trend exponential smoothing (B4), ARIMA chosen by corrected AIC (B5) and pooled gradient boosting with quantile outputs (B6). The proposed model (P) forecasts every component of the estimand, each pathogen-drug resistance proportion on the logit scale and the pathogen mix as log-ratios, as a damped local trend whose drift is shrunk towards the mean drift of internal countries (empirical-Bayes partial pooling), with binomial measurement error; component draws are recombined through the estimand, so forecasts respect the identification bounds. B6 and P each had a tuning budget of 30 configurations. Six ablations removed one element of P at a time (Table 4 note). Forecasts were scored with the continuous ranked probability score (CRPS) (37-40), with the mean absolute error of the median and the coverage of 95% prediction intervals as secondary metrics. Differences in mean CRPS between P and each baseline were tested with a country-cluster bootstrap and Holm correction (41). The pre-registered success criterion was that P beat the best development baseline on the internal test (Holm-adjusted p < 0.05) and was not worse on external countries. For early warning, the predicted probability that L would fall below 90% was evaluated with the Brier score, the area under the receiver operating characteristic curve (AUROC), calibration and decision curves (42).

### 2.8 Deviations from the pre-registration

After the first analysis run, two deviations were made and documented before being computed. D1 corrected an implementation error in sensitivity analysis S1 (counting I as not covered): MRSA and high-level gentamicin results are reported as R only, and the code had treated them as missing. D2 was an exploratory amendment prompted by a result: because P. aeruginosa, Acinetobacter species and enterococci are intrinsically resistant to 3GC, all-pathogen 3GC coverage was below 90% in every country-year, which made the pre-registered rule comparison and early-warning analysis uninformative. We therefore defined spectrum-restricted coverage, renormalising pathogen weights over the regimen's intended spectrum (R1: E. coli, K. pneumoniae, S. aureus, S. pneumoniae; R2 and R3: these plus P. aeruginosa and Acinetobacter species; R4: R1 spectrum plus enterococci; R5: all eight), and repeated the agreement, forecasting and early-warning analyses with all hyperparameters frozen. The locked test data were accessed 2 times in total (one pre-registered run and one exploratory run), both logged.

### 2.9 Sensitivity analyses and software

Pre-registered sensitivity analyses (Table 5) counted I as not covered (S1, corrected per D1), treated Acinetobacter 3GC coverage as unknown (S2), allowed carbapenem coverage of aminopenicillin-susceptible E. faecalis (S3), reduced assumed vancomycin coverage of S. aureus to 99% (S4), fixed pathogen weights at each country's average (S5), excluded country-years with incomplete pathogen mix (S6) or fewer than 100 isolates (S7), and computed the independence reference (S8). Analyses used Python with NumPy, pandas, statsmodels and LightGBM; code, configuration hashes, run logs, the test-access log and all result files are openly available (see Data availability). All tables, figures and numbers in this article were generated by scripts from the result files.

## 3 Results

### 3.1 Coverage of empiric regimens

The first question was how much of invasive infection by the eight surveillance pathogens each regimen covers. Coverage differed widely between regimens and countries (Table 2, Figure 2). The median lower bound was 68.2% for 3GC monotherapy (interquartile range [IQR] 53.3-76.7%; range 18.8-84.5%), 76.7% for 3GC plus aminoglycoside, 83.4% for a carbapenem, 83.5% for 3GC plus vancomycin and 97.6% for a carbapenem plus vancomycin. Across countries, median 3GC coverage was 69.7% in 2012 and 66.1% in 2025 (Figure 3). All 416 country-years had all-pathogen 3GC coverage below 90%, because pathogens intrinsically resistant to 3GC made up more than a tenth of isolates everywhere.

### 3.2 How informative are aggregate data for combinations?

The second question was whether combination coverage can be estimated from marginal resistance data without an independence assumption. The identified sets were narrow for most country-years: the median width was 2.4 percentage points for 3GC plus aminoglycoside, and only 1.4% of country-years had widths above 10 points (Table 2). Independence gave coverage of this combination that lay above the upper bound of the identified set in 95.4% of country-years, by a median of 5.1 percentage points (maximum 10.8; Figure 8). Data on combined resistance therefore contradict independence: resistance to cephalosporins and aminoglycosides co-occurs more often than independence implies, and estimates that assume it overstate the coverage of the combination.

### 3.3 Change in coverage and its sources

The third question was how coverage changed and why. Between 2012-2014 and 2023-2025, 3GC coverage fell in 15 of 29 countries and rose in 8 (95% UI excluding zero), with a median change of -2.0 percentage points (range -12.6 in CY to 8.7 in SK; Figure 4). In the decomposition, the median absolute contribution was 2.3 percentage points for pathogen mix and 1.4 for within-pathogen resistance; mix changes were the larger component in 19 of 28 countries. Holding pathogen weights fixed at each country's average changed 3GC coverage by a median of -0.2 percentage points but by up to 9.8 points in individual country-years (Table 5, S5).

### 3.4 Agreement with single-pathogen threshold rules

The fourth question asked whether coverage-based and E. coli-based rules flag the same country-years. As pre-registered, discordance was 33.9% (95% CI 21.1-49.2%), which formally meets the hypothesis threshold of 20%. The result is degenerate, however: the coverage rule flagged all 416 country-years (kappa 0.00), so the discordance reflects only how often E. coli resistance was at or below 10%, not a disagreement about which countries need different empiric treatment (Table 3; Supplementary Figure S1). We do not interpret it as support for the hypothesis.

In the exploratory spectrum-restricted analysis (D2), 3GC coverage was below 90% in 66.1% of country-years. The coverage rule and the E. coli rule agreed moderately well (kappa 0.75, 95% CI 0.60-0.86), with discordance of 15.4% (95% CI 8.3-25.6%) among 298 flagged country-years. Discordant country-years split evenly: 23 were flagged by coverage only, of which 20 had 3GC-resistant K. pneumoniae or MRSA above 20% while E. coli resistance was at or below 10%, and 23 by the E. coli rule only, where E. coli resistance just exceeded 10% but coverage remained at or above 90% (Figure 5). For carbapenems, agreement with a K. pneumoniae carbapenem-resistance rule was lower (kappa 0.63).

### 3.5 Forecasting and early warning

The fifth question was whether coverage can be forecast. In development data, P had the lowest CRPS (2.06 percentage points) ahead of ARIMA (2.23). On the locked internal test (135 country-origin-horizon cases), P did not differ from ARIMA (CRPS difference -0.05, 95% CI -0.38 to 0.25; Holm p = 0.797) and was slightly worse than persistence (difference 0.15, 95% CI 0.02 to 0.28). P was more accurate than the local linear trend (difference -1.42) and gradient boosting (difference -0.54) (Table 4, Figure 6). In external countries P was less accurate than ARIMA (difference 0.31, 95% CI 0.07 to 0.52). The pre-registered success criterion was therefore not met. Among the ablations, removing damping or pooling worsened P slightly on the internal test, whereas forecasting the coverage series directly was slightly better (difference -0.16, 95% CI -0.27 to -0.06), indicating that component-wise recomposition did not add accuracy.

For spectrum-restricted 3GC coverage (exploratory, D2), forecasts from P separated country-years above and below 90% well (internal AUROC 1.00, Brier score 0.035; external AUROC 0.95, Brier 0.107), and gave higher net benefit than alerting on the last observed value at all thresholds examined (net benefit at a 20% threshold 0.700 versus 0.650 internally; Figure 7). The calibration slope above 1 internally (5.51) indicates under-confident probabilities. Because the last-value comparator was deterministic and probabilistic persistence had similar CRPS, this result shows that probabilistic coverage forecasts are usable for alerting, not that P is superior.

### 3.6 Sensitivity analyses

Results were stable to the pre-registered assumptions (Table 5). Counting I results as not covered lowered 3GC coverage by a median of -0.7 percentage points after the correction in D1. Treating Acinetobacter coverage as unknown did not change lower bounds. Allowing carbapenem coverage of ampicillin-susceptible E. faecalis raised carbapenem coverage by a median of 6.8 percentage points. Excluding country-years with incomplete pathogen mix or fewer than 100 isolates left the pre-registered discordance essentially unchanged (32.6% and 33.4%).

## 4 Discussion

We estimated how much of invasive infection by eight major pathogens common empiric regimens would cover in 31 European countries over 14 years. Three findings stand out. Marginal surveillance data identify combination coverage within narrow bounds once published combined-resistance indicators are used, and an independence assumption overstates combination coverage beyond what the data allow in 95.4% of country-years. Changes in coverage over the past decade were driven at least as much by shifts in which pathogens cause invasive infection as by resistance within pathogens. And neither of our pre-registered decision analyses produced the clean result we anticipated: all-pathogen 3GC coverage is below 90% everywhere for structural reasons, and a component-wise forecasting model did not beat persistence or ARIMA.

The independence result matters for anyone building syndromic indices from published aggregates. Hospital WISCA studies use isolate-level data in which joint resistance is observed directly (13-15,17). National indices built from aggregate data, such as the composite index of Leclerc and colleagues (24) and use-weighted indices (21,22), have to make some assumption about joint resistance or about missing data. Our bounds show that, for cephalosporin-aminoglycoside combinations, the conventional simplification is not merely uncertain but contradicted by the published combined-resistance indicator. Reporting bounds costs little: for most country-years the identified interval was narrower than 3 percentage points.

The decomposition result reframes how coverage trends should be read. Single-pathogen trend reports (25-27) describe resistance within species, but empiric coverage also depends on the share of infections caused by species with intrinsic resistance, such as enterococci and P. aeruginosa. Earlier work showed that intrinsic and acquired resistance contribute differently to the burden of resistant infections in Europe (43). In 19 of 28 countries the mix component was larger, so a stable E. coli resistance percentage does not imply stable empiric coverage. Part of the mix signal may reflect changes in laboratory participation or blood-culturing practice rather than epidemiology, which surveillance aggregates cannot separate.

The rule-agreement analysis illustrates how a pre-registered estimand can fail. Applied to all eight pathogens, a 90% coverage threshold for 3GC monotherapy is unattainable because of intrinsic resistance, so the coverage rule flags every country and the formally positive test of our hypothesis carries no information. Clinicians do not expect a cephalosporin alone to treat enterococcal or pseudomonal bacteraemia, and spectrum-restricted coverage corresponds better to the question guideline committees ask. In that exploratory analysis the E. coli threshold rule agreed reasonably with coverage (kappa 0.75), consistent with E. coli being the dominant pathogen, but disagreed for about one in seven flagged country-years, mostly where K. pneumoniae or MRSA resistance was high. Resistance thresholds for empiric therapy are themselves heterogeneous and weakly justified (12), and coverage provides a single scale on which regimens and countries can be compared.

The forecasting results agree with experience in epidemic forecasting, where simple baselines are hard to beat at short horizons (40). Annual national resistance proportions change slowly, so persistence already captures most of the predictable signal, and the component structure of P did not help. Gradient boosting and linear trends were clearly worse, which argues against extrapolating short-term trends in surveillance data. Probabilistic forecasts were nevertheless useful for flagging country-years below 90% spectrum coverage, mainly because coverage is persistent.

These findings have practical implications. Agencies that publish surveillance summaries could add regimen-level coverage with identification bounds, using indicators they already release. Guideline groups, which currently rely on heterogeneous resistance thresholds (12), could compare candidate regimens on a common coverage scale and should not rely on independence-based combination estimates. Our open code reproduces all estimates from the public Atlas export.

The study has limitations. Coverage refers to the eight EARS-Net pathogens, not to all causes of bloodstream infection; Enterobacter species, Proteus species, streptococci other than S. pneumoniae, coagulase-negative staphylococci and anaerobes are absent, so absolute coverage of real infections may be higher or lower. National estimates also hide variation between facilities and regions within a country, which can be substantial (44). Pathogen weights come from isolates reported by participating laboratories, which may over-represent hospital-onset and severe infection and differ in coverage across countries (45). EARS-Net does not distinguish community from hospital onset in the Atlas export, and regimens appropriate for one setting are not appropriate for the other. Breakpoint versions and the 2019 redefinition of the I category cannot be traced by country-year; sensitivity analysis S1 suggests a small effect. Piperacillin-tazobactam, a common empiric agent, could not be studied. S. pneumoniae coverage relied on penicillin results with bounds. Coverage of combinations was bounded, not point-identified, and the independence finding concerns 3GC-aminoglycoside combinations, where a combined-resistance indicator exists. The spectrum-restricted analyses were defined after seeing results and are exploratory, and the locked test data were evaluated twice. The study is descriptive and predictive; it makes no causal claim about drivers of coverage.

Future work could apply the same bounds to isolate-level surveillance where joint resistance is observed (15,17), to validate the identified sets directly, and extend coverage to syndromes defined by onset setting once surveillance distinguishes them.

## 5 Conclusions

Published national surveillance can support regimen-level estimates of empiric coverage for bloodstream infection if unobserved joint resistance is bounded rather than assumed. Independence-based estimates overstate combination coverage. Coverage trends reflect pathogen mix as much as resistance, and simple forecasts are as accurate as more complex ones.

## Data availability statement

Publicly available datasets were analysed in this study. EARS-Net data are available from the ECDC Surveillance Atlas of Infectious Diseases (https://atlas.ecdc.europa.eu), release dataset 2025.AMR.YEARLY.SDW9; ECDC material is licensed under CC BY 4.0, and this work modifies it by computing derived indicators. Code, split files, configuration files, run logs, result files and the pre-registration are available at [REPOSITORY URL / ZENODO DOI TO BE ADDED BY AUTHORS].

## Ethics statement

This study analysed publicly available, aggregated national surveillance data containing no individual-level information. Ethical approval and informed consent were not required for this secondary analysis of aggregated public data; authors should confirm whether their institutions require a formal waiver.

## Author contributions

[CRediT roles to be completed by the authors: Conceptualization, Data curation, Formal analysis, Methodology, Software, Validation, Visualization, Writing - original draft, Writing - review and editing.]

## Funding

[To be completed by the authors.]

## Acknowledgements

We thank the EARS-Net national focal points and participating laboratories, and ECDC, whose surveillance data made this study possible.

## Generative AI statement

The authors used a generative AI system (Anthropic Claude, model Claude Opus 5.5, accessed via Claude Code in December 2026) to assist with literature searching, writing analysis code, running analyses and drafting the manuscript text. All analyses were pre-registered and executed by code whose outputs are archived; all numbers in the text are generated from result files; all references were verified against Crossref or OpenAlex. The authors reviewed, verified and take full responsibility for the content. [Authors to confirm and complete per Frontiers policy, including verification undertaken.]

## Conflict of interest

[To be completed by the authors.]

## References

1. Cassini A, Högberg LD, Plachouras D, Quattrocchi A, Hoxha A, Simonsen GS, et al.. Attributable deaths and disability-adjusted life-years caused by infections with antibiotic-resistant bacteria in the EU and the European Economic Area in 2015: a population-level modelling analysis. The Lancet Infectious Diseases. 2019;19(1):56-66. doi: 10.1016/s1473-3099(18)30605-4
2. Murray CJL, Ikuta KS, Sharara F, Swetschinski L, Robles Aguilar G, Gray A, et al.. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. The Lancet. 2022;399(10325):629-655. doi: 10.1016/s0140-6736(21)02724-0
3. Mestrovic T, Robles Aguilar G, Swetschinski LR, Ikuta KS, Gray AP, Davis Weaver N, et al.. The burden of bacterial antimicrobial resistance in the WHO European region in 2019: a cross-country systematic analysis. The Lancet Public Health. 2022;7(11):e897-e913. doi: 10.1016/s2468-2667(22)00225-0
4. Naghavi M, Vollset SE, Ikuta KS, Swetschinski LR, Gray AP, Wool EE, et al.. Global burden of bacterial antimicrobial resistance 1990–2021: a systematic analysis with forecasts to 2050. The Lancet. 2024;404(10459):1199-1226. doi: 10.1016/s0140-6736(24)01867-1
5. Kumar A, Roberts D, Wood KE, Light B, Parrillo JE, Sharma S, et al.. Duration of hypotension before initiation of effective antimicrobial therapy is the critical determinant of survival in human septic shock. Critical Care Medicine. 2006;34(6):1589-1596. doi: 10.1097/01.ccm.0000217961.75225.e9
6. Paul M, Shani V, Muchtar E, Kariv G, Robenshtok E, Leibovici L. Systematic Review and Meta-Analysis of the Efficacy of Appropriate Empiric Antibiotic Therapy for Sepsis. Antimicrob Agents Chemother. 2010;54(11):4851-4863. doi: 10.1128/aac.00627-10
7. Kadri SS, Lai YL, Warner S, Strich JR, Babiker A, Ricotta EE, et al.. Inappropriate empirical antibiotic therapy for bloodstream infections based on discordant in-vitro susceptibilities: a retrospective cohort analysis of prevalence, predictors, and mortality risk in US hospitals. The Lancet Infectious Diseases. 2021;21(2):241-251. doi: 10.1016/s1473-3099(20)30477-1
8. Ohnuma T, Chihara S, Costin B, Treggiari MM, Bartz RR, Raghunathan K, et al.. Association of Appropriate Empirical Antimicrobial Therapy With In-Hospital Mortality in Patients With Bloodstream Infections in the US. JAMA Netw Open. 2023;6(1):e2249353. doi: 10.1001/jamanetworkopen.2022.49353
9. Evans L, Rhodes A, Alhazzani W, Antonelli M, Coopersmith CM, French C, et al.. Surviving sepsis campaign: international guidelines for management of sepsis and septic shock 2021. Intensive Care Med. 2021;47(11):1181-1247. doi: 10.1007/s00134-021-06506-y
10. Seymour CW, Gesten F, Prescott HC, Friedrich ME, Iwashyna TJ, Phillips GS, et al.. Time to Treatment and Mortality during Mandated Emergency Care for Sepsis. N Engl J Med. 2017;376(23):2235-2244. doi: 10.1056/nejmoa1703058
11. Gupta K, Hooton TM, Naber KG, Wullt B, Colgan R, Miller LG, et al.. International Clinical Practice Guidelines for the Treatment of Acute Uncomplicated Cystitis and Pyelonephritis in Women: A 2010 Update by the Infectious Diseases Society of America and the European Society for Microbiology and Infectious Diseases. Clinical Infectious Diseases. 2011;52(5):e103-e120. doi: 10.1093/cid/ciq257
12. Auzin A, Spits M, Tacconelli E, Rodríguez-Baño J, Hulscher M, Adang E, et al.. What is the evidence base of used aggregated antibiotic resistance percentages to change empirical antibiotic treatment? A scoping review. Clinical Microbiology and Infection. 2022;28(7):928-935. doi: 10.1016/j.cmi.2021.12.003
13. Hebert C, Ridgway J, Vekhter B, Brown EC, Weber SG, Robicsek A. Demonstration of the Weighted-Incidence Syndromic Combination Antibiogram: An Empiric Prescribing Decision Aid. Infect. Control Hosp. Epidemiol.. 2012;33(4):381-388. doi: 10.1086/664768
14. Randhawa V, Sarwar S, Walker S, Elligsen M, Palmay L, Daneman N. Weighted-incidence syndromic combination antibiograms to guide empiric treatment of critical care infections: a retrospective cohort study. Crit Care. 2014;18(3). doi: 10.1186/cc13901
15. Bielicki JA, Sharland M, Johnson AP, Henderson KL, Cromwell DA. Selecting appropriate empirical antibiotic regimens for paediatric bloodstream infections: application of a Bayesian decision model to local and pooled antimicrobial resistance surveillance data. J. Antimicrob. Chemother.. 2016;71(3):794-802. doi: 10.1093/jac/dkv397
16. Cook A, Sharland M, Yau Y, Group* P, Bielicki J. Improving empiric antibiotic prescribing in pediatric bloodstream infections: a potential application of weighted-incidence syndromic combination antibiograms (WISCA). Expert Review of Anti-infective Therapy. 2022;20(3):445-456. doi: 10.1080/14787210.2021.1967145
17. Batista CSP, Escolà-Vergé L, Navarro F, Rivera A. Beyond the Cumulative Antibiogram: A Weighted-Incidence Syndromic Combination Antibiogram to Guide Empirical Therapy of Bloodstream Infections in the Emergency Department. Infect Dis Ther. 2026;15(12):3321-3336. doi: 10.1007/s40121-026-01437-x
18. MacFadden D, Coburn B, Shah N, Robicsek A, Savage R, Elligsen M, et al.. Decision-support models for empiric antibiotic selection in Gram-negative bloodstream infections. Clinical Microbiology and Infection. 2019;25(1):108.e1-108.e7. doi: 10.1016/j.cmi.2018.03.029
19. Bielicki JA, Sharland M, Heath PT, Walker AS, Agarwal R, Turner P, et al.. Evaluation of the Coverage of 3 Antibiotic Regimens for Neonatal Sepsis in the Hospital Setting Across Asian Countries. JAMA Netw Open. 2020;3(2):e1921124. doi: 10.1001/jamanetworkopen.2019.21124
20. Williams PC, Jones M, Snelling TL, Duguid R, Moore N, Dickson B, et al.. Coverage gaps in empiric antibiotic regimens used to treat serious bacterial infections in neonates and children in Southeast Asia and the Pacific. The Lancet Regional Health - Southeast Asia. 2024;22:100291. doi: 10.1016/j.lansea.2023.100291
21. Laxminarayan R, Klugman KP. Communicating trends in resistance using a drug resistance index. BMJ Open. 2011;1(2):e000135. doi: 10.1136/bmjopen-2011-000135
22. Klein EY, Tseng KK, Pant S, Laxminarayan R. Tracking global trends in the effectiveness of antibiotic therapy using the Drug Resistance Index. BMJ Glob Health. 2019;4(2):e001315. doi: 10.1136/bmjgh-2018-001315
23. Vandenbroucke-Grauls CMJE, Kahlmeter G, Kluytmans J, Kluytmans-van den Bergh M, Monnet DL, Simonsen GS, et al.. The proposed Drug Resistance Index (DRI) is not a good measure of antibiotic effectiveness in relation to drug resistance. BMJ Glob Health. 2019;4(4):e001838. doi: 10.1136/bmjgh-2019-001838
24. Leclerc QJ, Naylor NR, Aiken AM, Coll F, Knight GM. Feasibility of informing syndrome-level empiric antibiotic recommendations using publicly available antibiotic resistance datasets. Wellcome Open Res. 2020;4:140. doi: 10.12688/wellcomeopenres.15477.2
25. Waterlow NR, Cooper BS, Robotham JV, Knight GM. Antimicrobial resistance prevalence in bloodstream infection in 29 European countries by age and sex: An observational study. PLoS Med. 2024;21(3):e1004301. doi: 10.1371/journal.pmed.1004301
26. Gagliotti C, Högberg LD, Billström H, Eckmanns T, Giske CG, Heuer OE, et al.. Staphylococcus aureus bloodstream infections: diverging trends of meticillin-resistant and meticillin-susceptible isolates, EU/EEA, 2005 to 2018. Eurosurveillance. 2021;26(46). doi: 10.2807/1560-7917.es.2021.26.46.2002094
27. Kinross P, Gagliotti C, Merk H, Plachouras D, Monnet DL, Högberg LD, et al.. Large increase in bloodstream infections with carbapenem-resistant Acinetobacter species during the first 2 years of the COVID-19 pandemic, EU/EEA, 2020 and 2021. Eurosurveillance. 2022;27(46). doi: 10.2807/1560-7917.es.2022.27.46.2200845
28. Waterlow NR, Chandler CIR, Cooper BS, Moore CE, Robotham JV, Sartorius B, et al.. Combining demographic shifts with age-based resistance prevalence to estimate future antimicrobial resistance burden in Europe and implications for targets: A modelling study. PLoS Med. 2025;22(11):e1004579. doi: 10.1371/journal.pmed.1004579
29. Ortega-Huedo R, Cuesta M, Hoefer A, Gonzalez-Zorn B. Econometric ARIMA methodology to elucidate the evolution of trends in nosocomial antimicrobial resistance rates in the European Union. International Journal of Antimicrobial Agents. 2020;55(1):105800. doi: 10.1016/j.ijantimicag.2019.09.004
30. Sergounioti A, Feretzakis G, Vrahatis A, Kalles D. Exact Forecasting and Event-Based Prediction in Annual EARS-Net Antimicrobial Resistance Series. Studies in Health Technology and Informatics. 2026. doi: 10.3233/shti260945
31. Manski CF. Partial Identification of Probability Distributions. Springer-Verlag; 2003. doi: 10.1007/b97478
32. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. The Lancet. 2007;370(9596):1453-1457. doi: 10.1016/s0140-6736(07)61602-x
33. Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al.. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) Statement. PLoS Med. 2015;12(10):e1001885. doi: 10.1371/journal.pmed.1001885
34. Leclercq R, Cantón R, Brown D, Giske C, Heisig P, MacGowan A, et al.. EUCAST expert rules in antimicrobial susceptibility testing. Clinical Microbiology and Infection. 2013;19(2):141-160. doi: 10.1111/j.1469-0691.2011.03703.x
35. Fan Y, Guerre E, Zhu D. Partial identification of functionals of the joint distribution of “potential outcomes”. Journal of Econometrics. 2017;197(1):42-59. doi: 10.1016/j.jeconom.2016.10.005
36. Kitagawa EM. Components of a Difference Between Two Rates. Journal of the American Statistical Association. 1955;50(272):1168-1194. doi: 10.1080/01621459.1955.10501299
37. Gneiting T, Raftery AE. Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association. 2007;102(477):359-378. doi: 10.1198/016214506000001437
38. Bracher J, Ray EL, Gneiting T, Reich NG. Evaluating epidemic forecasts in an interval format. PLoS Comput Biol. 2021;17(2):e1008618. doi: 10.1371/journal.pcbi.1008618
39. Bosse NI, Abbott S, Cori A, van Leeuwen E, Bracher J, Funk S. Scoring epidemiological forecasts on transformed scales. PLoS Comput Biol. 2023;19(8):e1011393. doi: 10.1371/journal.pcbi.1011393
40. Cramer EY, Ray EL, Lopez VK, Bracher J, Brennen A, Castro Rivadeneira AJ, et al.. Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. Proc. Natl. Acad. Sci. U.S.A.. 2022;119(15). doi: 10.1073/pnas.2113561119
41. Holm S. A Simple Sequentially Rejective Multiple Test Procedure. Scandinavian Journal of Statistics. 1979;6:65-70.
42. Vickers AJ, Elkin EB. Decision Curve Analysis: A Novel Method for Evaluating Prediction Models. Med Decis Making. 2006;26(6):565-574. doi: 10.1177/0272989x06295361
43. Jarlier V, Diaz Högberg L, Heuer OE, Campos J, Eckmanns T, Giske CG, et al.. Strong correlation between the rates of intrinsically antibiotic-resistant species and the rates of acquired resistance in Gram-negative species causing bacteraemia, EU/EEA, 2016. Eurosurveillance. 2019;24(33). doi: 10.2807/1560-7917.es.2019.24.33.1800538
44. Leung V, Alameri M, Almohri H, Brown KA, Daneman N, Kus JV, et al.. Exploring variability in antibiograms: a cross-sectional study. JAC-Antimicrobial Resistance. 2025;7(3). doi: 10.1093/jacamr/dlaf084
45. Pezzani MD, Tornimbene B, Pessoa-Silva C, de Kraker M, Rizzardo S, Salerno ND, et al.. Methodological quality of studies evaluating the burden of drug-resistant infections in humans due to the WHO Global Antimicrobial Resistance Surveillance System target bacteria. Clinical Microbiology and Infection. 2021;27(5):687-696. doi: 10.1016/j.cmi.2021.01.004

## Figure legends

**Figure 1.** Selection of country-years and analysis sets. EARS-Net, ECDC Surveillance Atlas release with data to 2025.

**Figure 2.** Lower bound of national coverage of third-generation cephalosporin monotherapy for the eight EARS-Net pathogens, by country and year, 2012-2025 (%). Countries ordered by mean coverage. Empty cells: country-years not included.

**Figure 3.** Median lower bound of coverage across countries by regimen and year. Shaded bands: interquartile range across countries. Dashed line: median upper bound for 3GC plus aminoglycoside.

**Figure 4.** Left: change in the lower bound of 3GC coverage between 2012-2014 and 2023-2025 by country, with 95% uncertainty intervals from 4,000 Monte Carlo draws. Right: symmetric Kitagawa decomposition of the change into pathogen-mix and within-pathogen resistance components (percentage points).

**Figure 5.** Spectrum-restricted 3GC coverage (exploratory, deviation D2) against the proportion of 3GC-resistant E. coli, by country-year. Dashed lines: 90% coverage and 10% resistance thresholds. Marker shape and colour indicate which rule flags the country-year.

**Figure 6.** Mean continuous ranked probability score by forecast horizon for the lower bound of 3GC coverage, locked temporal test (target years 2023-2025): internal countries (left) and six external countries (right). Lower values indicate better forecasts.

**Figure 7.** Decision curves for alerts that spectrum-restricted 3GC coverage will fall below 90% (exploratory, D2): probabilistic forecasts from model P, a rule based on the last observed value, and alerting for all or no country-years. Internal (left) and external (right) countries.

**Figure 8.** Identified bounds for coverage of 3GC plus aminoglycoside (shaded) and the value implied by an independence assumption (points), for all included country-years ordered by the upper bound.

## Tables

Table 1. Probability that an isolate is covered by each agent (primary analysis). R(x): proportion resistant to x reported by EARS-Net; intrinsic R: not covered (EUCAST expert rules); combinations: Frechet bounds tightened by the combined-resistance indicator where available.

| Pathogen           | 3GC                       | Aminoglycoside   | Carbapenem                               | Vancomycin         |
|:-------------------|:--------------------------|:-----------------|:-----------------------------------------|:-------------------|
| E. coli            | 1 - R(3GC)                | 1 - R(AG)        | 1 - R(carbapenem)                        | intrinsic R        |
| K. pneumoniae      | 1 - R(3GC)                | 1 - R(AG)        | 1 - R(carbapenem)                        | intrinsic R        |
| P. aeruginosa      | intrinsic R               | 1 - R(AG)        | 1 - R(carbapenem)                        | intrinsic R        |
| Acinetobacter spp. | not covered (S2: unknown) | 1 - R(AG)        | 1 - R(carbapenem)                        | intrinsic R        |
| S. aureus          | 1 - R(MRSA)               | not counted      | 1 - R(MRSA)                              | covered (S4: 0.99) |
| S. pneumoniae      | [1 - R(penicillin), 1]    | not counted      | [1 - R(penicillin), 1]                   | covered            |
| E. faecalis        | intrinsic R               | not counted      | not covered (S3: 1 - R(aminopenicillin)) | 1 - R(vancomycin)  |
| E. faecium         | intrinsic R               | not counted      | not covered                              | 1 - R(vancomycin)  |


Table 2. Lower bound (L) of national syndromic coverage, 416 included country-years, 2012-2025. IQR across country-years; pp = percentage points; spectrum-restricted = exploratory amendment D2.

| Regimen                                        | All eight pathogens: median L % (IQR)   |   Median bound width (pp) |   Country-years with width > 10 pp (%) | Spectrum-restricted: median L % (IQR)   | Spectrum-restricted L < 90% (% of country-years)   |
|:-----------------------------------------------|:----------------------------------------|--------------------------:|---------------------------------------:|:----------------------------------------|:---------------------------------------------------|
| 3GC                                            | 68.2 (53.3-76.7)                        |                       0.1 |                                    0   | 85.2 (74.2-91.5)                        | 66.1                                               |
| 3GC + aminoglycoside                           | 76.7 (64.8-83.7)                        |                       2.4 |                                    1.4 | 87.0 (75.9-94.0)                        | 56.2                                               |
| Carbapenem                                     | 83.4 (73.5-87.4)                        |                       0.1 |                                    0.7 | 94.8 (85.5-97.7)                        | 35.6                                               |
| 3GC + vancomycin                               | 83.5 (71.3-88.3)                        |                       0   |                                    0   | 89.6 (81.8-93.7)                        | 51.2                                               |
| Carbapenem + vancomycin                        | 97.6 (91.3-99.0)                        |                       0   |                                    0.7 | 97.6 (91.3-99.0)                        | 20.9                                               |
| Aminopenicillin + aminoglycoside (exploratory) | 66.6 (56.3-71.3)                        |                       4   |                                    2.2 | not defined                             | -                                                  |


Table 3. Agreement between coverage-based and single-pathogen threshold rules. Discordance = country-years flagged by exactly one rule / flagged by either; 95% CI by country-cluster bootstrap (2,000 resamples).

| Analysis                               |   discordance |   discordance_lo |   discordance_hi |   kappa |   kappa_lo |   kappa_hi |   n_country_years |   n_flagged_either |   n_discordant |   n_cov_only |   n_res_only |
|:---------------------------------------|--------------:|-----------------:|-----------------:|--------:|-----------:|-----------:|------------------:|-------------------:|---------------:|-------------:|-------------:|
| pre-registered: primary_R1_cov90_ECO10 |         0.339 |            0.211 |            0.492 |   0     |     -0     |      0     |               416 |                416 |            141 |          141 |            0 |
| pre-registered: R1_cov90_ECO20         |         0.776 |            0.64  |            0.901 |  -0     |     -0     |      0     |               416 |                416 |            323 |          323 |            0 |
| pre-registered: R1_cov90_ECOorKPN10    |         0.18  |            0.075 |            0.305 |   0     |     -0     |      0     |               416 |                416 |             75 |           75 |            0 |
| pre-registered: R1_cov80_ECO10         |         0.237 |            0.13  |            0.367 |   0.468 |      0.211 |      0.68  |               416 |                359 |             85 |           84 |            1 |
| pre-registered: R1_cov95_ECO10         |         0.339 |            0.211 |            0.492 |   0     |     -0     |      0     |               416 |                416 |            141 |          141 |            0 |
| pre-registered: R3_cov90_KPNcarb10     |         0.767 |            0.631 |            0.89  |   0.034 |      0.006 |      0.089 |               411 |                387 |            297 |          297 |            0 |
| exploratory D2: R1s_cov90_ECO10        |         0.154 |            0.083 |            0.256 |   0.753 |      0.604 |      0.86  |               416 |                298 |             46 |           23 |           23 |
| exploratory D2: R1s_cov90_ECO20        |         0.662 |            0.487 |            0.828 |   0.257 |      0.118 |      0.442 |               416 |                275 |            182 |          182 |            0 |
| exploratory D2: R1s_cov90_ECOorKPN10   |         0.204 |            0.098 |            0.331 |   0.576 |      0.353 |      0.755 |               416 |                343 |             70 |            2 |           68 |
| exploratory D2: R1s_cov80_ECO10        |         0.417 |            0.248 |            0.611 |   0.477 |      0.293 |      0.658 |               416 |                278 |            116 |            3 |          113 |
| exploratory D2: R1s_cov95_ECO10        |         0.284 |            0.174 |            0.422 |   0.28  |      0.122 |      0.423 |               416 |                384 |            109 |          109 |            0 |
| exploratory D2: R3s_cov90_KPNcarb10    |         0.43  |            0.245 |            0.623 |   0.626 |      0.434 |      0.805 |               411 |                149 |             64 |           59 |            5 |


Table 4. Forecast performance for the lower bound of 3GC coverage (R1), horizons 1-3 years pooled. Negative differences favour P. CIs by country-cluster bootstrap; Holm correction over six comparisons.

| Target                                 | Test set   | Model                                    |   n |   CRPS (pp) |   MAE (pp) |   95% PI coverage | P minus model, CRPS (95% CI)   | Holm p   |
|:---------------------------------------|:-----------|:-----------------------------------------|----:|------------:|-----------:|------------------:|:-------------------------------|:---------|
| pre-registered (all-pathogen L)        | internal   | Persistence                              | 135 |        1.34 |       1.75 |              0.99 | 0.15 (0.02 to 0.28)            | 0.069    |
| pre-registered (all-pathogen L)        | internal   | Mean of last 3 years                     | 135 |        1.77 |       2.52 |              0.98 | -0.28 (-0.57 to -0.04)         | 0.069    |
| pre-registered (all-pathogen L)        | internal   | Local linear trend                       | 135 |        2.9  |       3.95 |              0.88 | -1.42 (-2.10 to -0.80)         | 0.003    |
| pre-registered (all-pathogen L)        | internal   | Damped-trend ETS                         | 135 |        1.85 |       2.7  |              0.84 | -0.37 (-0.69 to -0.10)         | 0.028    |
| pre-registered (all-pathogen L)        | internal   | ARIMA (AICc)                             | 135 |        1.53 |       2.02 |              0.89 | -0.05 (-0.38 to 0.25)          | 0.797    |
| pre-registered (all-pathogen L)        | internal   | Gradient boosting (LightGBM)             | 135 |        2.02 |       2.8  |              0.91 | -0.54 (-0.87 to -0.24)         | 0.003    |
| pre-registered (all-pathogen L)        | internal   | Component model with partial pooling (P) | 135 |        1.49 |       2.05 |              0.98 | -                              | -        |
| pre-registered (all-pathogen L)        | external   | Persistence                              |  36 |        0.84 |       0.74 |              1    | 0.08 (-0.06 to 0.20)           | 0.771    |
| pre-registered (all-pathogen L)        | external   | Mean of last 3 years                     |  36 |        0.91 |       0.92 |              1    | 0.01 (-0.08 to 0.12)           | 1.000    |
| pre-registered (all-pathogen L)        | external   | Local linear trend                       |  36 |        1.29 |       1.59 |              1    | -0.37 (-0.53 to -0.22)         | 0.003    |
| pre-registered (all-pathogen L)        | external   | Damped-trend ETS                         |  36 |        0.74 |       1.03 |              0.97 | 0.18 (0.02 to 0.32)            | 0.092    |
| pre-registered (all-pathogen L)        | external   | ARIMA (AICc)                             |  36 |        0.61 |       0.76 |              1    | 0.31 (0.07 to 0.52)            | 0.060    |
| pre-registered (all-pathogen L)        | external   | Gradient boosting (LightGBM)             |  36 |        1.11 |       1.51 |              1    | -0.19 (-0.81 to 0.30)          | 1.000    |
| pre-registered (all-pathogen L)        | external   | Component model with partial pooling (P) |  36 |        0.92 |       1.1  |              1    | -                              | -        |
| exploratory D2 (spectrum-restricted L) | internal   | Persistence                              | 135 |        1.36 |       1.87 |              0.93 | -0.02 (-0.13 to 0.07)          | 0.672    |
| exploratory D2 (spectrum-restricted L) | internal   | Mean of last 3 years                     | 135 |        1.46 |       2.08 |              0.94 | -0.13 (-0.26 to -0.00)         | 0.144    |
| exploratory D2 (spectrum-restricted L) | internal   | Local linear trend                       | 135 |        1.97 |       2.69 |              0.91 | -0.64 (-1.20 to -0.19)         | 0.003    |
| exploratory D2 (spectrum-restricted L) | internal   | Damped-trend ETS                         | 135 |        1.57 |       2.02 |              0.68 | -0.23 (-0.52 to 0.03)          | 0.182    |
| exploratory D2 (spectrum-restricted L) | internal   | ARIMA (AICc)                             | 135 |        1.53 |       2    |              0.77 | -0.19 (-0.42 to -0.01)         | 0.112    |
| exploratory D2 (spectrum-restricted L) | internal   | Gradient boosting (LightGBM)             | 135 |        1.89 |       2.3  |              0.88 | -0.55 (-0.84 to -0.30)         | 0.003    |
| exploratory D2 (spectrum-restricted L) | internal   | Component model with partial pooling (P) | 135 |        1.33 |       1.76 |              0.98 | -                              | -        |
| exploratory D2 (spectrum-restricted L) | external   | Persistence                              |  36 |        0.83 |       0.98 |              0.92 | -0.01 (-0.16 to 0.16)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Mean of last 3 years                     |  36 |        0.8  |       1.03 |              1    | 0.01 (-0.08 to 0.12)           | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Local linear trend                       |  36 |        0.88 |       1.14 |              1    | -0.07 (-0.37 to 0.23)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Damped-trend ETS                         |  36 |        0.69 |       0.9  |              0.86 | 0.12 (-0.12 to 0.37)           | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | ARIMA (AICc)                             |  36 |        0.82 |       1.14 |              0.83 | -0.00 (-0.17 to 0.20)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Gradient boosting (LightGBM)             |  36 |        1.02 |       1.43 |              1    | -0.21 (-0.58 to 0.09)          | 1.000    |
| exploratory D2 (spectrum-restricted L) | external   | Component model with partial pooling (P) |  36 |        0.81 |       0.84 |              1    | -                              | -        |


Table 5. Sensitivity analyses: change in coverage lower bound versus primary analysis (percentage points); share_outside_bounds (%) only for S8.

| variant                   | regimen   |   median_diff_L_pp |   max_abs_diff_L_pp |   share_outside_bounds | note                                                                           |
|:--------------------------|:----------|-------------------:|--------------------:|-----------------------:|:-------------------------------------------------------------------------------|
| S1_I_as_R                 | R1        |             -18.71 |               32.69 |                  nan   | implementation error (MRSA/HLG treated as missing); superseded by S1 corrected |
| S1_I_as_R                 | R2        |             -18.41 |               32.32 |                  nan   | implementation error (MRSA/HLG treated as missing); superseded by S1 corrected |
| S1_I_as_R                 | R3        |             -19.9  |               33.44 |                  nan   | implementation error (MRSA/HLG treated as missing); superseded by S1 corrected |
| S2_ACI_3GC_unknown        | R1        |               0    |                0    |                  nan   | nan                                                                            |
| S2_ACI_3GC_unknown        | R2        |               0    |                0    |                  nan   | nan                                                                            |
| S2_ACI_3GC_unknown        | R3        |               0    |                0    |                  nan   | nan                                                                            |
| S3_EFA_carb               | R1        |               0    |                0    |                  nan   | nan                                                                            |
| S3_EFA_carb               | R2        |               0    |                0    |                  nan   | nan                                                                            |
| S3_EFA_carb               | R3        |               6.77 |               14.06 |                  nan   | nan                                                                            |
| S4_SAU_van099             | R1        |               0    |                0    |                  nan   | nan                                                                            |
| S4_SAU_van099             | R2        |               0    |                0    |                  nan   | nan                                                                            |
| S4_SAU_van099             | R3        |               0    |                0    |                  nan   | nan                                                                            |
| S5_fixed_mix              | R1        |              -0.21 |                9.83 |                  nan   | nan                                                                            |
| S5_fixed_mix              | R2        |              -0.18 |                8.92 |                  nan   | nan                                                                            |
| S5_fixed_mix              | R3        |              -0.23 |               10.49 |                  nan   | nan                                                                            |
| S8_independence           | R1        |               0    |                0    |                    0   | nan                                                                            |
| S8_independence           | R2        |               5.1  |               10.83 |                   95.4 | nan                                                                            |
| S8_independence           | R3        |               0    |                0    |                    0   | nan                                                                            |
| S1_I_as_R (corrected, D1) | R1        |              -0.74 |                5.42 |                  nan   | nan                                                                            |
| S1_I_as_R (corrected, D1) | R2        |              -0.57 |                3.91 |                  nan   | nan                                                                            |
| S1_I_as_R (corrected, D1) | R3        |              -1.17 |               11.35 |                  nan   | nan                                                                            |

