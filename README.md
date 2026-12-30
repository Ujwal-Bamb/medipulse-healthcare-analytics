# MediPulse Healthcare Analytics

MediPulse is a healthcare analytics project built with Python, PostgreSQL ANSI SQL, Jupyter notebooks, and a version-controlled Power BI Project (`PBIP`, `TMDL`, and `PBIR`). It organizes synthetic electronic health records, insurance claims, daily bed capacity snapshots, patient feedback surveys, and clinical event tables into a star schema warehouse and a six-page Power BI report.

## 1. Project Overview

Multi-facility hospital reporting often combines tables with different grains, such as patient encounters, claim headers, claim line items, daily bed counts, and clinical orders. Joining those tables without explicit grain definitions produces duplicate counts and misleading totals.

MediPulse separates each entity into a dedicated fact or dimension table, enforces single-direction relationships, documents all calculations in DAX and SQL, and includes a dedicated data quality page in the Power BI report.

Deliverables in this repository:
- Cleaned processed datasets and deterministic synthetic extensions.
- Five Jupyter notebooks covering profiling, cleaning, exploratory analysis, KPI calculation, and SQL validation.
- PostgreSQL schema, data quality checks, and business analysis SQL scripts.
- A clinical ETL script (`scripts/etl_clinical.py`) and a static TMDL/PBIR validator (`scripts/validate_entire_model_and_report.py`).
- A six-page Power BI project (`powerbi/MediPulse_Dashboard.pbip`) with 27 TMDL tables (21 model tables and 6 auto-generated date tables), 191 DAX measures, 41 relationships, and 147 visuals.
- Six full-page dashboard screenshots in `assets/screenshots/`.

## 2. Dataset

### Source Data
Core patient, encounter, facility, provider, payer, claim, condition, procedure, and medication data originate from **Synthea** synthetic healthcare records (`seed=42`, Massachusetts cohort). No real patient data is included.

### Synthetic Extensions
Three operational domains not provided by Synthea are generated deterministically (`seed=42`) in `data/synthetic_extensions/`:
- `departments.csv` (10 clinical departments) and `encounter_department_mapping.csv` (encounter-to-department mapping).
- `bed_capacity.csv` and `fact_bed_daily.csv` (15,975 daily snapshots covering 3 of 798 facilities from 2024 to 2026; excludes `DEP_OBGYN`).
- `fact_feedback.csv` (6,500 patient surveys covering 513 of 798 facilities from 2023 to 2026).

### Table Inventory and Git Tracking Status

| File or Folder | Model Table | Rows | Date Range | Git Status |
| :--- | :--- | ---: | :--- | :--- |
| `data/processed/patients_cleaned.csv` | `Dim_Patient` | 1,119 | Static dimension | Tracked (0.40 MB) |
| `data/processed/organizations_cleaned.csv` | `Dim_Facility` | 798 | Static dimension | Tracked (0.13 MB) |
| `data/processed/providers_cleaned.csv` | `Dim_Provider` | 798 | Static dimension | Tracked (0.15 MB) |
| `data/processed/payers_cleaned.csv` | `Dim_Payer` | 10 | Static dimension | Tracked (< 0.01 MB) |
| `data/synthetic_extensions/departments.csv` | `Dim_Department` | 10 | Static dimension | Tracked |
| `data/processed/encounters_cleaned.csv` | `Fact_Encounter` | 64,849 | 1917-10-09 to 2026-12-04 | Tracked (24.33 MB) |
| `data/synthetic_extensions/fact_bed_daily.csv` | `Fact_Bed_Daily` | 15,975 | 2024 to 2026 | Tracked (1.11 MB) |
| `data/synthetic_extensions/fact_feedback.csv` | `Fact_Feedback` | 6,500 | 2023 to 2026 | Tracked (1.18 MB) |
| `data/processed/conditions_clinical.csv` | `Fact_Condition` | 40,636 | 1917-10-10 to 2026-11-30 | Tracked (7.22 MB) |
| `data/processed/procedures_clinical.csv` | `Fact_Procedure` | 180,579 | 1942-05-01 to 2026-11-30 | Tracked (41.99 MB) |
| `data/processed/medications_clinical.csv` | `Fact_Medication` | 51,578 | 1917-10-10 to 2026-11-30 | Tracked (14.75 MB) |
| `data/processed/claims_cleaned.csv` | `Fact_Claim` | 116,427 | Historical through 2026 | Excluded (51.63 MB) |
| `data/processed/claims_transactions_cleaned.csv` | `Fact_Claim_Transaction` | 1,262,456 | Historical through 2026 | Excluded (246.76 MB) |
| `data/processed/medipulse_warehouse.db` | Local SQLite copy | n/a | n/a | Excluded (34.29 MB) |
| `data/raw/` | Raw Synthea CSVs | n/a | n/a | Excluded (> 800 MB) |

