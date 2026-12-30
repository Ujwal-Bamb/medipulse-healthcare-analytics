# Phase 3A Technical Documentation — MediPulse Clinical Integration

## 1. Data Sources & ETL Methodology
- **Script:** `scripts/etl_phase3a_clinical.py` (deterministic sorting, UTC ISO date parsing, `QuoteStyle.Csv`, read-only on `data/raw/`).
- **Outputs (`data/processed/`):**
  - `conditions_clinical.csv` (`40,636` rows, `11` cols, `CND_000001`–`CND_040636`, `0` dups).
  - `procedures_clinical.csv` (`180,579` rows, `13` cols, `PRC_000001`–`PRC_180579`, `0` dups, `$167,550,180.25` `base_cost`).
  - `medications_clinical.csv` (`51,578` rows, `17` cols, `MED_000001`–`MED_051578`, `0` dups, `$165,503,646.73` `total_cost`).

## 2. Classification, Financial & Observations Rules
- **Conditions (`40,636` rows, `265` SNOMED-CT codes):** Explicit code-set mapping into `condition_category` (`Clinical Disorder`: `16,227` [39.9%], `Social Finding`: `14,750` [36.3%], `Administrative/Preventive`: `9,226` [22.7%], `Other`: `433` [1.1%]) and boolean `is_clinical_disorder` (`True` iff `Clinical Disorder`).
- **Financial Guardrail:** Claims (`$163.17M` all-time / `$133.44M` `2016–2026`), Procedure `base_cost` (`$167.55M`), and Medication `total_cost` (`$165.50M`) are overlapping Synthea representations and **must never be summed together**.
- **Medication Outliers:** `77` rows `>$100,000` (`$126,915,873.09`, `76.68%` of medication spend, max `$19,024,387.20`) flagged via `is_cost_outlier = True`; raw values preserved (`mean = $3,208.80`, `median = $30.67`).
- **Observations (`observations.csv`, `850,540` rows):** **Deferred — NOT imported.** Future selective ETL must remove only exact full-row duplicates (`177`) and preserve all `31,725` null-`ENCOUNTER` rows linked via `Dim_Patient`.

## 3. Semantic Model, Relationships & Portability
- **Tables:** `21` total (`Fact_Condition`, `Fact_Procedure`, `Fact_Medication` added; `Fact_Observation` not created).
- **Relationships (`30` active, `6` inactive):** Active `Many-to-One` single-direction links to `Dim_Date` and `Dim_Patient` (all 3 facts) + `Dim_Payer` (`Fact_Medication`); **inactive** `Many-to-One` links to `Fact_Encounter[encounter_id]` (zero bidirectional or active fact-to-fact links).
- **Culture:** Preserved exact `en-IN` (`culture: en-IN`, `sourceQueryCulture: en-IN`, `cultures/en-IN.tmdl`).
- **Portability:** All 13 data-loaded TMDL partitions use explicit absolute Windows paths under `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\...`; moving to another machine requires updating the partition root paths before Refresh.
