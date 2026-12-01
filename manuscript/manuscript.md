# Bounding empiric antibiotic coverage of bloodstream infection pathogens from national surveillance data in 31 European countries, 2012-2025

Running title: Bounded empiric antibiotic coverage in Europe

Authors: [AUTHOR NAMES]; Affiliations: [AFFILIATIONS]; Corresponding author: [NAME, EMAIL]

## Abstract

**Background:** Empiric antibiotic choices for bloodstream infection are made before the pathogen is known, and national guidance usually reads resistance one pathogen at a time. Published surveillance reports only marginal resistance proportions, so the coverage of combination regimens is not identified from these data, and assuming independence between resistances can mislead.

**Methods:** We used European Antimicrobial Resistance Surveillance Network data (ECDC Surveillance Atlas release with data to 2025) for eight pathogens in {{n_cy}} country-years from {{n_countries}} countries, 2012-2025. For five pre-specified regimens we estimated the share of invasive isolates that at least one regimen agent would cover, with sharp bounds where joint resistance is unobserved, tightened by published combined-resistance indicators. Pre-registered analyses compared coverage-based and single-pathogen threshold rules and evaluated forecasts on a locked 2023-2025 test period and six held-out countries.

**Results:** Median lower-bound coverage was {{A1.R1.median}}% (interquartile range {{A1.R1.q1}}-{{A1.R1.q3}}%) for third-generation cephalosporin monotherapy and {{A1.R5.median}}% for carbapenem plus vancomycin. Bounds were narrow (median width {{A1.R2.width_median}} percentage points for cephalosporin plus aminoglycoside), but an independence assumption placed coverage of that combination above the data-implied upper bound in {{S8.R2.share_outside}}% of country-years. Cephalosporin coverage fell in {{A2.decline}} of {{A2.n}} countries and rose in {{A2.rise}}; shifts in pathogen mix outweighed within-pathogen resistance change in {{A3.mix_dominant}} of {{A3.n}} countries. The pre-registered rule comparison was uninformative because intrinsic resistance kept all-pathogen cephalosporin coverage below 90% everywhere. In an exploratory analysis restricted to the regimen's intended spectrum, coverage- and Escherichia coli-based rules agreed moderately well (kappa {{A4s.kappa}}) but disagreed in {{A4s.discordance}}% of flagged country-years. A partially pooled forecasting model was not more accurate than persistence or ARIMA forecasts.

**Conclusions:** Aggregate surveillance can support regimen-level coverage estimates if unobserved joint resistance is bounded rather than assumed away; independence-based estimates overstate combination coverage. Coverage changes are driven by pathogen mix as much as by resistance, which single-pathogen thresholds cannot show. Estimates are restricted to eight surveillance pathogens and invasive isolates from participating laboratories.

**Keywords:** antimicrobial resistance; bloodstream infection; empiric antibiotic therapy; syndromic antibiogram; surveillance; partial identification; EARS-Net; forecasting

## 1 Introduction

Bloodstream infections caused by resistant bacteria account for a large share of the burden of antimicrobial resistance in Europe and worldwide [@cassini2019; @murray2022; @mestrovic2022], and that burden is projected to grow [@naghavi2024]. Treatment usually starts before culture results are available. Empiric therapy that turns out to be inactive against the causative organism is associated with higher mortality in sepsis and bloodstream infection [@kumar2006; @paul2010; @kadri2021; @ohnuma2023], and sepsis guidelines recommend prompt broad empiric treatment chosen with local resistance in mind [@evans2021; @seymour2017].

