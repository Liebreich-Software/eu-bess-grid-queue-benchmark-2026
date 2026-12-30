# EU & UK Utility-Scale BESS Grid Queue Benchmark (`2026`) — Free Sample & Methodology

**AI-Cleanview Europa Open Benchmark Sample (`60` Rows · Parquet / CSV / JSON · `0` PII · `0` OSM/ODbL · `0` ENTSO-E A44)**

Live interactive explorer & full audited datasets (instant Stripe checkout, automated signed download delivery, zero sales calls):  
👉 **[https://liebreichsoftware.com/cleanview/#pricing](https://liebreichsoftware.com/cleanview/#pricing)**

---

## Measured DE + UK Utility-Scale Universe (`>= 1 MW` Floor · Snapshot `2026-12-28`)

Every metric below is derived directly from official primary government registers — zero residential rooftops, zero crowdsourced scrapes, zero commercial power-exchange redistribution:

| Market & Official Register | Utility BESS Universe (`>= 1 MW`) | Valid WGS84 BBox Coords | Unique Spatial Clusters | Missing Coords (`MISSING_COORDS`, Transparently Flagged) | Total Register Coverage (`>= 1 MW`) |
|---|---:|---:|---:|---:|---:|
| **Germany** (BNetzA MaStR) | **`1,467` units** (`19,555.6 MW` · `14,206.3 MW` planned · `56,314.4 MWh`) | `1,462` (`19,397.6 MW`, `99.2%` MW · `EXACT_UNIT`) | `1,396` | `5` (`158.0 MW`) | `55,424` units (`350,972.6 MW`) |
| **Great Britain** (NESO TEC Register) | **`1,463` projects** (`454,489.9 MW`) | `591` (`143,266.6 MW`, `31.5%` MW · `GSP_CENTROID_APPROX`) | `205` | `872` (`311,223.2 MW` at major 400kV/275kV substations) | `2,170` projects (`727,751.9 MW`, Gate 1: `1,003` · Gate 2: `188`) |
| **Combined DE + UK BESS** | **`2,930` projects (`474,045.5 MW`)** | **`2,053` (`162,664.3 MW`)** | **`1,601`** (`-22.0%` spatial dedup) | **`877` (`311,381.2 MW`)** | **`57,594` records** |

### Copernicus Sentinel-2 L2A Optical Construction Verification (Phantom-Queue Audit)
- **Baseline Audited Priority Cohort (`>= 10 MW`):** `100` sites audited · **`98`** two-epoch verified (`ΔNDVI` / `ΔNDBI` via Element84 Earth Search v1 STAC `sentinel-2-l2a` COGs) · **`30`** high construction signals · **`24`** surface changes · **`24`** before/after RGB WebP visual chips.
- **Anti-False-Positive Honesty:** UK Grid Supply Point (`GSP`) centroids cluster multiple projects onto one substation coordinate (e.g., up to `12` projects on a single point), so `coord_precision = GSP_CENTROID_APPROX` caps attribution confidence rather than falsely claiming parcel-level ground truth. Unmatched UK transmission substations (`Eggborough 400kV`, `Walpole 400kV`, `Didcot 400kV`, `Brinsworth 400kV`, `Daines 400kV`) are kept transparently in an unmatched queue rather than guessed.

### Compliance & Clean-IP Guarantees
- **GDPR Legal-Person Allowlist (`0` Personal PII):** Corporate operator names are retained strictly for verified incorporated/public legal forms (`GmbH`, `UG`, `AG`, `SE`, `GmbH & Co. KG`, `KG`, `OHG`, `eG`, `KdöR/AöR`, `Ltd/PLC/LLP`). All natural persons, sole proprietors (`Einzelunternehmen`, `e.K.`, `GbR`), and ambiguous entities (`6,841` DE / `14` UK rows across the full register) are deterministically redacted to `Commercial Operator (Legal Form Redacted)` with `operator_redacted = true`. Zero email, phone, or street-address PII (`0` audit violations across `58,354` rows).
- **Zero Contaminated Sources:** `0` ENTSO-E A44 commercial exchange prices and `0` OpenStreetMap / ODbL attributes merged into any table.

---

## Included in This Free Public Sample (`data/`)

| File | Format | Rows | Purpose |
|---|---|---:|---|
| [`data/cleanview_eu_free_sample.parquet`](data/cleanview_eu_free_sample.parquet) | Apache Parquet | `60` | Columnar sample ready for DuckDB, Polars, Pandas, Databricks & Snowflake |
| [`data/cleanview_eu_free_sample.csv`](data/cleanview_eu_free_sample.csv) | RFC 4180 CSV | `60` | Human- & Excel-readable sample (30 schema columns incl. Sentinel-2 fields & attributions) |
| [`data/cleanview_eu_free_sample.json`](data/cleanview_eu_free_sample.json) | JSON | `60` | Structured API-ready sample with metadata |
| [`data/aggregates.json`](data/aggregates.json) | JSON | Summary | Verified DE + UK technology, regional & Sentinel-2 aggregate KPIs |

### 3-Line Quickstart (DuckDB / Python)

```bash
# Verify checksums, schema & zero email PII using Python stdlib only
python3 scripts/verify_sample.py
sha256sum -c SHA256SUMS.txt
```

```python
import duckdb
df = duckdb.sql("""
  SELECT country, status, COUNT(*) AS projects, ROUND(SUM(net_capacity_mw), 1) AS total_mw
  FROM 'data/cleanview_eu_free_sample.parquet'
  GROUP BY country, status
  ORDER BY total_mw DESC
""").df()
print(df)
```

---

## Full Audited Production Datasets (Instant Stripe Checkout — Zero Sales Calls)

Need all **`1,467` DE BESS units**, all **`2,170` UK NESO TEC queue rows**, all **`55,424` DE MaStR utility units (`>= 1 MW`)**, or Sentinel-2 optical verification + RGB visual chip pairs?

| Pack | Price (`§ 19 UStG` Final Price) | Included Tables & Updates | Instant Self-Serve Checkout |
|---|---:|---|---|
| **DE + UK BESS Queue Snapshot** | **`€490`** *(one-time)* | `1,467` DE BESS + `2,170` UK NESO TEC + `100` Sentinel-2 L2A audits + `24` before/after RGB pairs (Parquet/CSV/JSON ZIP) | **[Buy Instantly](https://liebreichsoftware.com/cleanview/#pricing)** |
| **EU Full Utility Bundle** | **`€1,490`** *(one-time)* | All `55,424` DE MaStR `>= 1 MW` (Wind, Solar, BESS, Thermal, Hydro) + `2,170` UK NESO + Sentinel-2 pack + **4 quarterly drops (12 mo)** | **[Buy Instantly](https://liebreichsoftware.com/cleanview/#pricing)** |
| **Team Live Feed** | **`€490 / mo`** *(cancel anytime)* | Full EU Bundle immediate download + weekly DE MaStR / bi-weekly UK NESO / monthly Sentinel-2 change diffs | **[Subscribe Instantly](https://liebreichsoftware.com/cleanview/#pricing)** |

*Final prices pursuant to § 19 UStG (German small-business exemption; no German VAT charged). Instant automated Stripe checkout & cryptographically signed download vault — optional B2B PO / SEPA / XRechnung 3.0 invoice also available directly on [liebreichsoftware.com/cleanview/#pricing](https://liebreichsoftware.com/cleanview/#pricing).*

---

## Mandatory Primary Open-Data Attributions

Full legal texts in [`OPEN_DATA_LICENSES.txt`](OPEN_DATA_LICENSES.txt):

1. **Germany — Bundesnetzagentur Marktstammdatenregister (MaStR):** Licensed under *Datenlizenz Deutschland – Namensnennung – Version 2.0* ([DL-DE-BY-2.0](https://www.govdata.de/dl-de/by-2-0)). Data has been filtered (`>= 1 MW`), normalized, and GDPR-redacted.
2. **Great Britain — National Energy System Operator (NESO):** Contains data sourced from the NESO Data Portal (Transmission Entry Capacity Register & GB GSP Boundaries), licensed under the NESO Open Data Licence / [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Independent product; neither affiliated with nor endorsed by NESO.
3. **European Union / ESA — Copernicus Sentinel-2:** Contains modified Copernicus Sentinel data `[2026]`, provided under Regulation (EU) 2021/696 and Commission Delegated Regulation (EU) No 1159/2013.

*Independent technical data product by Liebreich Software. Not investment, grid-engineering, or legal advice.*
