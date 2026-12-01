#!/usr/bin/env python3
"""PREREGISTRATION 8.2: draw 6 external countries (seed 20261201) among countries whose every
year 2012-2025 meets the inclusion rule. Writes data/splits/{external,internal}_countries.txt.
Selection uses only inclusion flags (isolate availability), never resistance values."""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy, inclusion

inc = inclusion(load_tidy()).reset_index()
yrs = inc[inc.included].groupby("country").year.nunique()
complete = sorted(yrs[yrs == 14].index)
allc = sorted(inc[inc.included].country.unique())
rng = np.random.default_rng(20261201)
ext = sorted(rng.choice(complete, size=6, replace=False).tolist())
internal = [c for c in allc if c not in ext]
out = ROOT / "data" / "splits"; out.mkdir(parents=True, exist_ok=True)
(out / "external_countries.txt").write_text("\n".join(ext) + "\n")
(out / "internal_countries.txt").write_text("\n".join(internal) + "\n")
(out / "README.md").write_text(
    f"complete-inclusion countries (n={len(complete)}): {' '.join(complete)}\n"
    f"all included countries (n={len(allc)}): {' '.join(allc)}\n"
    "external = 6 drawn with numpy default_rng(20261201).choice(complete, 6, replace=False), sorted.\n"
    "Locked temporal test targets: 2023-2025 (origins 2022-2024). Development targets <= 2022.\n")
print("complete", len(complete), "external", ext, "internal", len(internal))