National and regional prescribing guidance typically translates surveillance into empiric recommendations through single-pathogen resistance thresholds, for example avoiding an agent when resistance in the dominant pathogen exceeds 10% or 20% [@gupta2011; @auzin2022]. Such rules ignore the mix of pathogens that cause the syndrome and the intrinsic resistance of some of them. Weighted-incidence syndromic combination antibiograms (WISCA) address this by weighting the probability that a regimen covers each pathogen by how often that pathogen causes the syndrome [@hebert2012; @randhawa2014]. WISCA has been applied to hospital and network data for paediatric and adult bloodstream infection [@bielicki2016; @cook2022; @batista2026], alongside other decision-support models for empiric therapy [@macfadden2019] and, with literature-derived inputs, to neonatal and paediatric sepsis regimens across Asian countries [@bielicki2020; @williams2024]. Composite national indices such as the Drug Resistance Index aggregate resistance across drugs weighted by consumption [@laxminarayan2011; @klein2019], but have been criticised as poor measures of treatment effectiveness [@vandenbroucke2019].

Two gaps limit the use of routinely published national surveillance for empiric therapy decisions. First, these data report resistance to each antibiotic class separately. For a combination regimen, coverage depends on how often isolates are resistant to both agents, which is not observed. Leclerc and colleagues showed that a national composite resistance index for infection syndromes can be built from open surveillance datasets, including the ECDC Surveillance Atlas [@leclerc2020], but that work assumed susceptibility where data were missing and did not address unobserved joint resistance. Second, it is unknown how coverage has evolved over time, how far changes reflect shifts in pathogen mix rather than resistance, whether coverage-based rules agree with the single-pathogen rules used in practice, and whether coverage loss can be anticipated. Existing analyses of European surveillance describe single pathogen-drug trends [@waterlow2024; @gagliotti2021; @kinross2022] or project resistance burden [@waterlow2025], and forecasting studies target single-drug resistance percentages [@ortegahuedo2020; @sergounioti2026].

We therefore estimated national syndromic coverage of five empiric regimens for bloodstream infection in European countries from 2012 to 2025, using partial identification [@manski2003] instead of an independence assumption. We pre-registered four questions: the level and identification bounds of coverage (Sections 3.1-3.2, Table 2, Figures 2-3, Figure 8); the change in coverage and its decomposition into pathogen mix and resistance (Section 3.3, Figure 4); the agreement between coverage-based and single-pathogen threshold rules (Section 3.4, Table 3, Figure 5); and whether coverage can be forecast with calibrated uncertainty and used for early warning (Section 3.5, Table 4, Figures 6-7).

## 2 Materials and methods

### 2.1 Design, data and reporting

This was a retrospective observational study of routinely collected, aggregated surveillance data, reported following STROBE and RECORD [@vonelm2007; @benchimol2015] (Supplementary Table S1). The study protocol, analyses, splits, models, hyperparameter budgets, statistical tests and failure criteria were registered in a time-stamped repository commit before any coverage value or forecast was computed (Supplementary Material 1). Two deviations made after the first analysis run are described in Section 2.8 and labelled throughout.

Data came from the European Antimicrobial Resistance Surveillance Network (EARS-Net), coordinated by the European Centre for Disease Prevention and Control (ECDC), through the ECDC Surveillance Atlas of Infectious Diseases export service (release dataset "2025.AMR.YEARLY.SDW9", pinned by identifier and checksum). EARS-Net collects antimicrobial susceptibility results of invasive isolates (blood and cerebrospinal fluid) from participating laboratories, with one isolate per patient, pathogen and year. For each country, year and pathogen-antibiotic group the Atlas reports the number of isolates tested and the numbers resistant (R), susceptible with increased exposure (I) and susceptible (S). Eight pathogens are included: Escherichia coli, Klebsiella pneumoniae, Pseudomonas aeruginosa, Acinetobacter species, Staphylococcus aureus, Streptococcus pneumoniae, Enterococcus faecalis and Enterococcus faecium. We used years 2012-2025, the first year with all eight pathogens reported. A country-year was included when E. coli, K. pneumoniae and S. aureus each had at least one tested isolate and at least six of the eight pathogens were reported (Figure 1). Of {{n_cy_all}} country-years, {{n_cy}} were included, representing {{n_isolates_total}} isolates.

### 2.2 Estimand

For country c, year t and regimen r, syndromic coverage is

C(c,t,r) = sum over pathogens k of w(c,t,k) q(c,t,k,r),