`claims_cleaned.csv`, `claims_transactions_cleaned.csv`, and `medipulse_warehouse.db` are excluded from Git due to GitHub file size limits and regenerated locally from `data/raw/`. See [`data/README.md`](data/README.md) for regeneration commands.

## 3. Data Architecture

The semantic model uses a star schema with single-direction cross-filtering (`0` bidirectional relationships). It contains 21 model tables: 5 core dimensions, 4 date dimensions, 8 fact tables, 3 data quality catalog tables (`DQ_Check_Catalog`, `DQ_Coverage_Bucket`, `DQ_Domain_Catalog`), and 1 measure container (`_Measures`). Power BI Desktop also maintains 5 `LocalDateTable_*` tables and 1 `DateTableTemplate_*` table for auto-date handling.

### Table Grains
- `Fact_Encounter`: one row per encounter (`encounter_id`).
- `Fact_Bed_Daily`: one row per facility, department, and day (`bed_daily_id`).
- `Fact_Claim`: one row per claim header (`claim_id`).
- `Fact_Claim_Transaction`: one row per claim transaction line (`transaction_id`).
- `Fact_Feedback`: one row per completed patient survey (`feedback_id`).
- `Fact_Condition`: one row per condition record (`condition_id`).
- `Fact_Procedure`: one row per procedure record (`procedure_id`).
- `Fact_Medication`: one row per medication record (`medication_id`).

### Role-Playing Date Dimensions
- `Dim_Date`: primary calendar linked actively to `Fact_Encounter[start_date]`, `Fact_Bed_Daily[date_id]`, `Fact_Claim[service_date]`, `Fact_Feedback[feedback_date]`, `Fact_Claim_Transaction[transaction_date]`, `Fact_Condition[start_date]`, `Fact_Procedure[start_date]`, and `Fact_Medication[start_date]`. Inactive link to `Fact_Encounter[stop_date]`.
- `Dim_Operations_Date`: active link to `Fact_Bed_Daily[date_id]`.
- `Dim_Service_Date`: active links to `Fact_Claim[service_date]` and `Fact_Encounter[start_date]`.
- `Dim_Survey_Date`: active link to `Fact_Feedback[feedback_date]`.

### Relationships (36 Model Relationships: 30 Active, 6 Inactive)

The 6 inactive model relationships prevent ambiguous filter paths and are activated selectively in DAX via `USERELATIONSHIP`:
1. `Fact_Encounter.stop_date -> Dim_Date.Date`
2. `Dim_Provider.facility_id -> Dim_Facility.facility_id`
3. `Fact_Claim_Transaction.claim_id -> Fact_Claim.claim_id`
4. `Fact_Condition.encounter_id -> Fact_Encounter.encounter_id`
5. `Fact_Procedure.encounter_id -> Fact_Encounter.encounter_id`
6. `Fact_Medication.encounter_id -> Fact_Encounter.encounter_id`

