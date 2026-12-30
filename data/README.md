# MediPulse Data Directory Guide

This folder stores cleaned processed datasets and deterministic synthetic extensions used by the MediPulse star schema warehouse and Power BI dashboard. Local raw files and oversized generated artifacts are **excluded from Git** via `.gitignore` to stay within GitHub file-size limits.

## 1. Datasets Tracked in Git

### `data/processed/`
| File | Size | Rows | Used By |
| :--- | ---: | ---: | :--- |
| `patients_cleaned.csv` | 0.40 MB | 1,119 | `Dim_Patient` |
| `organizations_cleaned.csv` | 0.13 MB | 798 | `Dim_Facility` |
| `providers_cleaned.csv` | 0.15 MB | 798 | `Dim_Provider` |
| `payers_cleaned.csv` | < 0.01 MB | 10 | `Dim_Payer` |
| `encounters_cleaned.csv` | 24.33 MB | 64,849 | `Fact_Encounter` |
| `conditions_clinical.csv` | 7.22 MB | 40,636 | `Fact_Condition` (Phase 3A) |
| `procedures_clinical.csv` | 41.99 MB | 180,579 | `Fact_Procedure` (Phase 3A) |
| `medications_clinical.csv` | 14.75 MB | 51,578 | `Fact_Medication` (Phase 3A) |

### `data/synthetic_extensions/` (Deterministic, `seed=42`)
- `departments.csv` (`Dim_Department`, 10 rows)
- `bed_capacity.csv` (facility/unit bed definitions)
- `encounter_department_mapping.csv` (encounter-to-department mapping)
- `fact_bed_daily.csv` (`Fact_Bed_Daily`, 15,975 rows; 3 / 798 facilities, 2024–2026)
- `fact_feedback.csv` (`Fact_Feedback`, 6,500 rows; 513 / 798 facilities, 2023–2026)

## 2. Datasets Excluded from Git (`.gitignore`)

| Path | Local Size | Reason Excluded |
| :--- | ---: | :--- |
| `data/raw/` | > 800 MB | Raw Synthea CSV exports |
| `data/processed/claims_transactions_cleaned.csv` | 246.76 MB | Exceeds GitHub's 100 MB hard file limit |
| `data/processed/claims_cleaned.csv` | 51.63 MB | Exceeds GitHub's 50 MB warning threshold |
| `data/processed/medipulse_warehouse.db` | 34.29 MB | Local SQLite binary database (regenerable) |

> **None of these excluded files are deleted locally.** Power BI Desktop refreshes directly against your local `data/processed/` and `data/synthetic_extensions/` folders.

## 3. How to Obtain or Regenerate Excluded Files

1. **Generate raw Synthea exports** into `data/raw/` (requires Java + `tools/synthea-with-dependencies.jar`):
   ```powershell
   java -jar tools\synthea-with-dependencies.jar -p 1000 -s 42 --exporter.csv.export=true Massachusetts
   ```
   Copy the generated CSVs into `data/raw/`.

2. **Regenerate cleaned core & claims CSVs** (`claims_cleaned.csv`, `claims_transactions_cleaned.csv`):
   ```powershell
   python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/02_data_cleaning.ipynb"
   ```

3. **Regenerate Phase 3A clinical CSVs** (`conditions_clinical.csv`, `procedures_clinical.csv`, `medications_clinical.csv`):
   ```powershell
   python scripts\etl_phase3a_clinical.py
   ```

4. **Rebuild & validate the SQL warehouse** (`medipulse_warehouse.db` or PostgreSQL):
   ```powershell
   python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/05_data_validation_postgresql.ipynb"
   ```
   Or execute `sql/schema.sql` and `sql/data_quality_checks.sql` directly against your PostgreSQL instance.
