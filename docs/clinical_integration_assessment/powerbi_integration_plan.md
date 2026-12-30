# Power BI Integration Plan (No Changes Applied Yet)

## Mapping to Existing 5 Pages (Zero Overcrowding)
Keep the existing 5-page executive suite clean and preserve `en-IN` model culture, all `149` measures, `26` relationships, and `DQ` logic. Integrate clinical data via **minimal, high-value additions**:

1. **Page 1 — Executive Overview:** Keep existing KPIs & charts intact; optionally add **Top 5 Clinical Conditions** tooltip or drill-through summary.
2. **Page 2 — Hospital Operations:** Supplement with **Top Inpatient Procedures / Costs** tooltip or compact swap-in table for inpatient acuity context.
3. **Page 3 — Revenue Cycle:** Keep reconciled Synthea claim KPIs intact; add **Payer Transition / Churn** insight as an optional 1-card footnote or **Page 6 (Clinical Insights)** if expanding to 6 pages is approved.
4. **Page 4 — Patient Experience:** Keep synthetic surveys untouched; optionally correlate **Pain Severity (`observations.csv`)** with `satisfaction_score` via `patient_id` (clearly labeled).
5. **Page 5 — Data Quality Audit:** Add row-count & orphan-FK audit entries for any newly integrated clinical fact tables (`Fact_Condition`, `Fact_Procedure`, `Fact_Medication`).

## Recommended Rollout Sequence (Upon Approval)
- **Step 1:** Add cleaned Parquet/CSV outputs in `data/processed/` via a reproducible Python ETL script (deduplicating `177` exact dup rows in `observations.csv`, adding `is_clinical_disorder` flag in `conditions.csv`).
- **Step 2:** Create TMDL tables `Fact_Condition`, `Fact_Procedure`, `Fact_Medication` (and optionally filtered `Fact_Observation_Vitals` + `Fact_Payer_Transition`) with **active `Dim_Date`/`Dim_Patient` links** and **inactive `encounter_id` links**.
- **Step 3:** Add validated DAX measures in `_Measures.tmdl` (new folder `06_Clinical_Insights`).
- **Step 4:** Run `scripts/validate_entire_model_and_report.py` and verify in Power BI Desktop.
