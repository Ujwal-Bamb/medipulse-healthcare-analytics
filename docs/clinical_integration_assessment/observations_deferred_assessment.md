# Deferred Observations Assessment (`data/raw/observations.csv`)

**Status:** **DEFERRED — NOT imported into Power BI during Phase 3A.**  
**Source Profile:** `850,540` total rows (`144.02 MB`), **`177` exact full-row duplicates** (`850,363` deduplicated rows), **`31,725` rows (`3.73%`) with null `ENCOUNTER`** (`1942-05-01` → `2026-11-30`).

## 1. Mandatory Future ETL Rules
1. **Exact Full-Row Deduplication Only:** Remove only the `177` exact full-row duplicates. Never collapse distinct clinical measurements that happen to share `PATIENT`, `DATE`, and `CODE`.
2. **Nullable `ENCOUNTER` Preservation:** Never inner-join to `Fact_Encounter` (which would drop `31,725` patient-level observations). Link actively to `Dim_Patient[patient_id]` and `Dim_Date[Date]`, and inactively to `Fact_Encounter[encounter_id]`, adding an `is_encounter_linked` boolean flag.

## 2. Verified LOINC Candidate Subset (Inspected Directly from Source)
| Candidate | Verified LOINC `CODE` | Source `DESCRIPTION` | `UNITS` | Dedup Rows | Range | ETL Caution |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- |
| **Systolic BP** | `8480-6` | Systolic Blood Pressure | `mm[Hg]` | `15,974` | `53.0–181.0` | Clean single code & unit. |
| **Diastolic BP** | `8462-4` | Diastolic Blood Pressure | `mm[Hg]` | `15,974` | `32.0–126.0` | Clean single code & unit. |
| **Pain Score (Primary)** | `72514-3` | Pain severity - 0-10 verbal numeric rating [Score] - Reported | `{score}` | `26,037` | `0.0–10.0` | Two minor variants also exist (`38208-5` [236], `75893-8` [109]); filter explicitly by LOINC. |
| **eGFR** | `33914-3` | Glomerular filtration rate (MDRD)/1.73 sq M | `mL/min`, `mL/min/{1.73_m2}` | `15,958` | `1.0–160.9` | Standardize two equivalent unit labels on ingest. |
| **BMI (Adult Ratio)** | `39156-5` | Body mass index (BMI) [Ratio] | `kg/m2` | `13,619` | `13.4–48.8` | **Exclude `59576-9` (`%` percentile, 2,889 rows)** when computing kg/m² BMI! |
| **Hemoglobin A1c** | `4548-4` | Hemoglobin A1c/Hemoglobin.total in Blood | `%` | `8,037` | `2.3–7.6` | Clean single code & unit. |
