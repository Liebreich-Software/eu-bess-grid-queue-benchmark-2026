#!/usr/bin/env python3
"""Zero-dependency stdlib verifier for AI-Cleanview Europa v2.1.0 free 100-site sample & 2,441-site aggregates."""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
p_csv = ROOT / "data" / "sample_100_sites.csv"
p_json = ROOT / "data" / "sample_100_sites.json"
p_pq = ROOT / "data" / "sample_100_sites.parquet"
p_agg = ROOT / "data" / "aggregates.json"

rows_csv = list(csv.DictReader(p_csv.open("r", encoding="utf-8")))
obj_json = json.loads(p_json.read_text(encoding="utf-8"))
agg = json.loads(p_agg.read_text(encoding="utf-8"))
pq_bytes = p_pq.read_bytes()

assert pq_bytes[:4] == b"PAR1" and pq_bytes[-4:] == b"PAR1", "Invalid Parquet magic bytes"
assert len(rows_csv) == 100, f"Paywall breach: expected 100 CSV rows, got {len(rows_csv)}"
assert len(obj_json["rows"]) == 100, f"JSON row mismatch: {len(obj_json['rows'])}"
assert agg["schema_version"] == "2.1"
assert agg["audit_coverage"]["total_audited_sites"] == 2441
assert agg["audit_coverage"]["construction_signal_sites"] == 660
assert agg["audit_coverage"]["stac_error_count"] == 0

cp_counts = {}
for r in rows_csv:
    cp = r.get("coord_precision", "")
    cp_counts[cp] = cp_counts.get(cp, 0) + 1
    assert str(r.get("operator_redacted", "")).lower() == "false", "Public sample must contain non-redacted corporate rows"
    blob = " ".join(str(r.get(c, "")) for c in ("source", "coord_source", "license")).lower()
    for bad in ("openstreetmap", "odbl", "entsoe", "openinframap"):
        assert bad not in blob, f"Forbidden IP token {bad} detected"

assert cp_counts.get("EXACT_UNIT") == 60, f"Unexpected EXACT_UNIT count: {cp_counts}"
assert cp_counts.get("GSP_CENTROID_APPROX") == 25, f"Unexpected GSP_CENTROID_APPROX count: {cp_counts}"
assert cp_counts.get("ETYS_SUBSTATION_APPROX") == 15, f"Unexpected ETYS_SUBSTATION_APPROX count: {cp_counts}"

print("AI-Cleanview Europa v2.1.0 Free Sample Verification: PASS (paid_leak=0, rows=100, stdlib-only)")
print(f"  Full Audited KPI : {agg['audit_coverage']['total_audited_sites']} sites / {agg['audit_coverage']['total_audited_gw']} GW | {agg['audit_coverage']['construction_signal_sites']} construction ({agg['audit_coverage']['construction_signal_gw']} GW) | 0 STAC errs")
print(f"  Precision Tiers  : {cp_counts}")
print(f"  Parquet Bytes    : {len(pq_bytes)} (PAR1 magic OK)")