where w is the share of pathogen k among invasive isolates of the eight pathogens (estimated from the largest tested count reported for that pathogen) and q is the probability that an isolate of pathogen k is not resistant to at least one regimen agent considered clinically adequate for it. Isolates reported as S or I were counted as covered. The five regimens were a third-generation cephalosporin (3GC, cefotaxime or ceftriaxone; R1), 3GC plus an aminoglycoside (R2), a carbapenem (R3), 3GC plus vancomycin (R4) and a carbapenem plus vancomycin (R5); aminopenicillin plus aminoglycoside (R6) was exploratory. Piperacillin-tazobactam could not be analysed because EARS-Net does not report it for Enterobacterales.

Pathogen-agent rules followed EUCAST expert rules on intrinsic resistance [@leclercq2013] (Table 1). P. aeruginosa, Acinetobacter species and enterococci were counted as not covered by 3GC; enterococci as not covered by carbapenems; aminoglycosides were counted only for Gram-negative pathogens because aminoglycoside monotherapy is not adequate for Gram-positive bacteraemia. Meticillin-susceptible S. aureus was counted as covered by 3GC and carbapenems. For S. pneumoniae, where only penicillin results are reported, 3GC and carbapenem coverage was bounded between the penicillin-susceptible proportion and 1.

### 2.3 Partial identification of combination coverage

For a combination of agents A and B with resistance proportions a and b, the proportion resistant to both is not reported. Without further assumptions it lies in [max(0, a + b - 1), min(a, b)] (Frechet bounds) [@manski2003; @fan2017]. For E. coli and K. pneumoniae, EARS-Net also reports the proportion resistant to a 3GC, a fluoroquinolone and an aminoglycoside together; because such isolates are resistant to both the 3GC and the aminoglycoside, this proportion raises the lower limit of joint resistance. Coverage bounds L (lower) and U (upper) follow. L is the coverage guaranteed by the data and was used for decisions; U - L is the width of the identified set. As a pre-registered reference (S8) we also computed coverage under independence, in which joint resistance equals a times b.

### 2.4 Uncertainty

Sampling uncertainty was propagated by Monte Carlo simulation with 4,000 draws per country-year: each resistance proportion from a Jeffreys beta posterior and pathogen shares from a Dirichlet posterior. Point estimates are posterior medians of L and U; 95% uncertainty intervals (UI) span the 2.5th percentile of L and the 97.5th percentile of U. Countries are the unit of summary; European summaries are unweighted medians across countries.

### 2.5 Change and decomposition

For each country and regimen, the change in L between the means of 2012-2014 and 2023-2025 was estimated with Monte Carlo 95% UIs (countries with at least two years in each window). The change in R1 coverage was decomposed into a pathogen-mix component and a within-pathogen resistance component with the symmetric Kitagawa decomposition [@kitagawa1955].

### 2.6 Agreement between decision rules

Each country-year was flagged by a coverage rule (L for R1 below 90%) and by a single-pathogen rule (3GC-resistant E. coli above 10%) [@auzin2022]. The primary statistic was the discordance proportion: country-years flagged by exactly one rule among those flagged by either. The pre-registered hypothesis was that discordance would be at least 20%. We also report Cohen's kappa, secondary thresholds (80% and 95% coverage; 20% resistance; E. coli or K. pneumoniae above 10%) and the analogous comparison for carbapenem coverage versus carbapenem-resistant K. pneumoniae. Confidence intervals came from a country-cluster bootstrap (2,000 resamples).

### 2.7 Forecasting and early warning

The forecast target was L for R1 (primary), R2 and R3, one to three years after a forecast origin T, using data up to year T only. Because year-T data are published around November of year T + 1, a one-year horizon is effectively a nowcast. Six countries ({{external_list}}) were drawn at random with a fixed seed before modelling and excluded from development. Development used the remaining countries with origins 2016-2019 and target years up to 2022. Hyperparameters were tuned on development data only, and then frozen. The locked test used origins 2022-2024 and target years 2023-2025, in internal and external countries.

