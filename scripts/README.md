# Scripts Directory Guide

| Script | Status | Purpose |
| :--- | :--- | :--- |
| `etl_clinical.py` | **Active** | Generates cleaned clinical CSVs (`conditions_clinical.csv`, `procedures_clinical.csv`, `medications_clinical.csv`) from `data/raw/` and writes `data/processed/clinical_etl_summary.json`. |
| `validate_entire_model_and_report.py` | **Active** | Read-only TMDL/PBIR validator checking tables, measures, relationships, field references, and visual boundaries. |

> Historical initial scaffolding scripts (`build_pbip.py`, `build_tmdl.py`, `generate_all_pbir_visuals.py`) were retired on `chore/repository-cleanup`; the live `powerbi/MediPulse_Dashboard.pbip` project (`PBIR` + `TMDL`) is now the single source of truth.
