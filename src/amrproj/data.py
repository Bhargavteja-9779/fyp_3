"""Load EARS-Net Atlas export into a tidy country-year-pathogen-group table."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "earsnet_2080.csv"

PATHOGENS = {
    "Escherichia coli": "ECO", "Klebsiella pneumoniae": "KPN", "Pseudomonas aeruginosa": "PAE",
    "Acinetobacter spp.": "ACI", "Staphylococcus aureus": "SAU", "Streptococcus pneumoniae": "SPN",
    "Enterococcus faecalis": "EFA", "Enterococcus faecium": "EFM",
}
GROUPS = {
    "Third-generation cephalosporins": "3GC", "Aminoglycosides": "AG", "Carbapenems": "CARB",
    "Fluoroquinolones": "FQ", "Aminopenicillins": "AMP", "Vancomycin": "VAN", "High-level gentamicin": "HLG",
    "Meticillin (MRSA)": "MRSA", "Penicillins": "PEN", "Macrolides": "MAC", "Ceftazidime": "CAZ",
    "PiperacillinTazobactam": "TZP",
}
COMBINED_PREFIX = "Combined resistance"
IND = {"Total tested isolates": "N", "R - resistant isolates": "R",
       "I - 'susceptible, increased exposure' isolates": "I", "S - susceptible isolates": "S"}


def load_tidy(path: Path = RAW) -> pd.DataFrame:
    d = pd.read_csv(path, encoding="utf-8-sig")
    d["Indicator"] = d["Indicator"].str.strip()
    d = d[d["Indicator"].isin(IND)].copy()
    d["value"] = pd.to_numeric(d["NumValue"], errors="coerce")
    sp = d["Population"].str.split("|", n=1, expand=True)
    d["pathogen"] = sp[0].map(PATHOGENS)
    grp = sp[1].fillna("")
    d["group"] = np.where(grp.str.startswith(COMBINED_PREFIX), "COMB", grp.map(GROUPS))
    d = d.dropna(subset=["pathogen", "group"])
    t = d.pivot_table(index=["RegionCode", "Time", "pathogen", "group"], columns="Indicator",
                      values="value", aggfunc="first").rename(columns=IND).reset_index()
    t = t.rename(columns={"RegionCode": "country", "Time": "year"})
    for c in ["N", "R", "I", "S"]:
        if c not in t:
            t[c] = np.nan
    t = t[t["N"].notna() & (t["N"] > 0)]
    t["year"] = t["year"].astype(int)
    return t[["country", "year", "pathogen", "group", "N", "R", "I", "S"]].sort_values(
        ["country", "year", "pathogen", "group"]).reset_index(drop=True)


def pathogen_counts(t: pd.DataFrame) -> pd.DataFrame:
    """n_k: max tested count over non-combined groups per country-year-pathogen (prereg 6)."""
    x = t[t["group"] != "COMB"].groupby(["country", "year", "pathogen"])["N"].max()
    return x.unstack("pathogen").reindex(columns=list(PATHOGENS.values())).fillna(0.0)


def inclusion(t: pd.DataFrame, years=(2012, 2025)) -> pd.DataFrame:
    """Prereg 5: E. coli, K. pneumoniae, S. aureus >=1 isolate and >=6 of 8 pathogens >=1 isolate."""
    n = pathogen_counts(t)
    n = n[(n.index.get_level_values("year") >= years[0]) & (n.index.get_level_values("year") <= years[1])]
    present = (n > 0)
    ok = present[["ECO", "KPN", "SAU"]].all(axis=1) & (present.sum(axis=1) >= 6)
    out = pd.DataFrame({"included": ok, "n_pathogens": present.sum(axis=1),
                        "incomplete_mix": present.sum(axis=1) < 8, "total_isolates": n.sum(axis=1)})
    return out