Six baselines were compared: persistence (B1), the mean of the last three years (B2), a local linear trend (B3), damped-trend exponential smoothing (B4), ARIMA chosen by corrected AIC (B5) and pooled gradient boosting with quantile outputs (B6). The proposed model (P) forecasts every component of the estimand, each pathogen-drug resistance proportion on the logit scale and the pathogen mix as log-ratios, as a damped local trend whose drift is shrunk towards the mean drift of internal countries (empirical-Bayes partial pooling), with binomial measurement error; component draws are recombined through the estimand, so forecasts respect the identification bounds. B6 and P each had a tuning budget of 30 configurations. Six ablations removed one element of P at a time (Table 4 note). Forecasts were scored with the continuous ranked probability score (CRPS) [@gneiting2007; @bracher2021; @bosse2023; @cramer2022], with the mean absolute error of the median and the coverage of 95% prediction intervals as secondary metrics. Differences in mean CRPS between P and each baseline were tested with a country-cluster bootstrap and Holm correction [@holm1979]. The pre-registered success criterion was that P beat the best development baseline on the internal test (Holm-adjusted p < 0.05) and was not worse on external countries. For early warning, the predicted probability that L would fall below 90% was evaluated with the Brier score, the area under the receiver operating characteristic curve (AUROC), calibration and decision curves [@vickers2006].

### 2.8 Deviations from the pre-registration

After the first analysis run, two deviations were made and documented before being computed. D1 corrected an implementation error in sensitivity analysis S1 (counting I as not covered): MRSA and high-level gentamicin results are reported as R only, and the code had treated them as missing. D2 was an exploratory amendment prompted by a result: because P. aeruginosa, Acinetobacter species and enterococci are intrinsically resistant to 3GC, all-pathogen 3GC coverage was below 90% in every country-year, which made the pre-registered rule comparison and early-warning analysis uninformative. We therefore defined spectrum-restricted coverage, renormalising pathogen weights over the regimen's intended spectrum (R1: E. coli, K. pneumoniae, S. aureus, S. pneumoniae; R2 and R3: these plus P. aeruginosa and Acinetobacter species; R4: R1 spectrum plus enterococci; R5: all eight), and repeated the agreement, forecasting and early-warning analyses with all hyperparameters frozen. D3, also exploratory, related the pathogen-mix component of coverage change to changes in reported isolates per 100,000 population (World Bank population) and in the enterococcal share. The locked test data were accessed {{n_test_access}} times in total (one pre-registered run and one exploratory run), both logged.

### 2.9 Sensitivity analyses and software

Pre-registered sensitivity analyses (Table 5) counted I as not covered (S1, corrected per D1), treated Acinetobacter 3GC coverage as unknown (S2), allowed carbapenem coverage of aminopenicillin-susceptible E. faecalis (S3), reduced assumed vancomycin coverage of S. aureus to 99% (S4), fixed pathogen weights at each country's average (S5), excluded country-years with incomplete pathogen mix (S6) or fewer than 100 isolates (S7), and computed the independence reference (S8). Analyses used Python with NumPy, pandas, statsmodels and LightGBM; code, configuration hashes, run logs, the test-access log and all result files are openly available (see Data availability). All tables, figures and numbers in this article were generated by scripts from the result files.

## 3 Results

### 3.1 Coverage of empiric regimens

The first question was how much of invasive infection by the eight surveillance pathogens each regimen covers. Coverage differed widely between regimens and countries (Table 2, Figure 2). The median lower bound was {{A1.R1.median}}% for 3GC monotherapy (interquartile range [IQR] {{A1.R1.q1}}-{{A1.R1.q3}}%; range {{A1.R1.min}}-{{A1.R1.max}}%), {{A1.R2.median}}% for 3GC plus aminoglycoside, {{A1.R3.median}}% for a carbapenem, {{A1.R4.median}}% for 3GC plus vancomycin and {{A1.R5.median}}% for a carbapenem plus vancomycin. Across countries, median 3GC coverage was {{EU.R1.2012}}% in 2012 and {{EU.R1.2025}}% in 2025 (Figure 3). All {{A1.R1.below90_n}} country-years had all-pathogen 3GC coverage below 90%, because pathogens intrinsically resistant to 3GC made up more than a tenth of isolates everywhere.

