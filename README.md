# MediPulse Healthcare Analytics

Healthcare analytics project using Python, SQL, Power BI, DAX, and a star schema to analyze hospital operations, revenue cycle, patient experience, data quality, and clinical insights.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-ANSI%20SQL-4169E1?style=flat&logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20TMDL%20%7C%20PBIR-F2C811?style=flat&logo=powerbi&logoColor=black)
![Data Model](https://img.shields.io/badge/Model-Star%20Schema-0F9D91?style=flat)

---

## Dashboard Preview

<table>
  <tr>
    <td width="50%" align="center">
      <img src="assets/screenshots/01-executive-overview.png" alt="Executive Overview" width="100%" /><br />
      <strong>1. Executive Overview</strong>
    </td>
    <td width="50%" align="center">
      <img src="assets/screenshots/02-hospital-operations.png" alt="Hospital Operations" width="100%" /><br />
      <strong>2. Hospital Operations</strong>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="assets/screenshots/03-revenue-cycle.png" alt="Revenue Cycle" width="100%" /><br />
      <strong>3. Revenue Cycle</strong>
    </td>
    <td width="50%" align="center">
      <img src="assets/screenshots/04-patient-experience.png" alt="Patient Experience" width="100%" /><br />
      <strong>4. Patient Experience</strong>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="assets/screenshots/05-data-quality-audit.png" alt="Data Quality Audit" width="100%" /><br />
      <strong>5. Data Quality Audit</strong>
    </td>
    <td width="50%" align="center">
      <img src="assets/screenshots/06-clinical-insights.png" alt="Clinical Insights" width="100%" /><br />
      <strong>6. Clinical Insights</strong>
    </td>
  </tr>
</table>

---

## Project Overview

Hospital reporting combines operational, financial, patient-experience, and clinical records stored at different levels of detail. Mixing encounter rows, claim headers, transaction lines, and daily bed counts in one flat table causes duplicate counts and incorrect totals.

MediPulse separates each entity into a star schema warehouse and a six-page Power BI report (`powerbi/MediPulse_Dashboard.pbip`). It analyzes encounters, bed occupancy, claim billing and settlement, patient waiting times and satisfaction, automated data quality checks, and clinical conditions, procedures, and medications.

All data in this repository is synthetic. No real patient information is used.

---

## Dashboard Pages

| Page | Purpose | Default Date Window |
| :--- | :--- | :--- |
| **1. Executive Overview** | Network summary of encounters, unique patients, average age, billed and paid claims, and top facilities. | 2016-01-01 to 2026-12-04 |
| **2. Hospital Operations** | Inpatient admissions, average length of stay, weighted bed occupancy, free beds, and 30-day readmissions. | 2024-01-01 to 2026-11-30 |
| **3. Revenue Cycle** | Claim-level billed and paid amounts, collection ratio, payer breakdown, facility billing, and denial rate. | 2016-01-01 to 2026-11-30 |
| **4. Patient Experience** | Satisfaction scores (1 to 5 scale), positive feedback share, waiting time in minutes, and facility benchmarks (`>= 10` surveys). | 2023-01-02 to 2026-12-04 |
| **5. Data Quality Audit** | Automated integrity checks (`PASS`/`FAIL`), orphan counts, and domain coverage across 798 unique `facility_id` records. | Full historical scope |
| **6. Clinical Insights** | Clinical disorder records, procedures, medications, medication cost distribution, and patient demographics. | 2016-01-01 to 2026-12-04 |

All six pages share a 1440x810 canvas with 147 visuals and 36 native `PageNavigation` sidebar buttons. Pre-2016 Synthea records remain accessible by widening the date slicers.

---

## Dataset

Core EHR, claim, and clinical data come from **Synthea** (`seed=42`, Massachusetts cohort). Three domains not supplied by Synthea (departments, daily bed capacity, and patient feedback) are generated deterministically (`seed=42`) in `data/synthetic_extensions/`.

| Dataset Path | Model Table | Rows | Git Status |
| :--- | :--- | ---: | :--- |
| `data/processed/patients_cleaned.csv` | `Dim_Patient` | 1,119 | Tracked (0.40 MB) |
| `data/processed/organizations_cleaned.csv` | `Dim_Facility` | 798 | Tracked (0.13 MB) |
| `data/processed/providers_cleaned.csv` | `Dim_Provider` | 798 | Tracked (0.15 MB) |
| `data/processed/payers_cleaned.csv` | `Dim_Payer` | 10 | Tracked (< 0.01 MB) |
| `data/synthetic_extensions/departments.csv` | `Dim_Department` | 10 | Tracked |
| `data/processed/encounters_cleaned.csv` | `Fact_Encounter` | 64,849 | Tracked (24.33 MB) |
| `data/synthetic_extensions/fact_bed_daily.csv` | `Fact_Bed_Daily` | 15,975 | Tracked (1.11 MB) |
| `data/synthetic_extensions/fact_feedback.csv` | `Fact_Feedback` | 6,500 | Tracked (1.18 MB) |
| `data/processed/conditions_clinical.csv` | `Fact_Condition` | 40,636 | Tracked (7.22 MB) |
| `data/processed/procedures_clinical.csv` | `Fact_Procedure` | 180,579 | Tracked (41.99 MB) |
| `data/processed/medications_clinical.csv` | `Fact_Medication` | 51,578 | Tracked (14.75 MB) |
| `data/processed/claims_cleaned.csv` | `Fact_Claim` | 116,427 | Excluded (51.63 MB) |
| `data/processed/claims_transactions_cleaned.csv` | `Fact_Claim_Transaction` | 1,262,456 | Excluded (246.76 MB) |
| `data/processed/medipulse_warehouse.db` | Local SQLite DB | n/a | Excluded (34.29 MB) |
| `data/raw/` | Raw Synthea CSVs | n/a | Excluded (> 800 MB) |

See [`data/README.md`](data/README.md) for regeneration commands for excluded files.

---

## Data Model

The semantic model uses a star schema with single-direction cross-filtering (`0` bidirectional relationships). It contains 21 model tables: 5 core dimensions, 4 date dimensions (`Dim_Date`, `Dim_Operations_Date`, `Dim_Service_Date`, `Dim_Survey_Date`), 8 fact tables, 3 data quality catalog tables, and 1 measure table (`_Measures` with 191 DAX measures). Power BI also keeps 6 auto-generated date tables (`5` `LocalDateTable_*` and `1` `DateTableTemplate_*`).

Six model relationships are inactive (dotted lines below) to avoid ambiguous filter paths and are activated selectively using `USERELATIONSHIP`: `Fact_Encounter.stop_date -> Dim_Date.Date`, `Dim_Provider.facility_id -> Dim_Facility.facility_id`, `Fact_Claim_Transaction.claim_id -> Fact_Claim.claim_id`, and `encounter_id` links from `Fact_Condition`, `Fact_Procedure`, and `Fact_Medication` to `Fact_Encounter`.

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

---

## Technology Stack

- **Programming:** Python 3.13, pandas, NumPy, SciPy, matplotlib, seaborn, requests
- **Database and querying:** SQL, PostgreSQL, SQLite, SQLAlchemy, psycopg
- **BI and reporting:** Power BI Desktop (`PBIP`, `PBIR`, `TMDL`), DAX, Power Query (M)
- **Data modeling:** Star schema, fact tables, dimension tables, role-playing date dimensions
- **Data engineering:** ETL (`scripts/etl_clinical.py`), JSON Schema validation (`jsonschema`), SQL data quality checks
- **Project tools:** Git, GitHub, Jupyter Notebook

---

## Verified Results

### Network, Operations, Revenue, Experience, and Data Quality

| Page | Metric | Default Window | All-Time / Notes |
| :--- | :--- | :--- | :--- |
| Executive Overview | Total Encounters | 48,397 (2016 to 2026) | 64,849 all-time |
| Executive Overview | Unique Patients | 1,042 (2016 to 2026) | 1,119 all-time |
| Executive Overview | Average Patient Age | 40.3 yrs | Active patients |
| Hospital Operations | Inpatient Admissions / ALOS | 110 / 4.51 days (2024 to 2026) | 4.68 days all-time |
| Hospital Operations | Weighted Bed Occupancy | 79.62% (2024 to 2026) | 3 of 798 facilities; 735 beds |
| Hospital Operations | 30-Day Readmission Rate | 5.66% (2024 to 2026) | 13.45% all-time |
| Revenue Cycle | Total Billed / Total Paid | $133.44M / $133.44M | $163.17M all-time ($133,440,149.27 exact in window) |
| Revenue Cycle | Total Claims / Denial Rate | 87,589 / 0.00% | 116,427 all-time; 0 denials in Synthea source |
| Patient Experience | Feedback Responses / Avg. Rating | 6,500 / 3.33 of 5.00 | 513 of 798 facilities (2023 to 2026) |
| Patient Experience | Positive Feedback % / Avg. Wait | 52.78% / 21.5 min | `Fact_Feedback[waiting_time_minutes]` |
| Data Quality Audit | Automated Integrity Checks | 8 total, 8 passed, 0 failed | 0 orphan records, 0 violations |
| Data Quality Audit | Coverage / Records Audited | REVIEW REQUIRED / 203,751 core | 272,793 clinical rows tracked separately |

### Clinical Insights (`2016-01-01` to `2026-12-04` vs. All-Time)

| Metric | 2016 to 2026 | All-Time (1917 to 2026) | Notes |
| :--- | ---: | ---: | :--- |
| Clinical disorder records | 11,510 | 16,227 | `is_clinical_disorder = TRUE` (38.9% in window; 39.9% all-time) |
| Patients with clinical disorders | 1,027 | 1,110 | Distinct patients (1,119 across all condition categories) |
| Procedure records | 151,123 | 180,579 | Includes screenings and assessments |
| Procedure base cost | $138,775,661.64 | $167,550,180.25 | Median $431.40; non-additive |
| Medication records | 39,200 | 51,578 | Prescription records |
| Total medication cost | $48,772,079.92 | $165,503,646.73 | Right-skewed by outlier records |
| Median medication cost | $30.67 | $30.67 | Robust to high-cost outliers |
| Medication cost outliers above $100,000 | 7 ($32,317,660.24) | 77 ($126,915,873.09) | 70 of 77 occurred before 2016 |

`Fact_Procedure[base_cost]`, `Fact_Medication[total_cost]`, and `Fact_Claim[total_billed_amount]` come from separate Synthea tables covering overlapping events. They must not be summed together as a single revenue or total-cost metric.

---

## Project Structure

```text
medipulse-healthcare-analytics/
├── assets/screenshots/   # 6 full-page Power BI Desktop PNGs
├── data/                 # processed/, synthetic_extensions/, README.md
├── docs/                 # BRD, KPI/data dictionaries, lineage, stories, UAT
├── notebooks/            # 5 profiling, cleaning, EDA, KPI, and SQL notebooks
├── powerbi/              # MediPulse_Dashboard.pbip, Report/, SemanticModel/, README.md
├── scripts/              # etl_clinical.py, validate_entire_model_and_report.py, README.md
├── sql/                  # schema.sql, data_quality_checks.sql, business_analysis.sql
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Setup and Usage

```bash
git clone https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git
cd medipulse-healthcare-analytics
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

- **Run clinical ETL (requires `data/raw/`):** `python scripts\etl_clinical.py`
- **Run static Power BI validator:** `python scripts\validate_entire_model_and_report.py`
- **Regenerate excluded claims/SQLite files:** follow [`data/README.md`](data/README.md)
- **Open Power BI report:** open [`powerbi/MediPulse_Dashboard.pbip`](powerbi/MediPulse_Dashboard.pbip) in Power BI Desktop and click **Home > Refresh** (see [`powerbi/README.md`](powerbi/README.md)).

---

## Limitations

- All core records are synthetic Synthea outputs, and departments, daily beds, and patient surveys are deterministic synthetic extensions (`seed=42`).
- Excluded large files (`data/raw/`, `claims_cleaned.csv`, `claims_transactions_cleaned.csv`, `medipulse_warehouse.db`) must be regenerated locally to refresh claim tables.
- Daily bed data covers 3 of 798 facilities (`2024 to 2026`, excluding `DEP_OBGYN`). Patient surveys cover 513 of 798 facilities (`2023 to 2026`).
- Synthea closes claims at 100% settlement with 0 denials, so `100.00%` collection and `0.00%` denial rates do not represent real-world billing performance.
- Six relationships are inactive; clinical tables do not have active facility or department filter paths on Page 6.
- `observations.csv` (850,540 rows) is deferred from the Power BI model to keep refresh times and cache size manageable.
- Data quality checks verify structural integrity and value bounds, not clinical coding accuracy or payer contract rules.

---

## Author

**Ujwal Bamb**  
GitHub: [https://github.com/Ujwal-Bamb](https://github.com/Ujwal-Bamb)
