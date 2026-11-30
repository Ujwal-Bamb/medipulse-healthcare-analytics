# MediPulse: Source-to-Target Mapping (STTM) Specification
## Data Ingestion, Transformation & Warehouse ETL Lineage

### 1. Ingestion Architecture & Transformation Protocols
All source data transitions through a disciplined two-stage pipeline:
1. **Raw Ingestion (`data/raw/`):** Direct outputs from the Synthea generation engine.
2. **Hygiene & Feature Engineering (`data/processed/`):** Standardization of ISO dates, casing normalization, financial balance validation, length of stay derivation, and PII masking.
3. **Synthetic Extensions Integration (`data/synthetic_extensions/`):** Injection of deterministic operational capacity, departmental routing, clinical delays, and patient feedback surveys.
4. **Relational Loading (`medipulse.*`):** Insertion into ANSI PostgreSQL dimension and fact tables enforcing primary, foreign, and check constraints.

---

### 2. Dimension Mappings

#### 2.1 `dim_patient`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `patients.csv` | `Id` | `patient_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `patients.csv` | `BIRTHDATE` | `birth_date` | DATE | Cast to ISO DATE (`YYYY-MM-DD`). |
| `patients.csv` | `DEATHDATE` | `death_date` | DATE | Cast to ISO DATE. Nullable if patient living. |
| `patients.csv` | `PREFIX` | `prefix` | VARCHAR(16) | Trim whitespace. |
| `patients.csv` | `FIRST` | `first_name` | VARCHAR(64) | Masked in analytics output (`Jo***`). |
| `patients.csv` | `LAST` | `last_name` | VARCHAR(64) | Masked in analytics output (`Sm***`). |
| `patients.csv` | `GENDER` | `gender` | VARCHAR(8) | Uppercase (`M`, `F`). |
| `patients.csv` | `RACE` | `race` | VARCHAR(32) | Trim whitespace; title case. |
| `patients.csv` | `ETHNICITY` | `ethnicity` | VARCHAR(32) | Trim whitespace; title case. |
| `patients.csv` | `CITY` | `city` | VARCHAR(64) | Trim whitespace. |
| `patients.csv` | `STATE` | `state` | VARCHAR(32) | Standardize US state abbreviation. |
| `patients.csv` | `ZIP` | `zip` | VARCHAR(16) | Standardize 5-digit postal code format. |
| `patients.csv` | `LAT` | `latitude` | NUMERIC(10, 6) | Cast to numeric decimal coordinate. |
| `patients.csv` | `LON` | `longitude` | NUMERIC(10, 6) | Cast to numeric decimal coordinate. |

#### 2.2 `dim_organization`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `organizations.csv` | `Id` | `facility_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `organizations.csv` | `NAME` | `facility_name` | VARCHAR(128) | Trim whitespace. Commercial facility title. |
| `organizations.csv` | `ADDRESS` | `address` | VARCHAR(128) | Trim whitespace. |
| `organizations.csv` | `CITY` | `city` | VARCHAR(64) | Standardize city name. |
| `organizations.csv` | `STATE` | `state` | VARCHAR(32) | Standardize state code. |
| `organizations.csv` | `ZIP` | `zip` | VARCHAR(16) | Format 5-digit postal code. |
| `organizations.csv` | `LAT` | `latitude` | NUMERIC(10, 6) | Geographic decimal latitude. |
| `organizations.csv` | `LON` | `longitude` | NUMERIC(10, 6) | Geographic decimal longitude. |

#### 2.3 `dim_provider`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `providers.csv` | `Id` | `provider_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `providers.csv` | `ORGANIZATION` | `facility_id` | VARCHAR(64) | Foreign key to `dim_organization(facility_id)`. |
| `providers.csv` | `NAME` | `provider_name` | VARCHAR(128) | Trim whitespace. |
| `providers.csv` | `GENDER` | `gender` | VARCHAR(8) | Uppercase (`M`, `F`). |
| `providers.csv` | `SPECIALITY` | `speciality` | VARCHAR(64) | Clinical specialty classification. |
| `providers.csv` | `CITY` | `city` | VARCHAR(64) | Practice city. |
| `providers.csv` | `STATE` | `state` | VARCHAR(32) | Practice state code. |
| `providers.csv` | `ZIP` | `zip` | VARCHAR(16) | Practice postal code. |

