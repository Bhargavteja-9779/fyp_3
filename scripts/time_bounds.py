"""Measure runtime of computing bounded coverage (5 regimens, 4,000 draws) for all included country-years (R09-21)."""
import json, sys, time, os, platform
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
import release as R  # noqa: E402
from amrproj.data import load_tidy  # noqa: E402
t = load_tidy(); t0 = time.perf_counter(); s, inc = R.all_draws(t); dt = time.perf_counter() - t0
out = dict(seconds=round(dt, 1), n_country_years=len(s), draws=R.ND, cpu=platform.processor() or platform.machine(), n_cpu=os.cpu_count())
(ROOT / "results/revision10/runtime.json").write_text(json.dumps(out, indent=1)); print(out)
