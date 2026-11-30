# MediPulse: Enterprise Data Dictionary
## Warehouse Relational Schema & Entity Specifications

### Table Inventory

| Table Name | Entity Type | Primary Key | Grain | Upstream Source | Target Row Count |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `dim_date` | Dimension | `date_id` | 1 row per calendar day | Generated Range (2015-2026) | 4,383 rows |
| `dim_patient` | Dimension | `patient_id` | 1 row per unique patient | `patients_cleaned.csv` | 1,119 rows |
| `dim_organization` | Dimension | `facility_id` | 1 row per hospital/facility | `organizations_cleaned.csv` | 798 rows |
| `dim_provider` | Dimension | `provider_id` | 1 row per healthcare clinician | `providers_cleaned.csv` | 798 rows |
| `dim_payer` | Dimension | `payer_id` | 1 row per health insurance plan | `payers_cleaned.csv` | 10 rows |
| `dim_department` | Dimension | `department_id` | 1 row per clinical department | `departments.csv` | 10 rows |
| `fact_encounter` | Fact | `encounter_id` | 1 row per patient encounter | `encounters_cleaned.csv` | 64,849 rows |
| `fact_bed_daily` | Fact | `bed_daily_id` | 1 row per facility, unit, date | `fact_bed_daily.csv` | 15,975 rows |
| `fact_claim` | Fact | `claim_id` | 1 row per insurance claim | `claims_cleaned.csv` | 116,427 rows |
| `fact_claim_transaction` | Fact | `transaction_id` | 1 row per payment line item | `claims_transactions_cleaned.csv` | 1,262,456 rows |
| `fact_feedback` | Fact | `feedback_id` | 1 row per completed survey | `fact_feedback.csv` | 6,500 rows |

---

### Dimension Specifications

#### 1. `dim_date` (Calendar Dimension)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `date_id` | DATE | NO | PK | Calendar date in `YYYY-MM-DD` format |
| `day_of_week` | INTEGER | NO | - | Day of week integer (1 = Monday, 7 = Sunday) |
| `day_name` | VARCHAR(10) | NO | - | Full name of weekday (`Monday`, `Tuesday`, etc.) |
| `day_of_month` | INTEGER | NO | - | Day of month (1 to 31) |
| `month_number` | INTEGER | NO | - | Month integer (1 to 12) |
| `month_name` | VARCHAR(10) | NO | - | Month name (`January`, `February`, etc.) |
| `quarter` | INTEGER | NO | - | Calendar quarter (1 to 4) |
| `year` | INTEGER | NO | - | Calendar year (`2015` to `2026`) |
| `is_weekend` | BOOLEAN | NO | - | `TRUE` if Saturday or Sunday; otherwise `FALSE` |

#### 2. `dim_patient` (Patient Dimension)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `patient_id` | VARCHAR(64) | NO | PK | Unique patient UUID from Synthea |
| `birth_date` | DATE | NO | - | Patient date of birth |
| `death_date` | DATE | YES | - | Patient date of death (null if living) |
| `prefix` | VARCHAR(16) | YES | - | Name prefix (`Mr.`, `Ms.`, `Dr.`) |
| `first_name` | VARCHAR(64) | YES | - | Patient given name (masked in production) |
| `last_name` | VARCHAR(64) | YES | - | Patient family name (masked in production) |
| `gender` | VARCHAR(8) | NO | - | Administrative gender (`M`, `F`, `OTHER`) |
| `race` | VARCHAR(32) | YES | - | Self-reported racial demographic |
| `ethnicity` | VARCHAR(32) | YES | - | Self-reported Hispanic/Latino ethnicity |
| `city` | VARCHAR(64) | YES | - | Residential city of patient |
| `state` | VARCHAR(32) | YES | - | Residential state of patient |
| `zip` | VARCHAR(16) | YES | - | Residential ZIP postal code |
| `latitude` | NUMERIC(10, 6) | YES | - | Residence geographic latitude |
| `longitude` | NUMERIC(10, 6) | YES | - | Residence geographic longitude |

#### 3. `dim_organization` (Facility Dimension)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `facility_id` | VARCHAR(64) | NO | PK | Unique organization/facility UUID |
| `facility_name` | VARCHAR(128) | NO | - | Commercial name of hospital or medical center |
| `address` | VARCHAR(128) | YES | - | Street address of the hospital facility |
| `city` | VARCHAR(64) | YES | - | City of hospital facility location |
| `state` | VARCHAR(32) | YES | - | State of hospital facility location |
| `zip` | VARCHAR(16) | YES | - | Facility ZIP postal code |
| `latitude` | NUMERIC(10, 6) | YES | - | Facility geographic latitude |
| `longitude` | NUMERIC(10, 6) | YES | - | Facility geographic longitude |