The diagram below shows all 36 model relationships matching `relationships.tmdl` (excluding the 5 auto-generated `LocalDateTable_*` links). Dotted lines indicate inactive relationships.

```mermaid
erDiagram
    Dim_Date ||--o{ Fact_Encounter : "start_date (active)"
    Dim_Date ||..o{ Fact_Encounter : "stop_date (inactive)"
    Dim_Date ||--o{ Fact_Bed_Daily : "date_id (active)"
    Dim_Date ||--o{ Fact_Claim : "service_date (active)"
    Dim_Date ||--o{ Fact_Feedback : "feedback_date (active)"
    Dim_Date ||--o{ Fact_Claim_Transaction : "transaction_date (active)"
    Dim_Date ||--o{ Fact_Condition : "start_date (active)"
    Dim_Date ||--o{ Fact_Procedure : "start_date (active)"
    Dim_Date ||--o{ Fact_Medication : "start_date (active)"

    Dim_Operations_Date ||--o{ Fact_Bed_Daily : "date_id (active)"
    Dim_Service_Date ||--o{ Fact_Claim : "service_date (active)"
    Dim_Service_Date ||--o{ Fact_Encounter : "start_date (active)"
    Dim_Survey_Date ||--o{ Fact_Feedback : "feedback_date (active)"

    Dim_Patient ||--o{ Fact_Encounter : "patient_id (active)"
    Dim_Patient ||--o{ Fact_Claim : "patient_id (active)"
    Dim_Patient ||--o{ Fact_Feedback : "patient_id (active)"
    Dim_Patient ||--o{ Fact_Claim_Transaction : "patient_id (active)"
    Dim_Patient ||--o{ Fact_Condition : "patient_id (active)"
    Dim_Patient ||--o{ Fact_Procedure : "patient_id (active)"
    Dim_Patient ||--o{ Fact_Medication : "patient_id (active)"

    Dim_Facility ||--o{ Fact_Encounter : "facility_id (active)"
    Dim_Facility ||--o{ Fact_Bed_Daily : "facility_id (active)"
    Dim_Facility ||--o{ Fact_Feedback : "facility_id (active)"
    Dim_Facility ||..o{ Dim_Provider : "facility_id (inactive)"

    Dim_Department ||--o{ Fact_Encounter : "department_id (active)"
    Dim_Department ||--o{ Fact_Bed_Daily : "department_id (active)"
    Dim_Department ||--o{ Fact_Feedback : "department_id (active)"

    Dim_Provider ||--o{ Fact_Encounter : "provider_id (active)"
    Dim_Provider ||--o{ Fact_Claim : "provider_id (active)"

    Dim_Payer ||--o{ Fact_Encounter : "payer_id (active)"
    Dim_Payer ||--o{ Fact_Claim : "primary_payer_id (active)"
    Dim_Payer ||--o{ Fact_Medication : "payer_id (active)"

    Fact_Claim ||..o{ Fact_Claim_Transaction : "claim_id (inactive)"
    Fact_Encounter ||..o{ Fact_Condition : "encounter_id (inactive)"
    Fact_Encounter ||..o{ Fact_Procedure : "encounter_id (inactive)"
    Fact_Encounter ||..o{ Fact_Medication : "encounter_id (inactive)"
```

Key modeling choices:
- `Dim_Provider.facility_id -> Dim_Facility.facility_id` is inactive to remove the ambiguous path between `Fact_Encounter` and `Dim_Facility`.
- Clinical tables (`Fact_Condition`, `Fact_Procedure`, `Fact_Medication`) connect actively to `Dim_Date` and `Dim_Patient` (and `Dim_Payer` for medications), while their `encounter_id` links to `Fact_Encounter` are inactive. Direct facility or department slicing on clinical counts is not enabled on Page 6.
- `CALCULATETABLE(VALUES(...), REMOVEFILTERS(...))` is used in clinical orphan-key checks to evaluate table-valued reference sets without scalar `CALCULATE` errors.

