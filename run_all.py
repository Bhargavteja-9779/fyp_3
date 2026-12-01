#!/usr/bin/env python3
"""Run all experiments (PREREGISTRATION.md).

Development (default): internal countries only, data years <= 2022, origins 2016-2019.
  python run_all.py --mode quick|full [--resume]
Release (locked temporal test + external countries), only with a reason:
  python run_all.py --mode full --release --reason "pre-registered release run 1"
Every release access is appended to results/test_access_log.csv.
"""
import argparse, csv, datetime, hashlib, json, platform, subprocess, sys, time
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy  # noqa: E402
from amrproj.forecast import PConfig, observed_coverage, component_panel  # noqa: E402
from amrproj import evaluate as ev  # noqa: E402

DEV_MAX_YEAR = 2022
DEV_ORIGINS = [2016, 2017, 2018, 2019]
REGIMENS = ["R1", "R2", "R3"]
RUNS = ROOT / "results" / "runs"


def chash(d):
    return hashlib.sha1(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:10]


def env_info():
    try:
        commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT).decode().strip()
    except Exception:
        commit = "unknown"
    import lightgbm, statsmodels
    return dict(python=platform.python_version(), platform=platform.platform(), processor=platform.processor(),
                cpu_count=__import__("os").cpu_count(), numpy=np.__version__, pandas=pd.__version__,
                lightgbm=lightgbm.__version__, statsmodels=statsmodels.__version__, device="cpu", commit=commit)


def save_run(exp, model, cfg, df, t0, log):
    d = RUNS / exp / model / chash(cfg) / "seed_0"
    d.mkdir(parents=True, exist_ok=True)
    (d / "config.yaml").write_text(yaml.safe_dump({"model": model, **{k: v for k, v in cfg.items()}}))
    df.to_csv(d / "predictions.csv", index=False)
    m = {}
    for reg, g in df.groupby("regimen"):
        m[reg] = dict(n=len(g), crps=g.crps.mean(), mae=g.ae.mean(), cov80=g.cov80.mean(), cov95=g.cov95.mean(),
                      width95=g.width95.mean(), fallbacks=int(g.fallback.sum()))
    m["runtime_s"] = time.time() - t0
    (d / "metrics.json").write_text(json.dumps(m, indent=2))
    (d / "env.json").write_text(json.dumps(env_info(), indent=2))
    (d / "log.txt").write_text(log)
    (d / "DONE").write_text(datetime.datetime.now(datetime.UTC).isoformat())
    return m


def done(exp, model, cfg):
    return (RUNS / exp / model / chash(cfg) / "seed_0" / "DONE").exists()


def load_run(exp, model, cfg):
    return pd.read_csv(RUNS / exp / model / chash(cfg) / "seed_0" / "predictions.csv")


def p_grid(n, rng):
    grid = [dict(window=w, damping=p, shrink_mult=s) for w in (4, 6, 8) for p in (0.5, 0.7, 0.85, 1.0)
            for s in (0.0, 0.5, 1.0, 2.0, 4.0)]
    idx = rng.choice(len(grid), size=min(n, len(grid)), replace=False)
    return [grid[i] for i in sorted(idx)]


def gbm_grid(n, rng):
    out = []
    for _ in range(n):
        out.append(dict(n_estimators=int(rng.choice([100, 200, 400])), learning_rate=float(rng.choice([0.02, 0.05, 0.1])),
                        num_leaves=int(rng.choice([4, 8, 16])), min_child_samples=int(rng.choice([5, 10, 20])),
                        reg_lambda=float(rng.choice([0.0, 1.0, 5.0]))))
    return out