#### 2.4 `dim_payer`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `payers.csv` | `Id` | `payer_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `payers.csv` | `NAME` | `payer_name` | VARCHAR(128) | Insurance organization commercial name. |
| `payers.csv` | `OWNERSHIP` | `ownership` | VARCHAR(64) | `Government` vs `Private` classification. |
| `payers.csv` | `CITY` | `city` | VARCHAR(64) | Headquarters city. |
| `payers.csv` | `STATE_HEADQUARTERED` | `state_headquartered` | VARCHAR(32) | Headquarters state code. |
| `payers.csv` | `PHONE` | `phone` | VARCHAR(32) | Standardized contact telephone string. |

#### 2.5 `dim_department`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `departments.csv` | `department_id` | `department_id` | VARCHAR(32) | Direct mapping. Primary Key. |
| `departments.csv` | `department_name` | `department_name` | VARCHAR(64) | Full clinical specialty name. |
| `departments.csv` | `division` | `division` | VARCHAR(64) | Organizational division header. |
| `departments.csv` | `has_beds` | `has_beds` | BOOLEAN | Boolean flag for overnight bed units. |

---

### 3. Fact Mappings

#### 3.1 `fact_encounter`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `encounters.csv` | `Id` | `encounter_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `encounters.csv` | `PATIENT` | `patient_id` | VARCHAR(64) | Foreign key to `dim_patient`. |
| `encounters.csv` | `ORGANIZATION` | `facility_id` | VARCHAR(64) | Foreign key to `dim_organization`. |
| `encounters.csv` | `PROVIDER` | `provider_id` | VARCHAR(64) | Foreign key to `dim_provider`. |
| `encounters.csv` | `PAYER` | `payer_id` | VARCHAR(64) | Foreign key to `dim_payer`. |
| `encounter_department_mapping.csv` | `department_id` | `department_id` | VARCHAR(32) | Foreign key to `dim_department`. |
| `encounters.csv` | `START` | `start_date` | DATE | Cast `START` to ISO DATE (`YYYY-MM-DD`). |
| `encounters.csv` | `STOP` | `stop_date` | DATE | Cast `STOP` to ISO DATE (`YYYY-MM-DD`). |
| `encounters.csv` | `START` | `start_datetime` | TIMESTAMPTZ | Cast ISO-8601 string to timezone-aware timestamp. |
| `encounters.csv` | `STOP` | `stop_datetime` | TIMESTAMPTZ | Cast ISO-8601 string to timezone-aware timestamp. |
| `encounters.csv` | `ENCOUNTERCLASS` | `encounter_class` | VARCHAR(32) | Lowercase standardization (`ambulatory`, `inpatient`, etc.). |
| `encounters.csv` | `CODE` | `encounter_code` | VARCHAR(32) | SNOMED clinical encounter code. |
| `encounters.csv` | `DESCRIPTION` | `encounter_description` | VARCHAR(256) | Cleaned encounter description. |
| `encounters.csv` | `BASE_ENCOUNTER_COST` | `base_encounter_cost` | NUMERIC(12, 2) | Non-negative numeric currency. |
| `encounters.csv` | `TOTAL_CLAIM_COST` | `total_claim_cost` | NUMERIC(12, 2) | Non-negative numeric currency. |
| `encounters.csv` | `PAYER_COVERAGE` | `payer_coverage` | NUMERIC(12, 2) | Non-negative numeric currency. |
| Derived | `TOTAL_CLAIM_COST - PAYER_COVERAGE` | `patient_out_of_pocket` | NUMERIC(12, 2) | Derived: `MAX(0, TOTAL_CLAIM_COST - PAYER_COVERAGE)`. |
| Derived | `(STOP - START) in seconds / 3600` | `length_of_stay_hours` | NUMERIC(10, 2) | Derived stay duration in fractional hours. |
| Derived | `(STOP - START) in seconds / 86400` | `length_of_stay_days` | NUMERIC(10, 2) | Derived stay duration in fractional days. |

#### 3.2 `fact_bed_daily`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| Derived | `date_id + facility_id + department_id` | `bed_daily_id` | VARCHAR(128) | Composite natural grain key. Primary Key. |
| `fact_bed_daily.csv` | `date_id` | `date_id` | DATE | Cast to ISO DATE. FK to `dim_date`. |
| `fact_bed_daily.csv` | `facility_id` | `facility_id` | VARCHAR(64) | Foreign key to `dim_organization`. |
| `fact_bed_daily.csv` | `department_id` | `department_id` | VARCHAR(32) | Foreign key to `dim_department`. |
| `fact_bed_daily.csv` | `available_beds` | `available_beds` | INTEGER | Staffed bed capacity. Check `>= 0`. |
| `fact_bed_daily.csv` | `occupied_beds` | `occupied_beds` | INTEGER | Occupied bed count. Check `<= available_beds`. |
| `fact_bed_daily.csv` | `occupancy_rate` | `occupancy_rate` | NUMERIC(6, 4) | Calculated ratio. Check `BETWEEN 0.0 AND 1.0`. |