## 4. Power BI Dashboard

The report (`powerbi/MediPulse_Dashboard.pbip`) contains six 1440x810 pages with 147 visuals and 36 native `PageNavigation` sidebar buttons (6 buttons per page). Pre-2016 Synthea records remain accessible by widening the date slicers.

### Page 1: Executive Overview
- **Purpose:** Network-level summary of patient encounters, demographics, and billed claims.
- **Default date window:** 2016-01-01 to 2026-12-04.
- **KPIs:** Total Encounters, Unique Patients, Average Patient Age, Total Billed Amount, Total Paid Amount, Inpatient Admissions.
- **Visuals:** Annual Patient Admissions Trend (categorical 2016 to 2026), Admissions by Encounter Type, Patients by Age Group, Admissions by Department, Top 7 Facilities by Admissions.

![Executive Overview](assets/screenshots/01-executive-overview.png)

### Page 2: Hospital Operations
- **Purpose:** Inpatient admissions, length of stay, bed capacity, occupancy, and 30-day readmissions.
- **Default date window:** 2024-01-01 to 2026-11-30 (admissions and discharges trend defaults to 2016 to 2026).
- **KPIs:** Inpatient Admissions, Average Length of Stay (ALOS), Bed Occupancy Rate, Available Beds (Free), Total Bed Capacity, 30-Day Readmission Rate.
- **Visuals:** Bed Occupancy Trend by Unit, Bed Utilization by Facility, Inpatient Admissions by Department, Average Length of Stay by Department, Admissions and Discharges Trend, Facility Operational Summary table.

![Hospital Operations](assets/screenshots/02-hospital-operations.png)

### Page 3: Revenue Cycle
- **Purpose:** Claim-level billing, payment settlement, payer mix, and denial monitoring.
- **Default date window:** 2016-01-01 to 2026-11-30.
- **KPIs:** Total Billed Amount, Total Paid Amount, Outstanding Amount, Net Collection Ratio, Total Claims, Claim Denial Rate.
- **Visuals:** Annual Billing Trend (Billed vs. Paid), Claims Volume vs. Average Claim Value scatter chart, Claims Billed by Facility (via `USERELATIONSHIP`), Claims Summary by Payer table (US-style USD formatting).

![Revenue Cycle](assets/screenshots/03-revenue-cycle.png)

### Page 4: Patient Experience
- **Purpose:** Survey satisfaction scores, clinical waiting times, and facility benchmarks.
- **Default date window:** 2023-01-02 to 2026-12-04.
- **KPIs:** Feedback Responses, Average Satisfaction, Positive Feedback % (4 to 5 stars), Average Wait Time (minutes), Highest-Rated Facility (>= 10 responses), Lowest-Rated Facility (>= 10 responses).
- **Visuals:** Quarterly Patient Satisfaction Trend, Satisfaction Score Distribution, Wait Time Distribution, Satisfaction by Department, Wait Time vs. Average Satisfaction scatter chart, Facility Satisfaction Summary table.

![Patient Experience](assets/screenshots/04-patient-experience.png)

### Page 5: Data Quality Audit
- **Purpose:** Separate automated record-integrity testing from operational/survey coverage reporting across 798 unique `facility_id` records.
- **Default date window:** Full historical scope.
- **KPIs:** Total DQ Checks, Passed Checks, Coverage Status, Records Audited (203,751 core operational/RCM rows; 272,793 clinical rows tracked separately), Orphan Records, Failed Checks.
- **Visuals:** Data Quality Violation Breakdown table (8 checks, violations, PASS/FAIL status), Facility Coverage Overview donut chart (798 IDs), Coverage by Data Domain bar chart, Facility-Level Integrity and Coverage Audit table, Missing Bed and Survey Gaps table.

![Data Quality Audit](assets/screenshots/05-data-quality-audit.png)