#### 4. `dim_provider` (Healthcare Provider Dimension)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `provider_id` | VARCHAR(64) | NO | PK | Unique healthcare provider UUID |
| `facility_id` | VARCHAR(64) | YES | FK | References `dim_organization(facility_id)` |
| `provider_name` | VARCHAR(128) | NO | - | Full name of licensed healthcare provider |
| `gender` | VARCHAR(8) | YES | - | Provider gender (`M`, `F`) |
| `speciality` | VARCHAR(64) | YES | - | Clinical specialty (e.g. `General Practice`, `Internal Medicine`) |
| `city` | VARCHAR(64) | YES | - | Provider practice city |
| `state` | VARCHAR(32) | YES | - | Provider practice state |
| `zip` | VARCHAR(16) | YES | - | Provider practice ZIP code |

#### 5. `dim_payer` (Health Insurance Payer Dimension)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `payer_id` | VARCHAR(64) | NO | PK | Unique health insurance payer UUID |
| `payer_name` | VARCHAR(128) | NO | - | Insurance carrier name (e.g. `Medicare`, `Blue Cross`) |
| `ownership` | VARCHAR(64) | YES | - | Operating classification (`Government`, `Private`) |
| `city` | VARCHAR(64) | YES | - | Corporate headquarters city |
| `state_headquartered` | VARCHAR(32) | YES | - | Corporate headquarters state |
| `phone` | VARCHAR(32) | YES | - | Primary payer contact telephone |

#### 6. `dim_department` (Hospital Department Dimension)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `department_id` | VARCHAR(32) | NO | PK | Standardized department code (`DEP_INPATIENT`, `DEP_EMERGENCY`) |
| `department_name` | VARCHAR(64) | NO | - | Clinical specialty name (`Emergency Medicine`, `Cardiology`) |
| `division` | VARCHAR(64) | NO | - | Hospital operating division (`Acute Services`, `Inpatient Medicine`) |
| `has_beds` | BOOLEAN | NO | - | `TRUE` if department maintains overnight inpatient beds |

---

### Fact Specifications

#### 1. `fact_encounter` (Encounter Fact)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `encounter_id` | VARCHAR(64) | NO | PK | Unique encounter UUID from Synthea |
| `patient_id` | VARCHAR(64) | NO | FK | References `dim_patient(patient_id)` |
| `facility_id` | VARCHAR(64) | NO | FK | References `dim_organization(facility_id)` |
| `provider_id` | VARCHAR(64) | YES | FK | References `dim_provider(provider_id)` |
| `payer_id` | VARCHAR(64) | YES | FK | References `dim_payer(payer_id)` |
| `department_id` | VARCHAR(32) | YES | FK | References `dim_department(department_id)` |
| `start_date` | DATE | NO | FK | References `dim_date(date_id)` |
| `stop_date` | DATE | YES | FK | References `dim_date(date_id)` |
| `start_datetime` | TIMESTAMPTZ | NO | - | Exact encounter admission/intake timestamp |
| `stop_datetime` | TIMESTAMPTZ | YES | - | Exact encounter discharge timestamp |
| `encounter_class` | VARCHAR(32) | NO | - | Setting (`ambulatory`, `emergency`, `inpatient`, `urgentcare`, `wellness`) |
| `encounter_code` | VARCHAR(32) | YES | - | SNOMED clinical encounter procedure code |
| `encounter_description` | VARCHAR(256) | YES | - | Text clinical description of visit |
| `base_encounter_cost` | NUMERIC(12, 2) | NO | - | Standard baseline encounter chargemaster rate ($) |
| `total_claim_cost` | NUMERIC(12, 2) | NO | - | Total final billed charges for the encounter ($) |
| `payer_coverage` | NUMERIC(12, 2) | NO | - | Amount covered and reimbursed by insurance ($) |
| `patient_out_of_pocket` | NUMERIC(12, 2) | NO | - | Direct patient copayment/deductible obligation ($) |
| `length_of_stay_hours` | NUMERIC(10, 2) | NO | - | Fractional duration of stay in hours |
| `length_of_stay_days` | NUMERIC(10, 2) | NO | - | Fractional duration of stay in days |

