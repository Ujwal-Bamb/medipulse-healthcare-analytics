# Phase 3A Condition Classification Methodology & Observations Assessment

## 1. Condition Classification Methodology (`conditions_clinical.csv`)
All `40,636` rows (`265` unique SNOMED-CT codes) in `data/raw/conditions.csv` were mapped deterministically via explicit code sets in `scripts/etl_phase3a_clinical.py` (no fuzzy keyword guesses, zero discarded rows).

| `condition_category` | `is_clinical_disorder` | Distinct Codes | Row Count | Share % | Rationale & Examples |
| :--- | :---: | ---: | ---: | ---: | :--- |
| **`Clinical Disorder`** | `True` | `219` | `16,227` | `39.9%` | Confirmed disorders, injuries, morphologic abnormalities, clinical symptoms (`Gingivitis`, `Viral sinusitis`, `Essential hypertension`, `Diabetes mellitus type 2`, `Asthma`, `Prediabetes`, `BMI 30+ - obesity`). |
| **`Social Finding`** | `False` | `20` | `14,750` | `36.3%` | Synthea SDOH module findings (`Stress (finding)`, `Full-time employment`, `Part-time employment`, `Limited social contact`, `Social isolation`, `Housing unsatisfactory`, `Transport problem`). |
| **`Administrative/Preventive`** | `False` | `18` | `9,226` | `22.7%` | Administrative reviews, routine prenatal status, and historical/waitlist situations (`Medication review due (situation)`, `Normal pregnancy`, `History of appendectomy`, `Awaiting transplantation of kidney`). |
| **`Other`** | `False` | `8` | `433` | `1.1%` | Ambiguous, suspected-only, or behavioral findings excluded from confirmed disease burden (`Suspected SARS-CoV-2`, `Suspected prostate/lung cancer`, `Unhealthy alcohol drinking behavior`, `Misuses drugs`, `Smokes tobacco daily`, `Died in hospice`, `Toxoplasma antibody detected`). |
| **Total** | — | **`265`** | **`40,636`** | **`100.0%`** | `0` nulls in either classification column; `100%` consistency verified. |

## 2. Selective `observations.csv` Assessment (Deferred to Later Phase)
Per Phase 3A governance, `data/raw/observations.csv` (`144.02 MB`, `850,540` rows) was **not** imported into Power BI:
- **Exact Duplicates:** `177` exact duplicate rows (`850,363` deduplicated rows); deduplication must remove only exact full-row duplicates, never distinct clinical measurements sharing patient/date/code.
- **Nullable `ENCOUNTER` Handling:** `31,725` rows (`3.7%`) have null `ENCOUNTER` IDs. Future selective ETL must link to `Dim_Patient` (active) and `Fact_Encounter` (inactive/left-preserved), **never** via an inner join that drops patient-level observations.
- **Approved Initial Subset Candidates:** `Systolic Blood Pressure`, `Diastolic Blood Pressure`, `Pain severity - 0-10 verbal numeric rating [Score] - Reported`, `Glomerular filtration rate ... (eGFR)`, `Body mass index (BMI)`, and `Hemoglobin A1c` (LOINC codes to be verified before ETL).