### Page 6: Clinical Insights
- **Purpose:** Analysis of clinical disorders, procedures, medications, medication costs, and patient demographics.
- **Default date window:** 2016-01-01 to 2026-12-04.
- **KPIs:** Clinical Disorders, Patients with Disorders, Procedure Volume, Medication Records, Medication Cost ($M), Median Medication Cost.
- **Visuals:** Condition Category Breakdown donut chart, Top 10 Clinical Disorders (filtered to `is_clinical_disorder = TRUE`), Top 10 Procedures (cost tooltips), Top 10 Medications (cost tooltips), Annual Clinical Activity Trend (categorical 2016 to 2026), Patients with Disorders by Age and Gender.

![Clinical Insights](assets/screenshots/06-clinical-insights.png)

## 5. Verified Numerical Results

### Executive, Operations, Revenue Cycle, Experience, and Data Quality

| Page | Metric | Default Window Value | All-Time / Notes |
| :--- | :--- | :--- | :--- |
| Executive Overview | Total Encounters | 48,397 (2016 to 2026) | 64,849 all-time |
| Executive Overview | Unique Patients | 1,042 (2016 to 2026) | 1,119 all-time |
| Executive Overview | Average Patient Age | 40.3 yrs (2016 to 2026) | Mean age of active patients |
| Executive Overview | Inpatient Admissions | 420 (2016 to 2026) | 829 all-time |
| Hospital Operations | Inpatient Admissions | 110 (2024 to 2026) | Active filters |
| Hospital Operations | Average Length of Stay (ALOS) | 4.51 days (2024 to 2026) | 4.68 days all-time |
| Hospital Operations | Weighted Bed Occupancy Rate | 79.62% (2024 to 2026) | 3 of 798 facilities; 735 beds |
| Hospital Operations | Available Beds (Free) | 150 (2024 to 2026) | Daily average open beds |
| Hospital Operations | 30-Day Readmission Rate | 5.66% (2024 to 2026) | 13.45% all-time |
| Revenue Cycle | Total Billed / Total Paid | $133.44M / $133.44M (2016 to 2026) | $163.17M all-time (exact match: $133,440,149.27) |
| Revenue Cycle | Total Claims | 87,589 (2016 to 2026) | 116,427 all-time |
| Revenue Cycle | Net Collection Ratio | 100.00% | Paid divided by billed |
| Revenue Cycle | Claim Denial Rate | 0.00% | 0 denied claims in Synthea source |
| Patient Experience | Feedback Responses | 6,500 (2023 to 2026) | 513 of 798 facilities |
| Patient Experience | Average Satisfaction | 3.33 / 5.00 | 1 to 5 Likert scale |
| Patient Experience | Positive Feedback % | 52.78% | 4 to 5 star share |
| Patient Experience | Average Wait Time | 21.5 min | Source column: `waiting_time_minutes` |
| Patient Experience | Highest / Lowest Facility | 4.20 / 5 and 2.09 / 5 | Threshold: >= 10 surveys |
| Data Quality Audit | Automated Integrity Checks | 8 total, 8 passed, 0 failed | 0 orphan records, 0 violations |
| Data Quality Audit | Coverage Status | REVIEW REQUIRED | Partial bed (3/798) and survey (513/798) data |
| Data Quality Audit | Records Audited | 203,751 core rows | 272,793 clinical rows tracked separately |

### Clinical Insights Verified Metrics

