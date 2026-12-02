#!/usr/bin/env python3
"""All figures, generated only from results files (H.1).
Usage: python scripts/make_figures.py [results/release|results/rehearsal] [out_dir]
Palette: validated categorical palette (dataviz reference instance; validator PASS, contrast WARN ->
every figure has a companion table and direct labels). Sequential: single blue ramp."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results" / "release"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
STATS = json.loads((SRC.parent / "statistics.json" if (SRC.parent / "statistics.json").exists() and SRC.name == "release"
                    else SRC / "statistics.json").read_text())

CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
SEQ = LinearSegmentedColormap.from_list("blue", ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
REG_LABEL = {"R1": "3GC", "R2": "3GC + aminoglycoside", "R3": "Carbapenem", "R4": "3GC + vancomycin",
             "R5": "Carbapenem + vancomycin", "R6": "Aminopenicillin + aminoglycoside"}
MODEL_LABEL = {"B1": "Persistence", "B2": "Mean of 3 years", "B3": "Linear trend", "B4": "Damped ETS",
               "B5": "ARIMA", "B6": "Gradient boosting", "P": "Component model (P)"}

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "legend.frameon": False,
                     "savefig.dpi": 300, "figure.dpi": 100})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight")
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight")
    from PIL import Image  # R00-10: RGB TIFF without alpha for production
    Image.open(OUT / f"{name}.png").convert("RGB").save(OUT / f"{name}.tiff", compression="tiff_lzw", dpi=(300, 300))
    plt.close(fig)


def fig_heatmap(obs):
    o = obs[obs.regimen == "R1"].pivot(index="country", columns="year", values="L") * 100
    o = o.loc[o.mean(axis=1).sort_values().index]
    fig, ax = plt.subplots(figsize=(6.8, 6.2))
    im = ax.imshow(o.values, aspect="auto", cmap=SEQ, vmin=np.nanmin(o.values), vmax=100)
    ax.set_xticks(range(o.shape[1])); ax.set_xticklabels(o.columns, rotation=90)
    ax.set_yticks(range(o.shape[0])); ax.set_yticklabels(o.index)
    ax.grid(False)
    for (i, j), v in np.ndenumerate(o.values):
        if np.isfinite(v):
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=5.5, color="white" if v < 80 else INK)
    cb = fig.colorbar(im, ax=ax, shrink=0.6); cb.set_label("Lower bound of coverage (%)")
    ax.set_title("Third-generation cephalosporin coverage of the eight EARS-Net pathogens", loc="left", fontsize=9)
    save(fig, "Fig2_R1_coverage_heatmap")


def fig_eu_trend(eu):
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    for i, r in enumerate(["R1", "R2", "R3", "R4", "R5"]):
        g = eu[eu.regimen == r].sort_values("year")
        ax.plot(g.year, g.median_L * 100, color=CAT[i], lw=2, label=REG_LABEL[r])
        ax.fill_between(g.year, g.q1_L * 100, g.q3_L * 100, color=CAT[i], alpha=0.12, lw=0)
        if r == "R2":
            ax.plot(g.year, g.median_U * 100, color=CAT[i], lw=1, ls="--")
    ends = sorted(((eu[(eu.regimen == r)].sort_values("year").median_L.iloc[-1] * 100, r)
                   for r in ["R1", "R2", "R3", "R4", "R5"]))
    placed = []
    for yv, r in ends:  # nudge end labels apart (min gap 3 points)
        yl = max(yv, placed[-1] + 3) if placed else yv
        placed.append(yl)
        ax.annotate(REG_LABEL[r], (eu.year.max(), yv), xytext=(eu.year.max() + 0.3, yl), fontsize=7, color=INK,
                    va="center", arrowprops=dict(arrowstyle="-", color=GRID, lw=0.6))
    ax.set_ylabel("Coverage, lower bound (%)"); ax.set_xlabel("Year")
    ax.set_xlim(eu.year.min(), eu.year.max() + 2.6)
    ax.set_xticks(range(int(eu.year.min()), int(eu.year.max()) + 1, 2))
    ax.legend(loc="lower left", fontsize=6.5, ncol=2)
    ax.set_title("Median across countries (band: interquartile range; dashed: upper bound, 3GC + aminoglycoside)",
                 loc="left", fontsize=8)
    save(fig, "Fig3_EU_median_coverage")


def fig_change(ch, kg):
    c = ch[ch.regimen == "R1"].sort_values("diff_pp")
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 5.6), sharey=True, gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axes[0]
    y = np.arange(len(c))
    ax.errorbar(c.diff_pp, y, xerr=[c.diff_pp - c.diff_lo, c.diff_hi - c.diff_pp], fmt="o", ms=4,
                color=CAT[0], ecolor=CAT[0], elinewidth=1, capsize=0)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_yticks(y); ax.set_yticklabels(c.country)
    ax.set_xlabel("Change in 3GC coverage lower bound,\n2023-2025 vs 2012-2014 (percentage points, 95% UI)")
    k = kg.set_index("country").reindex(c.country)
    ax2 = axes[1]
    ax2.barh(y - 0.2, k.mix_pp, height=0.38, color=CAT[1], label="Pathogen mix")
    ax2.barh(y + 0.2, k.resistance_pp, height=0.38, color=CAT[6], label="Within-pathogen resistance")
    ax2.axvline(0, color=INK2, lw=0.8)
    ax2.set_xlabel("Decomposition of change (percentage points)")
    ax2.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=6.5, ncol=2)
    save(fig, "Fig4_change_and_decomposition")


def fig_agreement(flag_csv, t_eco):
    f = pd.read_csv(flag_csv).merge(t_eco, on=["country", "year"], how="left")
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    groups = [((True, True), "Both rules flag", CAT[7], "o"), ((False, False), "Neither", CAT[0], "o"),
              ((True, False), "Coverage rule only", CAT[1], "s"), ((False, True), "E. coli rule only", CAT[6], "^")]
    for (cf, rf), lab, col, mk in groups:
        g = f[(f.cov_flag == cf) & (f.res_flag == rf)]
        ax.scatter(g.eco3gc * 100, g.L * 100, s=14, color=col, marker=mk, label=f"{lab} (n={len(g)})",
                   edgecolor="white", linewidth=0.5)
    ax.axvline(10, color=INK2, lw=0.8, ls="--"); ax.axhline(90, color=INK2, lw=0.8, ls="--")
    ax.set_xlabel("3GC-resistant E. coli (% of invasive isolates)")
    ax.set_ylabel("3GC coverage lower bound (%)" if "A4s" not in str(flag_csv) else "Spectrum-restricted 3GC coverage, lower bound (%)")
    ax.legend(fontsize=6.5, loc="lower left")
    save(fig, "Fig5_rule_agreement")


def fig_forecast(summ, byh, stats):
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.2), sharey=True)
    models = ["B1", "B2", "B3", "B4", "B5", "B6", "P"]
    for ax, s in zip(axes, ["internal", "external"]):
        d = byh[(byh.set == s) & (byh.regimen == "R1")]
        for i, m in enumerate(models):
            g = d[d.model == m].sort_values("h")
            ax.plot(g.h, g.crps, marker="o", ms=4, lw=2 if m == "P" else 1.2, color=CAT[i],
                    label=MODEL_LABEL[m])
        ax.set_xticks([1, 2, 3]); ax.set_xlabel("Horizon (years after origin)")
        ax.set_title({"internal": "Locked temporal test, internal countries",
                      "external": "External countries"}[s], loc="left", fontsize=8)
    axes[0].set_ylabel("Mean CRPS (percentage points; lower is better)")
    axes[1].legend(fontsize=6, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    save(fig, "Fig6_forecast_crps_by_horizon")


def fig_decision(stats=None):
    """R04-8: decision curves from release run 3 predictions (smoothed probabilities; P vs probabilistic persistence)."""
    rs = json.loads((ROOT / "results/release3/rescore.json").read_text())
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.0), sharey=True)
    for ax, s in zip(axes, ["internal", "external"]):
        nb = rs[s]["net_benefit"]; pts = sorted(float(k) for k in nb)
        ax.plot(pts, [nb[str(p)]["pP"] for p in pts], color=CAT[0], lw=2, marker="o", ms=4, label="Model P")
        ax.plot(pts, [nb[str(p)]["pB1"] for p in pts], color=CAT[6], lw=1.5, marker="s", ms=3, label="Probabilistic persistence")
        ax.plot(pts, [nb[str(p)]["all"] for p in pts], color=CAT[1], lw=1.2, label="Alert all")
        ax.plot(pts, [0 for _ in pts], color=INK2, lw=1, ls="--", label="Alert none")
        ax.set_xlabel("Threshold probability"); ax.set_title(s.capitalize(), loc="left", fontsize=8)
    axes[0].set_ylabel("Net benefit"); axes[1].legend(fontsize=6.5)
    save(fig, "Fig7_decision_curve")


def fig_independence(s8_csv, base_csv):
    a = pd.read_csv(base_csv); b = pd.read_csv(s8_csv)
    m = a[a.regimen == "R2"].merge(b[b.regimen == "R2"][["country", "year", "L"]], on=["country", "year"], suffixes=("", "_ind"))
    m = m.sort_values("U").reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(6.8, 3.2))
    x = np.arange(len(m))
    ax.fill_between(x, m.L * 100, m.U * 100, color=CAT[0], alpha=0.35, lw=0, label="Identified bounds [L, U]")
    ax.scatter(x, m.L_ind * 100, s=3, color=CAT[7], label="Independence assumption", zorder=3)
    ax.set_xlabel("Country-years, ordered by upper bound"); ax.set_ylabel("3GC + aminoglycoside coverage (%)")
    ax.legend(fontsize=7, loc="lower right"); ax.set_xticks([])
    save(fig, "Fig8_independence_vs_bounds")


def fig_flow(inc):
    n_all = len(inc); n_inc = int(inc.included.sum())
    fig, ax = plt.subplots(figsize=(6.0, 3.2)); ax.axis("off")
    boxes = [(0.5, 0.88, f"EARS-Net country-years 2012-2025\n(release 2025.AMR.YEARLY.SDW9): n = {n_all}"),
             (0.5, 0.58, f"Included country-years: n = {n_inc}\n({inc[inc.included].country.nunique()} countries)"),
             (0.22, 0.22, "Descriptive analyses A1-A4\nall included country-years"),
             (0.78, 0.22, "Forecasting A5-A6\ninternal: development <= 2022, locked test 2023-2025\nexternal: 6 held-out countries")]
    for x, y, t in boxes:
        ax.text(x, y, t, ha="center", va="center", fontsize=7.5, bbox=dict(boxstyle="round,pad=0.5", fc="white", ec=INK2))
    ax.text(0.86, 0.73, f"Excluded: n = {n_all - n_inc}\n(inclusion rule, section 2.1)", ha="center", fontsize=7, color=INK2)
    for (x0, y0, x1, y1) in [(0.5, 0.8, 0.5, 0.66), (0.5, 0.5, 0.25, 0.3), (0.5, 0.5, 0.75, 0.3)]:
        ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="->", color=INK2))
    save(fig, "Fig1_flow")


def main():
    obs = pd.read_csv(SRC / "A1_coverage_country_year.csv")
    fig_flow(pd.read_csv(SRC / "inclusion.csv"))
    fig_heatmap(obs)
    fig_eu_trend(pd.read_csv(SRC / "A1_eu_median_by_year.csv"))
    kg_path = SRC.parent / "revision1" / "A3_decomposition_R1_corrected.csv"  # R03-1 fix: included country-years only
    fig_change(pd.read_csv(SRC / "A2_change_2012_14_vs_2023_25.csv"), pd.read_csv(kg_path if kg_path.exists() else SRC / "A3_decomposition_R1.csv"))
    sys.path.insert(0, str(ROOT / "src"))
    from amrproj.data import load_tidy
    t = load_tidy(); e = t[(t.pathogen == "ECO") & (t.group == "3GC")]
    e = e.assign(eco3gc=e.R / e.N)[["country", "year", "eco3gc"]]
    R2D = SRC.parent / "release2"
    if R2D.exists():
        fig_agreement(R2D / "A4s_flags_R1s_cov90_ECO10.csv", e)
        S2 = json.loads((R2D / "statistics.json").read_text())
        fig_decision()
        fig_independence(SRC / "S_S8_independence.csv", SRC / "A1_coverage_country_year.csv")
        global OUT
        o = OUT; OUT = OUT / "supplementary"; OUT.mkdir(exist_ok=True)
        fig_agreement(SRC / "A4_flags_primary_R1_cov90_ECO10.csv", e)
        import shutil
        for ext in ("png", "tiff"):
            shutil.move(OUT / f"Fig5_rule_agreement.{ext}", OUT / f"FigS1_rule_agreement_all_pathogen.{ext}")
        OUT = o
    fig_forecast(pd.read_csv(SRC / "A5_forecast_summary.csv"), pd.read_csv(SRC / "A5_forecast_by_horizon.csv"), STATS)
    print("figures written to", OUT)


if __name__ == "__main__":
    main()
