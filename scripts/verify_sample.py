#!/usr/bin/env python3
"""Zero-dependency verifier for the v2.0.0 100-site AI-Cleanview Europa public benchmark sample."""
import csv
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "data", "sample_100_sites.csv")
JSON_PATH = os.path.join(ROOT, "data", "sample_100_sites.json")
PARQUET_PATH = os.path.join(ROOT, "data", "sample_100_sites.parquet")
AGG_PATH = os.path.join(ROOT, "data", "aggregates.json")

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
FORBIDDEN_IP_RE = re.compile(r"openinframap|openstreetmap|(?:^|[^a-z0-9])odbl(?:$|[^a-z0-9])|entso[\-_\s]?e", re.I)
FORMULA_START_RE = re.compile(r"^[\x00-\x20\u00A0\uFEFF]*(?:=|\+|@|\|)")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    with open(CSV_PATH, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 100:
        print(f"FAIL: expected exactly 100 public sample rows (paywall guard), got {len(rows)}", file=sys.stderr)
        return 1

    raw_csv = open(CSV_PATH, "r", encoding="utf-8").read()
    emails = EMAIL_RE.findall(raw_csv)
    if emails:
        print(f"FAIL: unexpected email PII in CSV: {emails}", file=sys.stderr)
        return 1
    if FORBIDDEN_IP_RE.search(raw_csv):
        print("FAIL: forbidden OSM/ODbL/ENTSO-E token in CSV", file=sys.stderr)
        return 1

    for i, r in enumerate(rows):
        for k, v in r.items():
            if v and FORMULA_START_RE.match(v):
                print(f"FAIL: unescaped CWE-1236 formula cell at row {i} col {k}: {v}", file=sys.stderr)
                return 1
        if str(r.get("operator_redacted", "")).lower() == "true":
            print(f"FAIL: redacted row leaked into public sample at row {i}", file=sys.stderr)
            return 1

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        sample_json = json.load(f)
    if sample_json.get("sample_rows") != 100 or len(sample_json.get("rows", [])) != 100:
        print("FAIL: JSON sample row count mismatch", file=sys.stderr)
        return 1

    with open(AGG_PATH, "r", encoding="utf-8") as f:
        agg = json.load(f)
    cov = agg["audit_coverage"]
    if cov["total_audited_sites"] != 2053 or cov["construction_signal_sites"] != 578 or cov["stac_error_count"] != 0:
        print(f"FAIL: unexpected aggregate KPIs: {cov}", file=sys.stderr)
        return 1

    by_country = {}
    for r in rows:
        c = r.get("country", "UNKNOWN")
        mw = float(r["net_capacity_mw"]) if r.get("net_capacity_mw") else 0.0
        entry = by_country.setdefault(c, {"rows": 0, "mw": 0.0})
        entry["rows"] += 1
        entry["mw"] += mw

    print("AI-Cleanview Europa v2.0.0 Free Sample Verification: PASS (paid_leak=0, rows=100)")
    print(f"  Full Audited KPI  : {cov['total_audited_sites']} sites / {cov['total_audited_gw']} GW | {cov['construction_signal_sites']} construction ({cov['construction_signal_gw']} GW) | 0 STAC errs")
    print(f"  Parquet bytes     : {os.path.getsize(PARQUET_PATH)}")
    for c, stats in sorted(by_country.items()):
        print(f"  Sample {c:2s}         : {stats['rows']} rows / {stats['mw']:.1f} MW")
    for rel in (
        "data/sample_100_sites.csv",
        "data/sample_100_sites.json",
        "data/sample_100_sites.parquet",
        "data/aggregates.json",
    ):
        print(f"  SHA256 {rel}: {sha256_file(os.path.join(ROOT, rel))[:16]}...")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
