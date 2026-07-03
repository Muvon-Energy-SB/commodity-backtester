"""Loads FRED's "Global price of Palm Oil" series (PPOILUSDM): monthly, USD per
metric ton, since 1992. Free, no API key, no signup."""

import csv
import urllib.request
from datetime import date
from pathlib import Path

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=PPOILUSDM"
DEFAULT_CACHE = Path(__file__).resolve().parent.parent / "data" / "palm_oil.csv"


def fetch_fresh(url=FRED_URL):
    """Downloads the latest CSV straight from FRED. Needs a network connection."""
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def parse_csv(text):
    """Turns FRED's raw CSV text into a list of (date, price) tuples, oldest first."""
    rows = []
    reader = csv.reader(text.splitlines())
    next(reader)  # header: observation_date,PPOILUSDM
    for row in reader:
        if not row or row[1] == ".":
            continue  # FRED marks unpublished/withheld months with a bare "."
        rows.append((date.fromisoformat(row[0]), float(row[1])))
    return rows


def load_prices(path=DEFAULT_CACHE):
    """Loads the snapshot committed in data/. Run refresh_cache() to update it."""
    return parse_csv(path.read_text())


def refresh_cache(path=DEFAULT_CACHE):
    """Fetches the latest data from FRED and overwrites the local snapshot."""
    text = fetch_fresh()
    path.write_text(text)
    return parse_csv(text)