#### 2. `fact_bed_daily` (Daily Bed Utilization Fact)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `bed_daily_id` | VARCHAR(128) | NO | PK | Composite string: `date_id + '_' + facility_id + '_' + department_id` |
| `date_id` | DATE | NO | FK | References `dim_date(date_id)` |
| `facility_id` | VARCHAR(64) | NO | FK | References `dim_organization(facility_id)` |
| `department_id` | VARCHAR(32) | NO | FK | References `dim_department(department_id)` |
| `available_beds` | INTEGER | NO | - | Total staffed, operational bed capacity for the day |
| `occupied_beds` | INTEGER | NO | - | Number of active beds occupied by inpatients |
| `occupancy_rate` | NUMERIC(6, 4) | NO | - | `occupied_beds / available_beds` (Range: `0.0000` to `1.0000`) |

#### 3. `fact_claim` (Insurance Claim Header Fact)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `claim_id` | VARCHAR(64) | NO | PK | Unique insurance claim header UUID |
| `patient_id` | VARCHAR(64) | NO | FK | References `dim_patient(patient_id)` |
| `provider_id` | VARCHAR(64) | YES | FK | References `dim_provider(provider_id)` |
| `primary_payer_id` | VARCHAR(64) | YES | FK | References `dim_payer(payer_id)` |
| `service_date` | DATE | NO | FK | References `dim_date(date_id)` |
| `service_datetime` | TIMESTAMPTZ | NO | - | Date and timestamp of service delivery |
| `total_billed_amount` | NUMERIC(12, 2) | NO | - | Total gross charges submitted on the claim ($) |
| `total_paid_amount` | NUMERIC(12, 2) | NO | - | Net payment received from insurance payer ($) |
| `outstanding_amount` | NUMERIC(12, 2) | NO | - | Remaining un-adjudicated or disputed balance ($) |
| `claim_status` | VARCHAR(32) | NO | - | Adjudication status (`PAID`, `SETTLED`, `OUTSTANDING`, `DENIED`) |

#### 4. `fact_claim_transaction` (Claim Line Event Fact)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `transaction_id` | VARCHAR(64) | NO | PK | Unique transaction / payment line item UUID |
| `claim_id` | VARCHAR(64) | NO | FK | References `fact_claim(claim_id)` |
| `patient_id` | VARCHAR(64) | NO | FK | References `dim_patient(patient_id)` |
| `transaction_datetime` | TIMESTAMPTZ | NO | - | Date and time when payment/adjustment was posted |
| `transaction_date` | DATE | NO | FK | References `dim_date(date_id)` |
| `transaction_type` | VARCHAR(64) | YES | - | Line event type (e.g. `PAYMENT`, `CHARGE`, `ADJUSTMENT`) |
| `amount` | NUMERIC(12, 2) | NO | - | Transaction line amount ($) |
| `method` | VARCHAR(64) | YES | - | Settlement method (e.g. `ELECTRONIC`, `CHECK`) |
| `payments` | NUMERIC(12, 2) | NO | - | Paid credit posted to claim line ($) |
| `outstanding` | NUMERIC(12, 2) | NO | - | Remaining balance on claim line ($) |

#### 5. `fact_feedback` (Patient Experience Survey Fact)
| Column Name | Data Type | Nullable | Key Type | Description / Valid Values |
| :--- | :--- | :--- | :--- | :--- |
| `feedback_id` | VARCHAR(64) | NO | PK | Unique patient survey feedback UUID |
| `encounter_id` | VARCHAR(64) | NO | FK | References `fact_encounter(encounter_id)` (1-to-0..1) |
| `patient_id` | VARCHAR(64) | NO | FK | References `dim_patient(patient_id)` |
| `facility_id` | VARCHAR(64) | NO | FK | References `dim_organization(facility_id)` |
| `department_id` | VARCHAR(32) | NO | FK | References `dim_department(department_id)` |
| `feedback_date` | DATE | NO | FK | References `dim_date(date_id)` |
| `waiting_time_minutes` | INTEGER | NO | - | Clinical delay from arrival to provider exam (min) |
| `satisfaction_score` | INTEGER | NO | - | Likert star rating from `1` (lowest) to `5` (highest) |
| `complaint_category` | VARCHAR(64) | YES | - | Root cause grievance category (null if satisfied) |
