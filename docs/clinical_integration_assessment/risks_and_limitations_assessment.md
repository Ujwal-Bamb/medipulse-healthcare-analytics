# Clinical Integration Risks & Limitations Assessment

1. **Synthea Cost Double-Counting Risk (CRITICAL):** `procedures.csv` (`$167.55M` `BASE_COST`), `medications.csv` (`$165.50M` `TOTALCOST`), `encounters.csv`, and `claims.csv` (`$163.17M` billed) are **overlapping representations of the same simulated care**, NOT additive revenue streams. Never sum them together.
2. **Non-Clinical Entries in `conditions.csv`:** Top Synthea "conditions" include administrative/social findings (`Medication review due`, `Full-time employment`, `Part-time employment`). Reporting raw top-N without flagging clinical disorders can confuse healthcare reviewers.
3. **`observations.csv` File Size (`144 MB`, `850,540` rows, `177` dup rows):** Loading the full table into Power BI Desktop slows refresh and inflates memory. Filter to key clinical vitals/labs (`Systolic BP`, `Diastolic BP`, `Pain Score`, `eGFR`, `BMI`, `HbA1c`) during ETL and deduplicate the `177` exact duplicate rows.
4. **Medication Cost Outlier:** `medications.csv` has a single-row max `TOTALCOST` of **`$19,024,387.20`** (high-cost chronic biologic/dispense multiplier in Synthea). Always show median/distribution alongside mean/sum.
5. **Nullable `ENCOUNTER` in `observations.csv`:** `31,725` rows (`3.7%`) lack an `ENCOUNTER` ID (patient-level events). Preserve them linked via `Dim_Patient` rather than dropping them with an inner join.
6. **Model Culture (`en-IN`):** Retain `en-IN` culture on any new tables/measures so Power BI Desktop does not throw `PFE_TM_DDL_MODIFIED_CULTURE_OR_COLLATION_AFTER_CHILDREN_CREATION`.
