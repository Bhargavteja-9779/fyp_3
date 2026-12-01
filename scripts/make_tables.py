#!/usr/bin/env python3
"""Tables (tables/*.md, *.csv) and results/numbers.json (manuscript placeholders) from results files only."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
R1D, R2D = ROOT / "results" / "release", ROOT / "results" / "release2"
TAB = ROOT / "tables"; TAB.mkdir(exist_ok=True)
S1 = json.loads((ROOT / "results" / "statistics.json").read_text())
S2 = json.loads((R2D / "statistics.json").read_text())
REG = {"R1": "3GC", "R2": "3GC + aminoglycoside", "R3": "Carbapenem", "R4": "3GC + vancomycin",
       "R5": "Carbapenem + vancomycin", "R6": "Aminopenicillin + aminoglycoside (exploratory)"}
MOD = {"B1": "Persistence", "B2": "Mean of last 3 years", "B3": "Local linear trend", "B4": "Damped-trend ETS",
       "B5": "ARIMA (AICc)", "B6": "Gradient boosting (LightGBM)", "P": "Component model with partial pooling (P)"}
N = {}


def f1(x):
    return f"{x:.1f}"


def pct(x):
    return f"{100 * x:.1f}"


def put(k, v):
    N[k] = v
    return v


def write(df, name, caption):
    df.to_csv(TAB / f"{name}.csv", index=False)
    (TAB / f"{name}.md").write_text(f"{caption}\n\n" + df.to_markdown(index=False) + "\n")


def main():
    obs = pd.read_csv(R1D / "A1_coverage_country_year.csv")
    sp = pd.read_csv(R2D / "A1s_spectrum_coverage.csv")
    inc = pd.read_csv(R1D / "inclusion.csv")
    put("n_cy_all", str(len(inc))); put("n_cy", str(int(inc.included.sum())))
    put("n_cy_excluded", str(int((~inc.included).sum())))
    put("n_countries", str(obs.country.nunique()))
    put("n_isolates_total", f"{int(inc[inc.included].total_isolates.sum()):,}")
    # Table 2 coverage summary
    rows = []
    for r in REG:
        a = obs[obs.regimen == r]; b = sp[sp.regimen == r]
        rows.append({"Regimen": REG[r],
                     "All eight pathogens: median L % (IQR)": f"{pct(a.L.median())} ({pct(a.L.quantile(.25))}-{pct(a.L.quantile(.75))})",
                     "Median bound width (pp)": pct(a.width.median()),
                     "Country-years with width > 10 pp (%)": pct((a.width > 0.10).mean()),
                     "Spectrum-restricted: median L % (IQR)": f"{pct(b.L.median())} ({pct(b.L.quantile(.25))}-{pct(b.L.quantile(.75))})" if r != "R6" else "not defined",
                     "Spectrum-restricted L < 90% (% of country-years)": pct((b.L < .9).mean()) if r != "R6" else "-"})
        put(f"A1.{r}.median", pct(a.L.median())); put(f"A1.{r}.q1", pct(a.L.quantile(.25))); put(f"A1.{r}.q3", pct(a.L.quantile(.75)))
        put(f"A1.{r}.min", pct(a.L.min())); put(f"A1.{r}.max", pct(a.L.max()))
        put(f"A1.{r}.width_median", pct(a.width.median())); put(f"A1.{r}.width_gt10", pct((a.width > .1).mean()))
        put(f"A1s.{r}.median", pct(b.L.median())); put(f"A1s.{r}.below90", pct((b.L < .9).mean()))
    put("A1.R1.below90_n", str(int((obs[obs.regimen == "R1"].L < .9).sum())))
    write(pd.DataFrame(rows), "Table2_coverage_summary",
          "Table 2. Lower bound (L) of national syndromic coverage, 416 included country-years, 2012-2025. IQR across country-years; pp = percentage points; spectrum-restricted = exploratory amendment D2.")
    eu = pd.read_csv(R1D / "A1_eu_median_by_year.csv")
    for r in REG:
        for y in (2012, 2025):
            v = eu[(eu.regimen == r) & (eu.year == y)]
            if len(v):
                put(f"EU.{r}.{y}", pct(v.median_L.iloc[0]))
    # S8 independence
    ss = pd.read_csv(R1D / "S_summary.csv")
    s8 = ss[(ss.variant == "S8_independence") & (ss.regimen == "R2")].iloc[0]
    put("S8.R2.median_diff", f1(s8.median_diff_L_pp)); put("S8.R2.max_diff", f1(s8.max_abs_diff_L_pp))
    put("S8.R2.share_outside", pct(s8.share_outside_bounds))
    s8b = ss[(ss.variant == "S8_independence") & (ss.regimen == "R6")].iloc[0]
    put("S8.R6.median_diff", f1(s8b.median_diff_L_pp))
    # sensitivity table
    sens = ss[ss.regimen.isin(["R1", "R2", "R3"])].copy()
    s1c = S2["S1_corrected"]
    sens.loc[sens.variant == "S1_I_as_R", "note"] = "implementation error (MRSA/HLG treated as missing); superseded by S1 corrected"
    extra = pd.DataFrame([dict(variant="S1_I_as_R (corrected, D1)", regimen=r, median_diff_L_pp=s1c[r]["median_diff_pp"],
                               max_abs_diff_L_pp=s1c[r]["max_abs_diff_pp"]) for r in ["R1", "R2", "R3"]])
    sens = pd.concat([sens, extra])
    sens["median_diff_L_pp"] = sens.median_diff_L_pp.round(2); sens["max_abs_diff_L_pp"] = sens.max_abs_diff_L_pp.round(2)
    sens["share_outside_bounds"] = (sens.share_outside_bounds * 100).round(1)
    write(sens, "Table5_sensitivity", "Table 5. Sensitivity analyses: change in coverage lower bound versus primary analysis (percentage points); share_outside_bounds (%) only for S8.")
    for r in ["R1", "R2", "R3"]:
        put(f"S1c.{r}.median_diff", f1(s1c[r]["median_diff_pp"]))
    disc = ss[ss.regimen == "A4_discordance"].set_index("variant").median_diff_L_pp
    for k in ["S6_complete_mix", "S7_ge100_isolates"]:
        put(f"{k}.disc", pct(disc[k]))
    # A2/A3
    ch = pd.read_csv(R1D / "A2_change_2012_14_vs_2023_25.csv"); c1 = ch[ch.regimen == "R1"]
    put("A2.n", str(len(c1))); put("A2.decline", str(int((c1.diff_hi < 0).sum()))); put("A2.rise", str(int((c1.diff_lo > 0).sum())))
    put("A2.median", f1(c1.diff_pp.median())); put("A2.min", f1(c1.diff_pp.min())); put("A2.max", f1(c1.diff_pp.max()))
    put("A2.min_country", c1.loc[c1.diff_pp.idxmin(), "country"]); put("A2.max_country", c1.loc[c1.diff_pp.idxmax(), "country"])
    kg = pd.read_csv(R1D / "A3_decomposition_R1.csv")
    put("A3.n", str(len(kg)))
    put("A3.mix_abs_median", f1(kg.mix_pp.abs().median())); put("A3.res_abs_median", f1(kg.resistance_pp.abs().median()))
    put("A3.mix_dominant", str(int((kg.mix_pp.abs() > kg.resistance_pp.abs()).sum())))
    # A4 (pre-registered + D2)
    rows = []
    for name, d in S1["A4"].items():
        rows.append(dict(Analysis=f"pre-registered: {name}", **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in d.items()}))
    for name, d in S2["A4s"].items():
        rows.append(dict(Analysis=f"exploratory D2: {name}", **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in d.items()}))
    write(pd.DataFrame(rows), "Table3_rule_agreement", "Table 3. Agreement between coverage-based and single-pathogen threshold rules. Discordance = country-years flagged by exactly one rule / flagged by either; 95% CI by country-cluster bootstrap (2,000 resamples).")
    h = S1["A4"]["primary_R1_cov90_ECO10"]
    put("H1.disc", pct(h["discordance"])); put("H1.lo", pct(h["discordance_lo"])); put("H1.hi", pct(h["discordance_hi"]))
    put("H1.kappa", f"{h['kappa']:.2f}"); put("H1.n_either", str(h["n_flagged_either"]))
    g = S2["A4s"]["R1s_cov90_ECO10"]
    for k, v in g.items():
        put(f"A4s.{k}", pct(v) if k.startswith("discordance") else (f"{v:.2f}" if isinstance(v, float) else str(v)))
    g3 = S2["A4s"]["R3s_cov90_KPNcarb10"]
    put("A4s.R3.kappa", f"{g3['kappa']:.2f}"); put("A4s.R3.disc", pct(g3["discordance"]))
    # A5 forecasting tables
    rows = []
    for tag, st, summ_path in (("pre-registered (all-pathogen L)", S1["A5"], R1D / "A5_forecast_summary.csv"),
                               ("exploratory D2 (spectrum-restricted L)", S2["A5s"], R2D / "A5s_forecast_summary.csv")):
        sm = pd.read_csv(summ_path)
        for s in ("internal", "external"):
            for m in ["B1", "B2", "B3", "B4", "B5", "B6", "P"]:
                x = sm[(sm.set == s) & (sm.regimen == "R1") & (sm.model == m)].iloc[0]
                d = st[s].get(m)
                rows.append({"Target": tag, "Test set": s, "Model": MOD[m], "n": int(x.n), "CRPS (pp)": round(x.crps, 2),
                             "MAE (pp)": round(x.mae, 2), "95% PI coverage": round(x.cov95, 2),
                             "P minus model, CRPS (95% CI)": "-" if d is None else f"{d['diff']:.2f} ({d['lo']:.2f} to {d['hi']:.2f})",
                             "Holm p": "-" if d is None else f"{d['p_holm']:.3f}"})
                key = "A5" if tag.startswith("pre") else "A5s"
                put(f"{key}.{s}.{m}.crps", f"{x.crps:.2f}"); put(f"{key}.{s}.{m}.cov95", pct(x.cov95))
                if d is not None:
                    put(f"{key}.{s}.{m}.diff", f"{d['diff']:.2f}"); put(f"{key}.{s}.{m}.lo", f"{d['lo']:.2f}")
                    put(f"{key}.{s}.{m}.hi", f"{d['hi']:.2f}"); put(f"{key}.{s}.{m}.pholm", f"{d['p_holm']:.3f}")
            put(f"{'A5' if tag.startswith('pre') else 'A5s'}.{s}.n", str(int(x.n)))
    write(pd.DataFrame(rows), "Table4_forecasting", "Table 4. Forecast performance for the lower bound of 3GC coverage (R1), horizons 1-3 years pooled. Negative differences favour P. CIs by country-cluster bootstrap; Holm correction over six comparisons.")
    abl = S1["A5"]["internal_ablations"]
    for a, d in abl.items():
        put(f"ABL.{a}", f"{d['diff']:.2f}"); put(f"ABL.{a}.lo", f"{d['lo']:.2f}"); put(f"ABL.{a}.hi", f"{d['hi']:.2f}")
    # A6
    for s in ("internal", "external"):
        e = S2["A6s"][s]; pr = S2["A6s_persistence_rule"][s]
        put(f"A6s.{s}.n", str(e["n"])); put(f"A6s.{s}.events", str(e["n_events"]))
        put(f"A6s.{s}.auroc", f"{e['auroc']:.2f}"); put(f"A6s.{s}.brier", f"{e['brier']:.3f}")
        put(f"A6s.{s}.cal_slope", f"{e['cal_slope']:.2f}"); put(f"A6s.{s}.cal_int", f"{e['cal_intercept']:.2f}")
        put(f"A6s.{s}.pers_brier", f"{pr['brier']:.3f}"); put(f"A6s.{s}.pers_auroc", f"{pr['auroc']:.2f}")
        put(f"A6s.{s}.nb02", f"{e['net_benefit']['0.2']['model']:.3f}"); put(f"A6s.{s}.pers_nb02", f"{pr['net_benefit']['0.2']['model']:.3f}")
        put(f"A6s.{s}.all_nb02", f"{e['net_benefit']['0.2']['treat_all']:.3f}")
    # drivers of coverage-only discordance (spectrum-restricted, D2)
    import sys
    sys.path.insert(0, str(ROOT / "src"))
    from amrproj.data import load_tidy
    t = load_tidy()
    fl = pd.read_csv(R2D / "A4s_flags_R1s_cov90_ECO10.csv")
    d = fl[fl.cov_flag & ~fl.res_flag][["country", "year"]]
    pv = t[t.group.isin(["3GC", "MRSA"])].assign(p=lambda x: x.R / x.N).pivot_table(index=["country", "year"], columns="pathogen", values="p")
    d = d.join(pv, on=["country", "year"])
    put("A4s.covonly_kpn_or_mrsa_gt20", str(int(((d.KPN > 0.2) | (d.SAU > 0.2)).sum())))
    s5 = ss[(ss.variant == "S5_fixed_mix") & (ss.regimen == "R1")].iloc[0]
    put("S5.R1.median_diff", f1(s5.median_diff_L_pp)); put("S5.R1.max_diff", f1(s5.max_abs_diff_L_pp))
    s3 = ss[(ss.variant == "S3_EFA_carb") & (ss.regimen == "R3")].iloc[0]
    put("S3.R3.median_diff", f1(s3.median_diff_L_pp))
    rules = pd.DataFrame([
        ["E. coli", "1 - R(3GC)", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["K. pneumoniae", "1 - R(3GC)", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["P. aeruginosa", "intrinsic R", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["Acinetobacter spp.", "not covered (S2: unknown)", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["S. aureus", "1 - R(MRSA)", "not counted", "1 - R(MRSA)", "covered (S4: 0.99)"],
        ["S. pneumoniae", "[1 - R(penicillin), 1]", "not counted", "[1 - R(penicillin), 1]", "covered"],
        ["E. faecalis", "intrinsic R", "not counted", "not covered (S3: 1 - R(aminopenicillin))", "1 - R(vancomycin)"],
        ["E. faecium", "intrinsic R", "not counted", "not covered", "1 - R(vancomycin)"]],
        columns=["Pathogen", "3GC", "Aminoglycoside", "Carbapenem", "Vancomycin"])
    write(rules, "Table1_rules", "Table 1. Probability that an isolate is covered by each agent (primary analysis). R(x): proportion resistant to x reported by EARS-Net; intrinsic R: not covered (EUCAST expert rules); combinations: Frechet bounds tightened by the combined-resistance indicator where available.")
    log = pd.read_csv(ROOT / "results" / "test_access_log.csv")
    put("n_test_access", str(len(log)))
    put("RQ4.best_dev", S1["RQ4_success"]["best_dev_baseline"])
    dev = pd.read_csv(ROOT / "results" / "dev_summary.csv")
    d1 = dev[(dev.regimen == "R1")].sort_values("crps").groupby("model").head(1).set_index("model")
    for m in ["B1", "B2", "B3", "B4", "B5", "B6", "P"]:
        put(f"DEV.{m}.crps", f"{d1.loc[m, 'crps']:.2f}")
    ext = (ROOT / "data/splits/external_countries.txt").read_text().split()
    put("external_list", ", ".join(ext))
    (ROOT / "results" / "numbers.json").write_text(json.dumps(N, indent=1, sort_keys=True))
    print(len(N), "numbers;", "tables written")


if __name__ == "__main__":
    main()
