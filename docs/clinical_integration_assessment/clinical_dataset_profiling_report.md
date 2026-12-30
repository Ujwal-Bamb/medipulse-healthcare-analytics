# Clinical Dataset Profiling Report (Phase 2)

**Backup created before assessment:** `backups/MediPulse_pre_phase2_20261230_1102/`  
**Scope:** 5 raw Synthea datasets in `data/raw/` (read-only profiling; zero modifications to source CSVs or PBIP).

| Dataset | Size | Rows | Cols | Dup Rows | Date Span | Distinct Patients | Distinct Encounters | Key Highlights |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: | :--- |
| **`conditions.csv`** | 5.63 MB | `40,636` | 7 | `0` | `1917-10-10` → `2026-11-30` | `1,119` | `26,041` | `265` unique codes (`SYSTEM`: SNOMED-CT); `STOP` missing `25.1%` (ongoing/chronic). |
| **`procedures.csv`** | 36.45 MB | `180,579` | 10 | `0` | `1942-05-01` → `2026-11-30` | `1,118` | `46,198` | `361` codes; `BASE_COST` sum **`$167,550,180.25`** (`$0.32`–`$153,179.59`); `REASONCODE` missing `52.6%`. |
| **`medications.csv`** | 12.89 MB | `51,578` | 13 | `0` | `1917-10-10` → `2026-11-30` | `1,102` | `29,787` | `253` RxNorm codes (`265` descriptions); `TOTALCOST` sum **`$165,503,646.73`**, `BASE_COST` sum `$5,461,558.16`; `STOP` missing `5.4%`. |
| **`observations.csv`** | 144.02 MB | `850,540` | 9 | `177` | `1942-05-01` → `2026-11-30` | `1,119` | `34,373` | `280` LOINC codes, `8` categories; `ENCOUNTER` & `CATEGORY` null on **`31,725` rows (`3.7%`)**; `UNITS` null `27.2%`. |
| **`payer_transitions.csv`** | 7.46 MB | `46,462` | 8 | `0` | `1916-08-21` → `2027-11-29` | `1,119` | N/A | `10` payers; `SECONDARY_PAYER` missing `91.8%`; `MEMBERID`/`PLAN_OWNERSHIP`/`OWNER_NAME` missing `27.2%` (self-pay). |

## Top Clinical Values Observed
- **Conditions:** `Medication review due` (`8,027`), `Stress` (`3,188`), `Gingivitis` (`2,985`), `Full-time employment` (`2,896`), `Part-time employment` (`1,815`). *(Note: Synthea mixes clinical disorders with social/administrative findings!)*
- **Procedures:** `Depression screening` (`18,497`), `Assessment of health & social care needs` (`11,091`), `Renal dialysis` (`10,470`), `Medication reconciliation` (`7,608`), `Assessment of substance use` (`7,553`).
- **Medications:** `Epoetin Alfa 4000 UNT/ML` (`9,257`), `lisinopril 10 MG` (`4,811`), `Hydrochlorothiazide 25 MG` (`4,154`), `amLODIPine 2.5 MG` (`3,717`), `insulin isophane/regular` (`3,678`).
- **Observations:** `Pain severity 0-10` (`26,037`), `Systolic BP` (`15,974`), `Diastolic BP` (`15,974`), `eGFR` (`15,958`), `Body Weight` (`15,472`).
