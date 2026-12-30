#!/usr/bin/env python3
"""Zero-dependency verifier for the 60-row AI-Cleanview Europa free sample."""
import csv
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "data", "cleanview_eu_free_sample.csv")
JSON_PATH = os.path.join(ROOT, "data", "cleanview_eu_free_sample.json")
PARQUET_PATH = os.path.join(ROOT, "data", "cleanview_eu_free_sample.parquet")
AGG_PATH = os.path.join(ROOT, "data", "aggregates.json")

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    with open(CSV_PATH, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 60:
        print(f"FAIL: expected 60 sample rows, got {len(rows)}", file=sys.stderr)
        return 1

    raw_csv = open(CSV_PATH, "r", encoding="utf-8").read()
    emails = EMAIL_RE.findall(raw_csv)
    if emails:
        print(f"FAIL: unexpected email PII in CSV: {emails}", file=sys.stderr)
        return 1

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        sample_json = json.load(f)
    with open(AGG_PATH, "r", encoding="utf-8") as f:
        agg = json.load(f)

    by_country = {}
    for r in rows:
        c = r.get("country", "UNKNOWN")
        mw = float(r["net_capacity_mw"]) if r.get("net_capacity_mw") else 0.0
        entry = by_country.setdefault(c, {"rows": 0, "mw": 0.0})
        entry["rows"] += 1
        entry["mw"] += mw

    print("AI-Cleanview Europa Free Sample Verification: PASS")
    print(f"  Sample CSV rows   : {len(rows)} (0 email PII)")
    print(f"  Sample JSON keys  : {list(sample_json.keys())}")
    print(f"  Parquet bytes     : {os.path.getsize(PARQUET_PATH)}")
    print(f"  Full DE BESS KPI  : {agg['kpis']['de_bess_units_1mw']} units / {agg['kpis']['de_bess_mw_total']} MW")
    print(f"  Full UK BESS KPI  : {agg['kpis']['uk_bess_projects']} projects / {agg['kpis']['uk_bess_mw']} MW")
    for c, stats in sorted(by_country.items()):
        print(f"  Sample {c:2s}         : {stats['rows']} rows / {stats['mw']:.1f} MW")
    for rel in (
        "data/cleanview_eu_free_sample.csv",
        "data/cleanview_eu_free_sample.json",
        "data/cleanview_eu_free_sample.parquet",
        "data/aggregates.json",
    ):
        print(f"  SHA256 {rel}: {sha256_file(os.path.join(ROOT, rel))[:16]}...")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
