# Proposed Clinical Semantic Model Diagram

```mermaid
erDiagram
    Dim_Date ||--o{ Fact_Encounter : "start_date (active)"
    Dim_Date ||--o{ Fact_Condition : "start_date (active)"
    Dim_Date ||--o{ Fact_Procedure : "start_date (active)"
    Dim_Date ||--o{ Fact_Medication : "start_date (active)"
    Dim_Date ||--o{ Fact_Observation : "obs_date (active)"
    Dim_Date ||--o{ Fact_Payer_Transition : "start_date (active)"

    Dim_Patient ||--o{ Fact_Encounter : "patient_id"
    Dim_Patient ||--o{ Fact_Condition : "patient_id"
    Dim_Patient ||--o{ Fact_Procedure : "patient_id"
    Dim_Patient ||--o{ Fact_Medication : "patient_id"
    Dim_Patient ||--o{ Fact_Observation : "patient_id"
    Dim_Patient ||--o{ Fact_Payer_Transition : "patient_id"

    Dim_Payer ||--o{ Fact_Medication : "payer_id"
    Dim_Payer ||--o{ Fact_Payer_Transition : "payer_id"

    Dim_Clinical_Code ||--o{ Fact_Condition : "code (SNOMED)"
    Dim_Clinical_Code ||--o{ Fact_Procedure : "code"
    Dim_Clinical_Code ||--o{ Fact_Medication : "code (RxNorm)"
    Dim_Observation_Type ||--o{ Fact_Observation : "code (LOINC)"

    Fact_Encounter ||--o{ Fact_Condition : "encounter_id (inactive)"
    Fact_Encounter ||--o{ Fact_Procedure : "encounter_id (inactive)"
    Fact_Encounter ||--o{ Fact_Medication : "encounter_id (inactive)"
```

## Table Recommendation Matrix
- **Recommend Integrating (Phase 3A — High Value, Compact Size):**
  - `Fact_Condition` (`40,636` rows, 5.6 MB)
  - `Fact_Procedure` (`180,579` rows, 36.5 MB)
  - `Fact_Medication` (`51,578` rows, 12.9 MB)
- **Recommend Integrating Selectively (Phase 3B):**
  - `Fact_Payer_Transition` (`46,462` rows, 7.5 MB) — useful for coverage-churn analytics.
  - `Fact_Observation` (**filtered subset** of key vitals/labs only, e.g., BP, Pain Score, eGFR, BMI, Weight, HbA1c) — importing all `850,540` rows (`144 MB`) bloats `.pbix`/refresh time unnecessarily unless needed.
