# Clinical Relationship Mapping Report

All non-null foreign keys across all 5 raw Synthea clinical datasets were validated against `data/processed/patients_cleaned.csv`, `encounters_cleaned.csv`, and `payers_cleaned.csv`:

| Child Dataset | Foreign Key | Parent Table | Distinct Keys | Null FK Rows | Unmatched Keys | Integrity | Grain Risk |
| :--- | :--- | :--- | ---: | ---: | ---: | :---: | :--- |
| `conditions.csv` | `PATIENT` | `Dim_Patient[patient_id]` | `1,119` | `0` | `0` | **PASS** | 1-to-many |
| `conditions.csv` | `ENCOUNTER` | `Fact_Encounter[encounter_id]` | `26,041` | `0` | `0` | **PASS** | Many conditions per encounter — never sum encounter cost directly through `conditions`! |
| `procedures.csv` | `PATIENT` | `Dim_Patient[patient_id]` | `1,118` | `0` | `0` | **PASS** | 1-to-many |
| `procedures.csv` | `ENCOUNTER` | `Fact_Encounter[encounter_id]` | `46,198` | `0` | `0` | **PASS** | Many procedures per encounter |
| `medications.csv` | `PATIENT` | `Dim_Patient[patient_id]` | `1,102` | `0` | `0` | **PASS** | 1-to-many |
| `medications.csv` | `ENCOUNTER` | `Fact_Encounter[encounter_id]` | `29,787` | `0` | `0` | **PASS** | Many medications per encounter |
| `medications.csv` | `PAYER` | `Dim_Payer[payer_id]` | `10` | `0` | `0` | **PASS** | 1-to-many |
| `observations.csv` | `PATIENT` | `Dim_Patient[patient_id]` | `1,119` | `0` | `0` | **PASS** | 1-to-many |
| `observations.csv` | `ENCOUNTER` | `Fact_Encounter[encounter_id]` | `34,373` | **`31,725` (`3.7%`)** | `0` | **PASS (nullable)** | Handle null `ENCOUNTER` safely (patient-level observations outside an encounter). |
| `payer_transitions.csv` | `PATIENT` | `Dim_Patient[patient_id]` | `1,119` | `0` | `0` | **PASS** | Longitudinal coverage intervals (no `ENCOUNTER` FK). |
| `payer_transitions.csv` | `PAYER` | `Dim_Payer[payer_id]` | `10` | `0` | `0` | **PASS** | 1-to-many |

**Key Architectural Rule:** Never create active bi-directional or fact-to-fact relationships between `Fact_Condition` / `Fact_Procedure` / `Fact_Medication` and `Fact_Encounter` financial totals; link via shared dimensions (`Dim_Patient`, `Dim_Date`, `Dim_Payer`) or **inactive** `encounter_id` relationships activated explicitly via `USERELATIONSHIP` / `TREATAS`.
