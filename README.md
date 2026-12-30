# EU BESS Grid-Queue & Sentinel-2 Phantom-Queue Benchmark (`v2.1.0`)

[![Verify Free Sample & Aggregates](https://github.com/Liebreich-Software/eu-bess-grid-queue-benchmark-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/Liebreich-Software/eu-bess-grid-queue-benchmark-2026/actions/workflows/ci.yml)
[![License: CC-BY-4.0](https://img.shields.io/badge/License-CC--BY--4.0-blue.svg)](OPEN_DATA_LICENSES.txt)

> **Primary-Source Satellite Earthworks Audit of `2,441` European Utility-Scale Battery Storage (`BESS >= 1 MW`) Sites (`296.90 GW`)** across Germany (`BNetzA MaStR`) and Great Britain (`NESO TEC Register` + Wave-2 `OGL v3.0` UK ETYS Substation Geocoder) using Copernicus **Sentinel-2 L2A** multi-scene earthworks composites (`2024 -> 2026`).

- **Live Interactive Explorer & Institutional Datasets (`2,441`-Site Paid Packs `€490` / `€1,490` · Final Prices per § 19 UStG):** [liebreichsoftware.com/cleanview/](https://liebreichsoftware.com/cleanview/#pricing)
- **Interactive HTML Preview Demo:** [liebreichsoftware.com/assets/demos/ai-cleanview-europa-bess.html](https://liebreichsoftware.com/assets/demos/ai-cleanview-europa-bess.html)

---

## Headline Verified Findings (`v2.1.0` — `2,441` Audited Sites · `83.3%` of `2,930`-Site Queue)

- **Coverage:** **`2,441` utility BESS sites (`296.90 GW`)** across `1,831` unique geographic clusters (`1,832` wave-cluster evaluations · **`0` STAC errors** · `1` cloud-masked site).
- **Three Transparent Coordinate-Precision Tiers (`coord_precision`):**
  - **Germany `EXACT_UNIT` (`BNetzA MaStR`):** `1,462` sites (`19.40 GW`) · `1,426` `HIGH` confidence.
  - **Great Britain `GSP_CENTROID_APPROX` (Wave-1 `NESO TEC`):** `591` sites (`143.27 GW`) · conservatively capped at `MEDIUM`/`LOW` confidence.
  - **Great Britain `ETYS_SUBSTATION_APPROX` (Wave-2 `OGL v3.0` UK ETYS Geocoder):** `388` sites (`134.23 GW`) · `82` construction signals (`22.69 GW`) · conservatively capped at `MEDIUM`/`LOW`/`CLOUD_MASKED` (`0` false `HIGH` ratings).
- **Remaining Unmatched Queue:** `489` sites (`177.15 GW`) without public WGS84/OSGR coordinates (predominantly new/offshore UK substations).

| Sentinel-2 Earthworks Classification | Audited Sites | Share (%) | Capacity (GW) | DE Sites (`GW`) | UK Sites (`GW`) |
|---|---:|---:|---:|---|---|
| **`CONSTRUCTION_SIGNAL`** | **660** | **27.0%** | **54.02** | 495 (`7.68 GW`) | 165 (`46.33 GW`) |
| **`STABLE_SITE`** *(phantom-queue / stalled risk)* | **1,135** | **46.5%** | **166.19** | 580 (`7.62 GW`) | 555 (`158.57 GW`) |
| `SURFACE_CHANGE_DETECTED` | 417 | 17.1% | 48.20 | 245 (`2.54 GW`) | 172 (`45.66 GW`) |
| `VEGETATION_REBOUND_OR_SEASONAL` | 228 | 9.3% | 27.99 | 142 (`1.55 GW`) | 86 (`26.44 GW`) |
| `CLOUD_MASKED` | 1 | 0.0% | 0.50 | 0 (`0.00 GW`) | 1 (`0.50 GW`) |
| **Total Audited (`v2.1.0`)** | **2,441** | **100.0%** | **296.90** | **1,462 (`19.40 GW`)** | **979 (`277.50 GW`)** |

---

## Top 10 High-Confidence Corporate Construction Signals (`DE`, `EXACT_UNIT`, `HIGH` Confidence)

| # | MaStR ID | Project | MW | Operator | Region | Score | `ΔNDVI` / `ΔBSI` |
|---:|---|---|---:|---|---|---:|---|
| 1 | `SEE913938308608` | GigaBattery Lippendorf 1000 | 1,000.0 | LEAG Clean Power GmbH | Sachsen | 43.8 | -0.1393 / +0.0838 |
| 2 | `SEE988710642065` | GigaBattery Boxberg 1000 | 1,000.0 | LEAG Clean Power GmbH | Sachsen | 29.2 | -0.1227 / +0.0593 |
| 3 | `SEE965131234796` | Batteriespeicher Westfalen 3 | 538.0 | RWE Generation SE | Nordrhein-Westfalen | 76.3 | -0.2523 / +0.1802 |
| 4 | `SEE973775651954` | Batteriespeicher Gundremmingen 1 | 391.0 | RWE Generation SE | Bayern | 76.3 | -0.3720 / +0.1322 |
| 5 | `SEE920963364875` | ECO POWER SIX | 300.0 | ECO POWER SIX GmbH | Baden-Württemberg | 100.0 | -0.5299 / +0.2981 |
| 6 | `SEE967459235615` | BESS_Sabel | 210.0 | East Energy PV Wiendorf GmbH & Co.KG | Mecklenburg-Vorpommern | 100.0 | -0.3504 / +0.3852 |
| 7 | `SEE916532936024` | Batteriespeicher Westfalen 1 | 140.0 | RWE Generation SE | Nordrhein-Westfalen | 76.3 | -0.2523 / +0.1802 |
| 8 | `SEE933642768734` | ECO POWER FOUR B | 103.3 | ECO POWER FOUR GmbH | Rheinland-Pfalz | 100.0 | -0.6078 / +0.5000 |
| 9 | `SEE963590578451` | ECO POWER FOUR C | 103.3 | ECO POWER FOUR GmbH | Rheinland-Pfalz | 100.0 | -0.6078 / +0.5000 |
| 10 | `SEE982668250747` | ECO POWER FOUR A | 103.3 | ECO POWER FOUR GmbH | Rheinland-Pfalz | 100.0 | -0.6078 / +0.5000 |

---

## What Is Included in This Public Repository (Free Sample Strictly Capped at 100 Sites)

- [`data/sample_100_sites.parquet`](data/sample_100_sites.parquet) · [`data/sample_100_sites.csv`](data/sample_100_sites.csv) · [`data/sample_100_sites.json`](data/sample_100_sites.json) — **Strictly `100` stratified non-redacted sample rows** covering all three precision tiers (`60` DE `EXACT_UNIT`, `25` UK `GSP_CENTROID_APPROX`, `15` UK `ETYS_SUBSTATION_APPROX`).
- [`data/aggregates.json`](data/aggregates.json) — Complete verified `2,441`-site aggregate breakdowns (`by_country`, `by_wave`, `by_coord_precision`, `overall_status_breakdown`, `remaining_unmatched_queue`, `top15_high_confidence_construction_signals`, and top-40 TSO/regional risk matrix).
- [`scripts/verify_sample.py`](scripts/verify_sample.py) & [`SHA256SUMS.txt`](SHA256SUMS.txt) — Deterministic schema, `CWE-1236`, zero-PII, zero-OSM/ODbL, and paywall (`<= 100` rows) verification script executed on every commit via GitHub Actions CI.

### Unlock Full `2,441`-Site Commercial Packs (`Parquet` + `CWE-1236 CSV` + `RFC 7946 GeoJSON`)
- **DE+UK Utility BESS Sentinel-2 Snapshot (`€490`, one-time, final price per § 19 UStG):** All `2,441` audited sites (`296.90 GW`) in Parquet, CSV, and GeoJSON with SHA-256 checksums.
- **Institutional EU Phantom-Queue Bundle (`€1,490`, one-time, final price per § 19 UStG):** Full `2,441`-site dataset + `TSO / Bundesland / UK GSP / UK ETYS TO` Phantom-Queue Risk Matrix + `489`-site remaining unmatched diagnostic.
- **Instant Self-Serve Checkout:** [liebreichsoftware.com/cleanview/#pricing](https://liebreichsoftware.com/cleanview/#pricing)

---

## Compliance, Privacy & Mandatory Open-Data Attributions

- **Zero Natural-Person PII:** Strict corporate legal-form allowlist (`226` individual/sole-trader operators redacted in the full dataset; `0` PII in public or paid tables).
- **Zero Contaminated IP:** `0%` OpenStreetMap / ODbL and `0%` ENTSO-E A44 commercial exchange data.
- **Germany (MaStR):** Bundesnetzagentur Marktstammdatenregister (MaStR) — Datenlizenz Deutschland – Namensnennung – Version 2.0 (DL-DE-BY-2.0, https://www.govdata.de/dl-de/by-2-0). Daten wurden bearbeitet/aggregiert.
- **United Kingdom (NESO & OGL v3.0):** Contains data sourced from the NESO Data Portal (Transmission Entry Capacity Register), licensed under the NESO Open Data Licence / OGL v3.0. UK DESNZ REPD & DUKES 5.11 and ONS Index of Place Names (Crown copyright, Open Government Licence v3.0), and SSEN Transmission ETYS 25 Substation Code Index (CC BY 4.0). Zero OpenStreetMap / ODbL.
- **Copernicus Sentinel-2:** Contains modified Copernicus Sentinel data [2026]