def development(mode, resume=True):
    internal = (ROOT / "data/splits/internal_countries.txt").read_text().split()
    quick = mode == "quick"
    t = load_tidy()
    t = t[t.country.isin(internal) & (t.year <= DEV_MAX_YEAR)]           # DEV LOCK: no test years, no external
    assert t.year.max() <= DEV_MAX_YEAR and not set(t.country) - set(internal)
    countries = internal[:6] if quick else internal
    origins = [2018, 2019] if quick else DEV_ORIGINS
    nd = 500 if quick else 4000
    exp = "dev_quick" if quick else "dev"
    obs_path = ROOT / "results" / f"{exp}_observed.csv"
    if obs_path.exists() and resume:
        obs = pd.read_csv(obs_path)
    else:
        obs = observed_coverage(t, countries, (2012, DEV_MAX_YEAR), nd=nd, regimens=REGIMENS)
        obs.to_csv(obs_path, index=False)
    panel = component_panel(t, countries, DEV_MAX_YEAR)
    series = {r: ev.l_series(obs, r) for r in REGIMENS}
    case_list = {r: ev.cases(series[r], countries, origins, (1, 2, 3), DEV_MAX_YEAR) for r in REGIMENS}
    rng = np.random.default_rng(20261201)
    n_cfg = 2 if quick else 30
    jobs = [("B1", {}), ("B2", {})] + [("B3", {"window": w}) for w in (4, 5, 6)] + [("B4", {}), ("B5", {})]
    jobs += [("B6", g) for g in gbm_grid(n_cfg, rng)]
    jobs += [("P", g) for g in p_grid(n_cfg, rng)]
    summary = []
    for model, cfg in jobs:
        if resume and done(exp, model, cfg):
            df = load_run(exp, model, cfg)
        else:
            t0 = time.time()
            if model in ("B1", "B2", "B3", "B4", "B5"):
                df = ev.run_direct(model, series, case_list, countries, cfg)
            elif model == "B6":
                comp = ev.comp_obs_table(panel)
                df = ev.run_gbm(series, case_list, countries, comp, cfg, seeds=range(2 if quick else 10))
            else:
                df = ev.run_P("P", PConfig(**cfg), panel, series, case_list, countries)
            save_run(exp, model, cfg, df, t0, f"{model} {cfg} cases={len(df)}")
        for reg, g in df.groupby("regimen"):
            summary.append(dict(model=model, cfg=json.dumps(cfg, sort_keys=True), cfg_hash=chash(cfg), regimen=reg,
                                n=len(g), crps=g.crps.mean(), mae=g.ae.mean(), cov95=g.cov95.mean()))
        print(model, cfg, {r: round(g.crps.mean(), 3) for r, g in df.groupby("regimen")}, flush=True)
    # ablations of the tuned P configuration (PREREGISTRATION 8.3, A5b)
    bestP = min(((json.loads(x["cfg"]), x["crps"]) for x in summary if x["model"] == "P" and x["regimen"] == "R1"),
                key=lambda z: z[1])[0]
    ablations = {"P_nopool": dict(bestP, shrink_mult=0.0), "P_fullpool": dict(bestP, full_pool=True),
                 "P_nodamp": dict(bestP, damping=1.0), "P_nomeas": dict(bestP, meas_error=False),
                 "P_direct": dict(bestP, direct=True), "P_hist2012": dict(bestP, min_year=2012)}
    for name, cfg in ablations.items():
        if resume and done(exp, name, cfg):
            df = load_run(exp, name, cfg)
        else:
            t0 = time.time()
            df = ev.run_P(name, PConfig(**cfg), panel, series, case_list, countries)
            save_run(exp, name, cfg, df, t0, f"{name} {cfg} cases={len(df)}")
        for reg, g in df.groupby("regimen"):
            summary.append(dict(model=name, cfg=json.dumps(cfg, sort_keys=True), cfg_hash=chash(cfg), regimen=reg,
                                n=len(g), crps=g.crps.mean(), mae=g.ae.mean(), cov95=g.cov95.mean()))
        print(name, {r: round(g.crps.mean(), 3) for r, g in df.groupby("regimen")}, flush=True)
    S = pd.DataFrame(summary)
    S.to_csv(ROOT / "results" / f"{exp}_summary.csv", index=False)
    # tuned selection on R1 development CRPS
    best = S[S.regimen == "R1"].sort_values("crps").groupby("model").head(1)
    sel = {r.model: json.loads(r.cfg) for r in best.itertuples()}
    (ROOT / "results" / f"{exp}_selected_configs.json").write_text(json.dumps(sel, indent=2))
    print(best[["model", "cfg", "crps", "mae", "cov95"]].to_string(index=False))
    return S, sel


def log_test_access(reason, what):
    p = ROOT / "results" / "test_access_log.csv"
    new = not p.exists()
    try:
        commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT).decode().strip()
    except Exception:
        commit = "unknown"
    with open(p, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time_utc", "commit", "method_version", "what", "reason"])
        w.writerow([datetime.datetime.now(datetime.UTC).isoformat(), commit, "prereg-v1", what, reason])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["quick", "full"], default="quick")
    ap.add_argument("--resume", action="store_true", default=True)
    ap.add_argument("--no-resume", dest="resume", action="store_false")
    ap.add_argument("--release", action="store_true")
    ap.add_argument("--reason", default="")
    ap.add_argument("--amendment", default="", help="D2: exploratory release run 2 (PREREGISTRATION Deviations)")
    a = ap.parse_args()
    if a.release:
        if not a.reason.strip():
            sys.exit("Refusing locked-test evaluation: --release requires a non-empty --reason.")
        if a.mode != "full":
            sys.exit("Release runs must use --mode full.")
        if a.amendment == "D4":
            log_test_access(a.reason, "release run 3 (D4): pre-registered A6 completion + probabilistic persistence control")
            from release3 import release3  # noqa: E402
            release3(a.reason)
            return
        if a.amendment == "D2":
            log_test_access(a.reason, "release run 2 (exploratory D1/D2): locked test + external countries")
            from release2 import release2  # noqa: E402
            release2(a.reason)
            return
        log_test_access(a.reason, "locked temporal test + external countries")
        from release import release_run  # noqa: E402  (separate module, written before first release)
        release_run(a.reason)
        return
    development(a.mode, a.resume)


if __name__ == "__main__":
    main()
