#!/usr/bin/env python3
"""Verify AI-Cleanview Europa v2.1.0 free 100-site sample & 2,441-site aggregates (paid_leak=0)."""
import csv, hashlib, json, pathlib, sys
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
p_csv = ROOT / "data" / "sample_100_sites.csv"
p_json = ROOT / "data" / "sample_100_sites.json"
p_pq = ROOT / "data" / "sample_100_sites.parquet"
p_agg = ROOT / "data" / "aggregates.json"

df_pq = pd.read_parquet(p_pq)
rows_csv = list(csv.DictReader(p_csv.open("r", encoding="utf-8")))
obj_json = json.loads(p_json.read_text(encoding="utf-8"))
agg = json.loads(p_agg.read_text(encoding="utf-8"))

assert len(df_pq) == 100, f"Paywall breach: expected 100 rows, got {len(df_pq)}"
assert len(rows_csv) == 100, f"CSV row mismatch: {len(rows_csv)}"
assert len(obj_json["rows"]) == 100, f"JSON row mismatch: {len(obj_json['rows'])}"
assert agg["schema_version"] == "2.1"
assert agg["audit_coverage"]["total_audited_sites"] == 2441
assert agg["audit_coverage"]["construction_signal_sites"] == 660
assert agg["audit_coverage"]["stac_error_count"] == 0
assert (df_pq["coord_precision"] == "EXACT_UNIT").sum() == 60
assert (df_pq["coord_precision"] == "GSP_CENTROID_APPROX").sum() == 25
assert (df_pq["coord_precision"] == "ETYS_SUBSTATION_APPROX").sum() == 15
assert (df_pq["operator_redacted"] == False).all()

for col in ("source", "coord_source", "license"):
    txt = " ".join(df_pq[col].fillna("").astype(str)).lower()
    for bad in ("openstreetmap", "odbl", "entsoe", "openinframap"):
        assert bad not in txt, f"Forbidden IP token {bad} in {col}"

print("AI-Cleanview Europa v2.1.0 Free Sample Verification: PASS (paid_leak=0, rows=100)")
print(f"  Full Audited KPI : {agg['audit_coverage']['total_audited_sites']} sites / {agg['audit_coverage']['total_audited_gw']} GW | {agg['audit_coverage']['construction_signal_sites']} construction ({agg['audit_coverage']['construction_signal_gw']} GW) | 0 STAC errs")
print(f"  Precision Tiers  : 60 EXACT_UNIT + 25 GSP_CENTROID_APPROX + 15 ETYS_SUBSTATION_APPROX")