### 3.2 How informative are aggregate data for combinations?

The second question was whether combination coverage can be estimated from marginal resistance data without an independence assumption. The identified sets were narrow for most country-years: the median width was {{A1.R2.width_median}} percentage points for 3GC plus aminoglycoside, and only {{A1.R2.width_gt10}}% of country-years had widths above 10 points (Table 2). Independence gave coverage of this combination that lay above the upper bound of the identified set in {{S8.R2.share_outside}}% of country-years, by a median of {{S8.R2.median_diff}} percentage points (maximum {{S8.R2.max_diff}}; Figure 8). Data on combined resistance therefore contradict independence: resistance to cephalosporins and aminoglycosides co-occurs more often than independence implies, and estimates that assume it overstate the coverage of the combination.

### 3.3 Change in coverage and its sources

The third question was how coverage changed and why. Between 2012-2014 and 2023-2025, 3GC coverage fell in {{A2.decline}} of {{A2.n}} countries and rose in {{A2.rise}} (95% UI excluding zero), with a median change of {{A2.median}} percentage points (range {{A2.min}} in {{A2.min_country}} to {{A2.max}} in {{A2.max_country}}; Figure 4). In the decomposition, the median absolute contribution was {{A3.mix_abs_median}} percentage points for pathogen mix and {{A3.res_abs_median}} for within-pathogen resistance; mix changes were the larger component in {{A3.mix_dominant}} of {{A3.n}} countries. Holding pathogen weights fixed at each country's average changed 3GC coverage by a median of {{S5.R1.median_diff}} percentage points but by up to {{S5.R1.max_diff}} points in individual country-years (Table 5, S5). In an exploratory check (deviation D3), reported isolates per 100,000 population rose in {{D3.share_increase}}% of countries (median {{D3.fold}}-fold), but the mix component was only weakly correlated with this change in ascertainment (Spearman rho {{D3.rho_asc}}, p = {{D3.p_asc}}, n = {{D3.n}}); it was more strongly correlated with the change in the enterococcal share of isolates (rho {{D3.rho_ent}}, p = {{D3.p_ent}}).

### 3.4 Agreement with single-pathogen threshold rules

The fourth question asked whether coverage-based and E. coli-based rules flag the same country-years. As pre-registered, discordance was {{H1.disc}}% (95% CI {{H1.lo}}-{{H1.hi}}%), which formally meets the hypothesis threshold of 20%. The result is degenerate, however: the coverage rule flagged all {{H1.n_either}} country-years (kappa {{H1.kappa}}), so the discordance reflects only how often E. coli resistance was at or below 10%, not a disagreement about which countries need different empiric treatment (Table 3; Supplementary Figure S1). We do not interpret it as support for the hypothesis.

In the exploratory spectrum-restricted analysis (D2), 3GC coverage was below 90% in {{A1s.R1.below90}}% of country-years. The coverage rule and the E. coli rule agreed moderately well (kappa {{A4s.kappa}}, 95% CI {{A4s.kappa_lo}}-{{A4s.kappa_hi}}), with discordance of {{A4s.discordance}}% (95% CI {{A4s.discordance_lo}}-{{A4s.discordance_hi}}%) among {{A4s.n_flagged_either}} flagged country-years. Discordant country-years split evenly: {{A4s.n_cov_only}} were flagged by coverage only, of which {{A4s.covonly_kpn_or_mrsa_gt20}} had 3GC-resistant K. pneumoniae or MRSA above 20% while E. coli resistance was at or below 10%, and {{A4s.n_res_only}} by the E. coli rule only, where E. coli resistance just exceeded 10% but coverage remained at or above 90% (Figure 5). For carbapenems, agreement with a K. pneumoniae carbapenem-resistance rule was lower (kappa {{A4s.R3.kappa}}).

### 3.5 Forecasting and early warning