| Metric | 2016 to 2026 | All-Time (1917 to 2026) | Notes |
| :--- | ---: | ---: | :--- |
| Clinical disorder records | 11,510 | 16,227 | `is_clinical_disorder = TRUE` (38.9% in window; 39.9% all-time) |
| Patients with clinical disorders | 1,027 | 1,110 | Distinct patients (1,119 across all condition categories) |
| Procedure records | 151,123 | 180,579 | Includes screenings and assessments |
| Procedure base cost | $138,775,661.64 | $167,550,180.25 | Median $431.40; not shown as additive revenue |
| Medication records | 39,200 | 51,578 | Prescription records |
| Total medication cost | $48,772,079.92 | $165,503,646.73 | Right-skewed by outlier records |
| Median medication cost | $30.67 | $30.67 | Robust to high-cost outliers |
| Medication cost outliers above $100,000 | 7 ($32,317,660.24) | 77 ($126,915,873.09) | 70 of 77 outliers occurred before 2016 |

### Non-Additive Cost Separation
`Fact_Procedure[base_cost]` ($167.55M all-time), `Fact_Medication[total_cost]` ($165.50M all-time), and `Fact_Claim[total_billed_amount]` ($163.17M all-time) originate from separate Synthea tables with overlapping clinical and billing events. They represent distinct cost perspectives and must not be added together into a single revenue or total-cost figure.

## 6. Technology Stack

- **Data processing:** Python 3.13, pandas, NumPy, SciPy, matplotlib, seaborn, Jupyter (`jupyter`, `notebook`, `nbconvert`, `ipykernel`), requests.
- **Database and SQL:** PostgreSQL (ANSI SQL), SQLite (local validation), SQLAlchemy, psycopg.
- **Business intelligence:** Power BI Desktop (`PBIP`, `PBIR`, `TMDL`), DAX, Power Query (M).
- **Data modeling:** Star schema dimensional modeling, role-playing date dimensions, single-direction relationships, `USERELATIONSHIP` activation.
- **Validation:** `jsonschema` (`scripts/validate_entire_model_and_report.py`), SQL integrity checks (`sql/data_quality_checks.sql`), Python/SQL parity notebook (`notebooks/05_data_validation_postgresql.ipynb`).

## 7. Repository Structure

```text
medipulse-healthcare-analytics/
├── assets/
│   └── screenshots/              # Six full-page Power BI Desktop PNG screenshots
├── data/
│   ├── processed/                # Cleaned core and clinical CSVs (< 50 MB tracked)
│   ├── synthetic_extensions/     # Deterministic department, bed, and feedback CSVs
│   └── README.md                 # Dataset tracking and regeneration guide
├── docs/
│   ├── business_requirements.md  # Stakeholder, functional, and non-functional requirements
│   ├── data_dictionary.md        # Table and column definitions
│   ├── kpi_dictionary.md         # KPI formulas and grain rules
│   ├── source_to_target_mapping.md # ETL lineage mapping
│   ├── uat_test_cases.md         # User acceptance test cases
│   └── user_stories.md           # Agile user stories
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_exploratory_data_analysis.ipynb
│   ├── 04_healthcare_kpi_business_analysis.ipynb
│   └── 05_data_validation_postgresql.ipynb
├── powerbi/
│   ├── MediPulse_Dashboard.pbip  # PBIR report (6 pages, 147 visuals) and TMDL model (191 measures)
│   └── README.md                 # Opening and refreshing the PBIP project
├── scripts/
│   ├── etl_clinical.py           # Clinical ETL for conditions, procedures, and medications
│   ├── validate_entire_model_and_report.py # Read-only TMDL/PBIR validator
│   └── README.md                 # Script descriptions
├── sql/
│   ├── schema.sql                # PostgreSQL DDL with PKs, FKs, and constraints
│   ├── data_quality_checks.sql   # Automated integrity and range checks
│   └── business_analysis.sql     # KPI and facility analysis queries
├── .gitignore
├── README.md
└── requirements.txt
```

## 8. Setup and Reproduction

