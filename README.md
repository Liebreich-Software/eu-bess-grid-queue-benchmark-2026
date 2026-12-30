# EU & UK Utility-Scale BESS Grid Queue Benchmark (`v2.0.0` · `2026`) — Sentinel-2 Phantom-Queue Audit & 100-Site Free Sample

**AI-Cleanview Europa `v2.0.0` Open Benchmark — `2,053` Utility BESS Sites Audited via Copernicus Sentinel-2 L2A (`100.0%` Coverage · `0` STAC Errors · `0` Cloud-Masked · `100`-Site Free Sample · `0` PII · `0` OSM/ODbL · `0` ENTSO-E A44)**

Live interactive explorer, 1080p walkthrough & full `2,053`-site audited datasets (instant Stripe checkout, automated signed download vault, zero sales calls):  
👉 **[https://liebreichsoftware.com/cleanview/#pricing](https://liebreichsoftware.com/cleanview/#pricing)** · 🎬 **[65s 1080p Product Demo](https://liebreichsoftware.com/assets/demos/ai-cleanview-europa-bess.html)**

---

## Headline Empirical Finding (`2,053` Audited DE + UK Utility BESS Sites · `162.66 GW`)

Between **Apr–Oct 2024** (baseline) and **Apr–Oct 2026** (latest), we audited **`1,601` unique spatial clusters (`2,053` utility-scale `>= 1 MW` BESS projects totaling `162.66 GW`)** using season-matched multi-scene Copernicus Sentinel-2 L2A composites (`ΔNDVI`, `ΔNDBI`, **Bare Soil Index `ΔBSI`**, and `SCL=5` bare/built fraction):

| Optical Verification Class | Sites | % of Sites | Capacity (MW) | Capacity (GW) | Market Interpretation |
|---|---:|---:|---:|---:|---|
| **`CONSTRUCTION_SIGNAL`** | **`578`** | **`28.2%`** | **`31,328.3`** | **`31.33 GW`** | Active earthworks / civil construction detected (`495` DE `7.68 GW` + `83` UK `23.65 GW`) |
| **`STABLE_SITE`** | **`966`** | **`47.1%`** | **`102,196.7`** | **`102.20 GW`** | Zero optical earthworks detected — elevated **phantom-queue / stalled risk** (`580` DE `7.62 GW` + `386` UK `94.57 GW`) |
| **`SURFACE_CHANGE_DETECTED`** | `324` | `15.8%` | `19,489.9` | `19.49 GW` | Moderate non-seasonal surface disturbance (`245` DE `2.54 GW` + `79` UK `16.95 GW`) |
| **`VEGETATION_REBOUND_OR_SEASONAL`** | `185` | `9.0%` | `9,649.4` | `9.65 GW` | Seasonal crop/vegetation recovery (`142` DE `1.55 GW` + `43` UK `8.10 GW`) |
| **Total Audited (`v2.0.0`)** | **`2,053`** | **`100.0%`** | **`162,664.3`** | **`162.66 GW`** | **`0` STAC errors · `0` cloud-masked · `1,426` HIGH / `435` MEDIUM / `192` LOW confidence** |

### Germany (`BNetzA MaStR`) vs. Great Britain (`NESO TEC`) Breakdown

| Market & Coordinate Precision | Audited Sites | Audited GW | Active Construction Signals | Stable / Phantom-Risk Rate | Confidence Posture |
|---|---:|---:|---:|---:|---|
| **Germany (`BNetzA MaStR`, `EXACT_UNIT`)** | `1,462` | `19.40 GW` | **`495` (`33.9%` · `7.68 GW`)** | `580` (`39.7%` · `7.62 GW`) | **`1,426` HIGH** · `31` MEDIUM · `5` LOW |
| **Great Britain (`NESO TEC`, `GSP_CENTROID_APPROX`)** | `591` | `143.27 GW` | **`83` (`14.0%` · `23.65 GW`)** | **`386` (`65.3%` · `94.57 GW`)** | `404` MEDIUM · `187` LOW *(capped honestly at substation level)* |

> **Wave-2 UK ETYS Expansion (`+388` UK Sites / `+134.23 GW` Geocoded via Pure `OGL v3.0`):** In addition to the `2,053` sites audited in `v2.0.0`, our pure `OGL v3.0` / `NESO Open Data Licence` geocoder (DESNZ REPD, DESNZ DUKES 5.11, NESO FES/Gnode/tRESP/CM OSGR, ONS IPN — `0%` OSM/ODbL) unlocked **`+388` previously unmatched UK transmission substation projects (`+134.23 GW`, incl. Eggborough, Walpole, Didcot, Brinsworth, Daines)**, lifting geocoded UK coverage to **`979` projects (`277.5 GW`)** and the combined DE+UK pipeline to **`2,441` sites (`296.9 GW`)**.

### Top German Grid Operators & Bundesländer (Audited BESS `>= 1 MW`)

| DE Grid Operator (`grid_node`) | Audited Sites | Audited MW | Construction Signals | Stable / No-Earthworks |
|---|---:|---:|---:|---:|
| **50Hertz Transmission GmbH** | `13` | `4,888.3` | `6` | `5` |
| **Amprion GmbH** | `18` | `2,135.5` | `6` | `7` |
| **Mitteldeutsche Netzgesellschaft Strom mbH (MITNETZ)** | `99` | `1,618.3` | `44` | `20` |
| **Bayernwerk Netz GmbH** | `243` | `1,125.5` | `84` | `82` |
| **Westnetz GmbH** | `107` | `1,074.6` | `48` | `41` |
| **E.DIS Netz GmbH** | `88` | `1,015.9` | `18` | `43` |

### Selected High-Confidence Construction Signals (Corporate Legal Entities Only · `0` PII)

| MaStR ID | Project | MW | Operator | Bundesland | Optical Score | `ΔNDVI` | `ΔBSI` | Epochs |
|---|---|---:|---|---|---:|---:|---:|---|
| `SEE913938308608` | GigaBattery Lippendorf 1000 | `1,000.0` | LEAG Clean Power GmbH | Sachsen | `43.8` | `-0.139` | `+0.084` | `2024-04 -> 2026-04` |
| `SEE988710642065` | GigaBattery Boxberg 1000 | `1,000.0` | LEAG Clean Power GmbH | Sachsen | `29.2` | `-0.123` | `+0.059` | `2024-09 -> 2026-09` |
| `SEE965131234796` | Batteriespeicher Westfalen 3 | `538.0` | RWE Generation SE | Nordrhein-Westfalen | `76.3` | `-0.252` | `+0.180` | `2024-07 -> 2026-08` |
| `SEE973775651954` | Batteriespeicher Gundremmingen 1 | `391.0` | RWE Generation SE | Bayern | `76.3` | `-0.372` | `+0.132` | `2024-09 -> 2026-10` |
| `SEE920963364875` | ECO POWER SIX | `300.0` | ECO POWER SIX GmbH | Baden-Württemberg | `100.0` | `-0.530` | `+0.298` | `2024-08 -> 2026-08` |
| `SEE967459235615` | BESS_Sabel | `210.0` | East Energy PV Wiendorf GmbH & Co.KG | Mecklenburg-Vorpommern | `100.0` | `-0.350` | `+0.385` | `2024-09 -> 2026-09` |
| `SEE933642768734` | ECO POWER FOUR B | `103.4` | ECO POWER FOUR GmbH | Rheinland-Pfalz | `100.0` | `-0.608` | `+0.500` | `2024-08 -> 2026-08` |

---

## Included in This Free Public Sample (`data/` · Strictly `100` Rows)

The full **`2,053`-site** audited tables (Parquet + CWE-1236-safe CSV + RFC 7946 GeoJSON + TSO Phantom-Queue Risk Matrix) are licensed commercially on [liebreichsoftware.com/cleanview/#pricing](https://liebreichsoftware.com/cleanview/#pricing). This repository ships a **strictly `100`-site stratified sample (`60` DE + `40` UK)** plus verified aggregate statistics:

| File | Format | Rows | Purpose |
|---|---|---:|---|
| [`data/sample_100_sites.csv`](data/sample_100_sites.csv) | RFC 4180 CSV (`CWE-1236`-safe) | `100` | Human- & Excel-readable sample (all `66` v2.0 schema columns incl. Sentinel-2 indices & STAC provenance) |
| [`data/sample_100_sites.parquet`](data/sample_100_sites.parquet) | Apache Parquet (`zstd`) | `100` | Columnar sample ready for DuckDB, Polars, Pandas, Databricks & Snowflake |
| [`data/sample_100_sites.json`](data/sample_100_sites.json) | Strict RFC 8259 JSON | `100` | API-ready sample with metadata & attributions |
| [`data/aggregates.json`](data/aggregates.json) | JSON | Summary | Verified `2,053`-site DE + UK Sentinel-2 KPIs, Top-15 signals & Top-30 TSO/region matrix |

### Quickstart Verification (Zero `pip install`)

```bash
python3 scripts/verify_sample.py
sha256sum -c SHA256SUMS.txt
```

```python
import duckdb
df = duckdb.sql("""
  SELECT country, sentinel_status, COUNT(*) AS sites, ROUND(SUM(net_capacity_mw), 1) AS total_mw
  FROM 'data/sample_100_sites.parquet'
  GROUP BY country, sentinel_status
  ORDER BY total_mw DESC
""").df()
print(df)
```

---

## Full Audited Production Datasets (Instant Stripe Checkout — Zero Sales Calls)

| Pack | Price (`§ 19 UStG` Final Price) | Included Deliverables | Instant Checkout |
|---|---:|---|---|
| **DE + UK BESS Queue Snapshot (`v2.0`)** | **`€490`** *(one-time)* | Full **`2,053`-site** Sentinel-2 L2A audited Parquet + CSV + RFC 7946 GeoJSON + `1,467` DE BESS + `2,170` UK NESO TEC + SHA-256 manifest | **[Buy Instantly](https://liebreichsoftware.com/cleanview/#pricing)** |
| **EU Institutional Bundle (`v2.0`)** | **`€1,490`** *(one-time)* | Everything above + full `55,424` DE MaStR `>= 1 MW` utility register + **TSO Phantom-Queue Risk Matrix** + Unmatched Queue Diagnostic + Wave-2 `+388` UK ETYS merge kit + **4 quarterly drops (12 mo)** | **[Buy Instantly](https://liebreichsoftware.com/cleanview/#pricing)** |
| **Team Live Feed** | **`€490 / mo`** *(cancel anytime)* | Full Institutional Bundle immediate download + weekly DE MaStR / bi-weekly UK NESO / monthly Sentinel-2 earthworks change diffs | **[Subscribe Instantly](https://liebreichsoftware.com/cleanview/#pricing)** |

*Final prices pursuant to § 19 UStG (German small-business exemption; no VAT charged). Instant automated Stripe checkout & cryptographically signed download vault — B2B PO / SEPA / XRechnung 3.0 invoice also available at [liebreichsoftware.com/cleanview/#pricing](https://liebreichsoftware.com/cleanview/#pricing).*

---

## Compliance & Mandatory Primary Open-Data Attributions

- **Zero Natural-Person PII:** Strict incorporated/public legal-form allowlist (`GmbH`, `UG`, `AG`, `SE`, `GmbH & Co. KG`, `KG`, `OHG`, `eG`, `KdöR/AöR`, `Ltd/PLC/LLP`); all natural persons / sole traders deterministically redacted (`0` audit violations).
- **Zero Contaminated Sources:** `0%` OpenStreetMap / ODbL and `0%` ENTSO-E A44 commercial power-exchange data.
- **Full Attributions:** See [`OPEN_DATA_LICENSES.txt`](OPEN_DATA_LICENSES.txt) (BNetzA MaStR `DL-DE-BY-2.0`, NESO Data Portal `NESO Open Data Licence / OGL v3.0`, UK DESNZ/ONS `OGL v3.0`, `Contains modified Copernicus Sentinel data [2026]`).

*Independent technical data product by Liebreich Software. Not investment, grid-engineering, or legal advice (`§ 2 RDG`).*