The fifth question was whether coverage can be forecast. In development data, P had the lowest CRPS ({{DEV.P.crps}} percentage points) ahead of ARIMA ({{DEV.B5.crps}}). On the locked internal test ({{A5.internal.n}} country-origin-horizon cases), P did not differ from ARIMA (CRPS difference {{A5.internal.B5.diff}}, 95% CI {{A5.internal.B5.lo}} to {{A5.internal.B5.hi}}; Holm p = {{A5.internal.B5.pholm}}) and was slightly worse than persistence (difference {{A5.internal.B1.diff}}, 95% CI {{A5.internal.B1.lo}} to {{A5.internal.B1.hi}}). P was more accurate than the local linear trend (difference {{A5.internal.B3.diff}}) and gradient boosting (difference {{A5.internal.B6.diff}}) (Table 4, Figure 6). In external countries P was less accurate than ARIMA (difference {{A5.external.B5.diff}}, 95% CI {{A5.external.B5.lo}} to {{A5.external.B5.hi}}). The pre-registered success criterion was therefore not met. Among the ablations, removing damping or pooling worsened P slightly on the internal test, whereas forecasting the coverage series directly was slightly better (difference {{ABL.P_direct}}, 95% CI {{ABL.P_direct.lo}} to {{ABL.P_direct.hi}}), indicating that component-wise recomposition did not add accuracy.

For spectrum-restricted 3GC coverage (exploratory, D2), forecasts from P separated country-years above and below 90% well (internal AUROC {{A6s.internal.auroc}}, Brier score {{A6s.internal.brier}}; external AUROC {{A6s.external.auroc}}, Brier {{A6s.external.brier}}), and gave higher net benefit than alerting on the last observed value at all thresholds examined (net benefit at a 20% threshold {{A6s.internal.nb02}} versus {{A6s.internal.pers_nb02}} internally; Figure 7). The calibration slope above 1 internally ({{A6s.internal.cal_slope}}) indicates under-confident probabilities. Because the last-value comparator was deterministic and probabilistic persistence had similar CRPS, this result shows that probabilistic coverage forecasts are usable for alerting, not that P is superior.

### 3.6 Sensitivity analyses

Results were stable to the pre-registered assumptions (Table 5). Counting I results as not covered lowered 3GC coverage by a median of {{S1c.R1.median_diff}} percentage points after the correction in D1. Treating Acinetobacter coverage as unknown did not change lower bounds. Allowing carbapenem coverage of ampicillin-susceptible E. faecalis raised carbapenem coverage by a median of {{S3.R3.median_diff}} percentage points. Excluding country-years with incomplete pathogen mix or fewer than 100 isolates left the pre-registered discordance essentially unchanged ({{S6_complete_mix.disc}}% and {{S7_ge100_isolates.disc}}%).

## 4 Discussion

We estimated how much of invasive infection by eight major pathogens common empiric regimens would cover in 31 European countries over 14 years. Three findings stand out. Marginal surveillance data identify combination coverage within narrow bounds once published combined-resistance indicators are used, and an independence assumption overstates combination coverage beyond what the data allow in {{S8.R2.share_outside}}% of country-years. Changes in coverage over the past decade were driven at least as much by shifts in which pathogens cause invasive infection as by resistance within pathogens. And neither of our pre-registered decision analyses produced the clean result we anticipated: all-pathogen 3GC coverage is below 90% everywhere for structural reasons, and a component-wise forecasting model did not beat persistence or ARIMA.

The independence result matters for anyone building syndromic indices from published aggregates. Hospital WISCA studies use isolate-level data in which joint resistance is observed directly [@hebert2012; @randhawa2014; @bielicki2016; @batista2026]. National indices built from aggregate data, such as the composite index of Leclerc and colleagues [@leclerc2020] and use-weighted indices [@laxminarayan2011; @klein2019], have to make some assumption about joint resistance or about missing data. Our bounds show that, for cephalosporin-aminoglycoside combinations, the conventional simplification is not merely uncertain but contradicted by the published combined-resistance indicator. Reporting bounds costs little: for most country-years the identified interval was narrower than 3 percentage points.