### 1. Clone and install dependencies
```bash
git clone https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git
cd medipulse-healthcare-analytics
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Regenerate excluded datasets (optional, requires `data/raw/`)
Tracked CSVs allow opening and refreshing the core clinical and encounter tables directly. To regenerate excluded large files (`claims_cleaned.csv`, `claims_transactions_cleaned.csv`, and `medipulse_warehouse.db`), place Synthea CSV exports into `data/raw/` (instructions in [`data/README.md`](data/README.md)) and run:
```powershell
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/02_data_cleaning.ipynb"
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/05_data_validation_postgresql.ipynb"
```

### 3. Run the clinical ETL script
```powershell
python scripts\etl_clinical.py
```
This reads `data/raw/{conditions,procedures,medications}.csv`, validates foreign keys and classifications, writes `data/processed/{conditions,procedures,medications}_clinical.csv`, and outputs `data/processed/clinical_etl_summary.json`.

### 4. Run static Power BI validation
```powershell
python scripts\validate_entire_model_and_report.py
```
Note: the validator checks TMDL tables, measures, relationships, field references, and visual boundaries against the `2.1.0` visual container schema URL; newer Power BI Desktop saves emit `2.16.0` on chart visuals.

### 5. Open the Power BI project
1. Launch Power BI Desktop with the **Power BI Project (.pbip)** preview feature enabled.
2. Open `powerbi/MediPulse_Dashboard.pbip`.
3. Click **Home > Refresh** to populate your local VertiPaq cache (`.pbi/cache.abf`, ignored by Git).
4. Use `Ctrl+Click` on the left sidebar (in Edit mode) or the bottom tabs to navigate all six pages.

## 9. Known Limitations

- **Synthetic data:** Patient, encounter, claim, condition, procedure, and medication tables are generated by Synthea and do not represent real hospital performance or patient outcomes.
- **Deterministic extensions:** Department assignments, daily bed snapshots, and patient feedback surveys are synthetic Python extensions (`seed=42`).
- **Excluded large files:** `data/raw/`, `claims_cleaned.csv` (51.63 MB), `claims_transactions_cleaned.csv` (246.76 MB), and `medipulse_warehouse.db` (34.29 MB) are excluded from Git and must exist locally to refresh claim tables (`Fact_Claim`, `Fact_Claim_Transaction`) or run the full raw ETL.
- **Partial operational coverage:** `Fact_Bed_Daily` covers 3 of 798 facilities (2024 to 2026, excluding `DEP_OBGYN`). `Fact_Feedback` covers 513 of 798 facilities (2023 to 2026). The Data Quality Audit page reports `REVIEW REQUIRED` for coverage while reporting `PASS` for record integrity.
- **Idealized claims baseline:** Synthea closes all submitted claims at 100% settlement with 0 denied claims, so `100.00%` Net Collection Ratio and `0.00%` Claim Denial Rate reflect source behavior rather than real-world revenue-cycle operations.
- **Inactive relationships:** Six model relationships are inactive to avoid ambiguous filter paths. Measures requiring them must call `USERELATIONSHIP`. Direct facility and department slicing on Page 6 clinical tables is not enabled.
- **Non-clinical condition records:** Only 39.9% of all-time condition rows (38.9% in 2016 to 2026) are classified as `Clinical Disorder`; the remainder are social findings, administrative/preventive items, or other categories.
- **Medication cost outliers:** 77 all-time records above $100,000 account for $126.92M (76.7%) of all-time medication spend. 7 of those outliers ($32.32M) fall within 2016 to 2026.
- **Deferred observations table:** `observations.csv` (850,540 rows) is not imported into the Power BI model to keep refresh times and cache size manageable.
- **Data quality scope:** The 8 automated checks in `DQ_Check_Catalog` evaluate orphan keys, negative encounter costs, bed occupancy bounds, satisfaction rating bounds, missing required dates, and encounter chronology. They do not validate clinical coding accuracy or payer contract rules.
- **Between slicer display:** On some Power BI Desktop builds, a `Between` date slicer may display the earliest dataset date (`09-10-1917`) in its input box even while its saved `objects.general.filter` restricts the visual query to the intended default window (for example, `2016-01-01` to `2026-12-04`).