#### 3.3 `fact_claim`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `claims.csv` | `Id` | `claim_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `claims.csv` | `PATIENTID` | `patient_id` | VARCHAR(64) | Foreign key to `dim_patient`. |
| `claims.csv` | `PROVIDERID` | `provider_id` | VARCHAR(64) | Foreign key to `dim_provider`. |
| `claims.csv` | `PRIMARYPATIENTINSURANCEID` | `primary_payer_id` | VARCHAR(64) | Foreign key to `dim_payer`. |
| `claims.csv` | `SERVICEDATE` | `service_date` | DATE | Cast to ISO DATE. FK to `dim_date`. |
| `claims.csv` | `SERVICEDATE` | `service_datetime` | TIMESTAMPTZ | Timezone-aware timestamp. |
| Derived | Computed sum | `total_billed_amount` | NUMERIC(12, 2) | Gross charges submitted on claim ($). |
| Derived | Computed sum | `total_paid_amount` | NUMERIC(12, 2) | Total reimbursed cash payment ($). |
| Derived | `billed - paid` | `outstanding_amount` | NUMERIC(12, 2) | Remaining balance on claim ($). |
| Derived | Adjudication logic | `claim_status` | VARCHAR(32) | Categorical status (`PAID`, `OUTSTANDING`, `DENIED`). |

#### 3.4 `fact_claim_transaction`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `claims_transactions.csv` | `ID` | `transaction_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `claims_transactions.csv` | `CLAIMID` | `claim_id` | VARCHAR(64) | Foreign key to `fact_claim`. |
| `claims_transactions.csv` | `PATIENTID` | `patient_id` | VARCHAR(64) | Foreign key to `dim_patient`. |
| `claims_transactions.csv` | `FROMDATE` | `transaction_datetime` | TIMESTAMPTZ | Posting timestamp. |
| `claims_transactions.csv` | `FROMDATE` | `transaction_date` | DATE | Posting calendar date. FK to `dim_date`. |
| `claims_transactions.csv` | `TYPE` | `transaction_type` | VARCHAR(64) | Transaction type classification. |
| `claims_transactions.csv` | `AMOUNT` | `amount` | NUMERIC(12, 2) | Line event amount ($). |
| `claims_transactions.csv` | `METHOD` | `method` | VARCHAR(64) | Settlement payment method. |
| `claims_transactions.csv` | `PAYMENTS` | `payments` | NUMERIC(12, 2) | Line-level payment amount ($). |
| `claims_transactions.csv` | `OUTSTANDING` | `outstanding` | NUMERIC(12, 2) | Line-level outstanding balance ($). |

#### 3.5 `fact_feedback`
| Source File | Source Column | Target Column | Target Data Type | Transformation Logic / Business Rule |
| :--- | :--- | :--- | :--- | :--- |
| `fact_feedback.csv` | `feedback_id` | `feedback_id` | VARCHAR(64) | Direct mapping. Primary Key. |
| `fact_feedback.csv` | `encounter_id` | `encounter_id` | VARCHAR(64) | Foreign key to `fact_encounter` (1-to-0..1). |
| `fact_feedback.csv` | `patient_id` | `patient_id` | VARCHAR(64) | Foreign key to `dim_patient`. |
| `fact_feedback.csv` | `facility_id` | `facility_id` | VARCHAR(64) | Foreign key to `dim_organization`. |
| `fact_feedback.csv` | `department_id` | `department_id` | VARCHAR(32) | Foreign key to `dim_department`. |
| `fact_feedback.csv` | `feedback_date` | `feedback_date` | DATE | Survey date. FK to `dim_date`. |
| `fact_feedback.csv` | `waiting_time_minutes` | `waiting_time_minutes` | INTEGER | Triage waiting delay. Check `>= 0`. |
| `fact_feedback.csv` | `satisfaction_score` | `satisfaction_score` | INTEGER | Likert rating. Check `BETWEEN 1 AND 5`. |
| `fact_feedback.csv` | `complaint_category` | `complaint_category` | VARCHAR(64) | Root grievance reason (nullable if satisfied). |