The decomposition result reframes how coverage trends should be read. Single-pathogen trend reports [@gagliotti2021; @kinross2022; @waterlow2024] describe resistance within species, but empiric coverage also depends on the share of infections caused by species with intrinsic resistance, such as enterococci and P. aeruginosa. Earlier work showed that intrinsic and acquired resistance contribute differently to the burden of resistant infections in Europe [@jarlier2019]. In {{A3.mix_dominant}} of {{A3.n}} countries the mix component was larger, so a stable E. coli resistance percentage does not imply stable empiric coverage. Part of the mix signal may reflect changes in laboratory participation or blood-culturing practice rather than epidemiology, which surveillance aggregates cannot separate; in our exploratory check the mix component tracked the rising enterococcal share more closely than the overall growth in reported isolates, which argues against a pure ascertainment artefact but cannot exclude selective changes in which infections are cultured.

The rule-agreement analysis illustrates how a pre-registered estimand can fail. Applied to all eight pathogens, a 90% coverage threshold for 3GC monotherapy is unattainable because of intrinsic resistance, so the coverage rule flags every country and the formally positive test of our hypothesis carries no information. Clinicians do not expect a cephalosporin alone to treat enterococcal or pseudomonal bacteraemia, and spectrum-restricted coverage corresponds better to the question guideline committees ask. In that exploratory analysis the E. coli threshold rule agreed reasonably with coverage (kappa {{A4s.kappa}}), consistent with E. coli being the dominant pathogen, but disagreed for about one in seven flagged country-years, mostly where K. pneumoniae or MRSA resistance was high. Resistance thresholds for empiric therapy are themselves heterogeneous and weakly justified [@auzin2022], and coverage provides a single scale on which regimens and countries can be compared.

The forecasting results agree with experience in epidemic forecasting, where simple baselines are hard to beat at short horizons [@cramer2022]. Annual national resistance proportions change slowly, so persistence already captures most of the predictable signal, and the component structure of P did not help. Gradient boosting and linear trends were clearly worse, which argues against extrapolating short-term trends in surveillance data. Probabilistic forecasts were nevertheless useful for flagging country-years below 90% spectrum coverage, mainly because coverage is persistent.

These findings have practical implications. Agencies that publish surveillance summaries could add regimen-level coverage with identification bounds, using indicators they already release. Guideline groups, which currently rely on heterogeneous resistance thresholds [@auzin2022], could compare candidate regimens on a common coverage scale and should not rely on independence-based combination estimates. Our open code reproduces all estimates from the public Atlas export.

The study has limitations. Coverage refers to the eight EARS-Net pathogens, not to all causes of bloodstream infection; Enterobacter species, Proteus species, streptococci other than S. pneumoniae, coagulase-negative staphylococci and anaerobes are absent, so absolute coverage of real infections may be higher or lower. National estimates also hide variation between facilities and regions within a country, which can be substantial [@leung2025]. Pathogen weights come from isolates reported by participating laboratories, which may over-represent hospital-onset and severe infection and differ in coverage across countries [@pezzani2021]. EARS-Net does not distinguish community from hospital onset in the Atlas export, and regimens appropriate for one setting are not appropriate for the other. Breakpoint versions and the 2019 redefinition of the I category cannot be traced by country-year; sensitivity analysis S1 suggests a small effect. Piperacillin-tazobactam, a common empiric agent, could not be studied. S. pneumoniae coverage relied on penicillin results with bounds. Coverage of combinations was bounded, not point-identified, and the independence finding concerns 3GC-aminoglycoside combinations, where a combined-resistance indicator exists. The spectrum-restricted analyses were defined after seeing results and are exploratory, and the locked test data were evaluated twice. The study is descriptive and predictive; it makes no causal claim about drivers of coverage.

Future work could apply the same bounds to isolate-level surveillance where joint resistance is observed [@bielicki2016; @batista2026], to validate the identified sets directly, and extend coverage to syndromes defined by onset setting once surveillance distinguishes them.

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

[[REFERENCES]]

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

[[TABLES]]
