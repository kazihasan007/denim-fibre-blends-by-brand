"""Turn the text on a garment's fibre label into numbers."""
import re

import pandas as pd

# Different words (and misspellings in the source file) for the same fibre group.
FIBRE_GROUPS = {
    "cotton": "cotton", "cottton": "cotton",
    "polyester": "polyester", "poly": "polyester",
    "elasterell-p": "polyester",       # a stretch polyester
    "elastane": "elastane", "spandex": "elastane",  # two names, one fibre
    "viscose": "cellulosic", "rayon": "cellulosic", "rayan": "cellulosic",
    "modal": "cellulosic", "lyocell": "cellulosic",
    "other fiber": "other",
}
TOLERANCE = 1.0  # percentage points; one label in the source adds up to 99%
GROUPS = ["cotton", "polyester", "elastane", "cellulosic", "other"]
BRAND_FIXES = {"7 for all Mankind": "7 for All Mankind"}


def parse_label(label: str) -> dict:
    """'78% cotton, 20% poly, 2% spandex' -> share of each fibre group.

    Raises ValueError if a fibre is unknown or the label does not add up to
    100% (within TOLERANCE), so that a bad label is never silently counted.
    """
    shares = dict.fromkeys(GROUPS, 0.0)
    for part in label.lower().split(","):
        match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)%\s*(.+?)\s*", part)
        if not match:
            raise ValueError(f"Cannot read {part!r} in {label!r}")
        share, name = float(match[1]), match[2]
        if name not in FIBRE_GROUPS:
            raise ValueError(f"Unknown fibre {name!r} in {label!r}")
        shares[FIBRE_GROUPS[name]] += share
    if abs(sum(shares.values()) - 100) > TOLERANCE:
        raise ValueError(f"{label!r} adds up to {sum(shares.values())}%")
    return shares


def load_jeans(path="data/measurements.csv") -> pd.DataFrame:
    """Read the source file, tidy the names and add one column per fibre group."""
    raw = pd.read_csv(path)
    jeans = pd.DataFrame({
        "brand": raw["brand"].str.strip().replace(BRAND_FIXES),
        "range": raw["menWomen"],
        "cut": raw["style"].replace(
            {"slim": "skinny", "boot-cut": "straight", "regular": "straight"}),
        "price_usd": raw["price"],
        "label": raw["fabric"].str.strip(),
    })
    shares = pd.DataFrame(jeans["label"].map(parse_label).tolist())
    jeans = pd.concat([jeans, shares], axis=1)
    jeans["fibre_groups"] = (shares > 0).sum(axis=1)
    return jeans
