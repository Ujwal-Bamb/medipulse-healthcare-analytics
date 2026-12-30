# Scripts Directory Guide

| Script | Status | Purpose |
| :--- | :--- | :--- |
| `etl_phase3a_clinical.py` | **Active** | Generates cleaned Phase 3A clinical CSVs (`conditions_clinical.csv`, `procedures_clinical.csv`, `medications_clinical.csv`) from `data/raw/`. |
| `validate_entire_model_and_report.py` | **Active** | Read-only TMDL/PBIR validator checking tables, measures, relationships, field references, and visual boundaries. |
| `build_pbip.py` | Reference (Historical) | Initial PBIP scaffolding script used during early setup. **Do not re-run** against the finalized 6-page dashboard. |
| `build_tmdl.py` | Reference (Historical) | Initial TMDL model generator. Preserved for lineage and reproducibility reference. |
| `generate_all_pbir_visuals.py` | Reference (Historical) | Initial PBIR layout generator. Preserved for lineage reference. |
