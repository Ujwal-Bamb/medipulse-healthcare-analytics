# Clinical KPI Specification

| KPI Name | Formula / Logic | Grain | Denominator / Edge Case |
| :--- | :--- | :--- | :--- |
| **Top Diagnoses by Encounter** | `DISTINCTCOUNT(Fact_Condition[encounter_id])` grouped by `DESCRIPTION` | Encounter × Condition | Exclude non-clinical findings (`employment`, `review due`) via a flag if presenting disease burden. |
| **Active Chronic Conditions per Patient** | `DIVIDE(CALCULATE(COUNTROWS(Fact_Condition), ISBLANK(Fact_Condition[stop_date])), [Total Unique Patients])` | Patient | `25.1%` of rows have blank `STOP` date (ongoing/chronic). |
| **Total Procedure Volume** | `COUNTROWS(Fact_Procedure)` | Procedure event | `180,579` total events (`0` dup rows). |
| **Total Procedure Base Cost** | `SUM(Fact_Procedure[base_cost])` | Procedure event | `$167,550,180.25` all-time (do not mix directly with `Fact_Claim` billed totals!). |
| **Average Procedure Cost** | `DIVIDE(SUM(Fact_Procedure[base_cost]), COUNTROWS(Fact_Procedure))` | Procedure event | Filter out `0`/blank costs if any. |
| **Medication Dispenses & Spend** | `SUM(Fact_Medication[dispenses])`, `SUM(Fact_Medication[total_cost])` | Medication order | `$165,503,646.73` total cost; note outliers (max `$19.02M` single row!). |
| **Key Vital-Sign Averages (Filtered Obs)** | `AVERAGE(Fact_Observation[value_numeric])` filtered by `CODE` (Systolic BP, Diastolic BP, Pain Score, eGFR) | Observation event | Only numeric `TYPE = 'numeric'` rows; deduplicate `177` exact duplicate rows on ingest. |
| **Payer Coverage Transitions** | `COUNTROWS(Fact_Payer_Transition)` | Coverage interval | Track switches per patient (`1,119` patients, `46,462` intervals). |
