# MediPulse: Healthcare Intelligence & Hospital Performance Analytics

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat&logo=github)](https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Power BI PBIP](https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20TMDL%20%7C%20PBIR-F2C811?style=flat&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-ANSI%20SQL-4169E1?style=flat&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Dashboard](https://img.shields.io/badge/Dashboard-6%20Pages%20%7C%20147%20Visuals-0F9D91?style=flat)](assets/screenshots/)

---

## 1. Project Overview & Business Problem

Multi-facility hospital networks struggle to connect **clinical activity**, **bed-capacity operations**, **revenue-cycle claims**, and **patient satisfaction** without introducing grain mismatches, double-counting, or opaque data quality gaps.

**MediPulse** solves this with a governed, star-schema healthcare data warehouse and a version-controlled **6-page Power BI Project (`PBIP` / `TMDL` / `PBIR`)** backed by reproducible Python ETL notebooks, PostgreSQL ANSI SQL validation suites, and a dedicated **Data Quality Audit** page.

---

## 2. Dashboard Gallery (6 Full-Page Views)

All six pages share a unified **16:9 (`1440 × 810`)** MediPulse Clinical design system with a dark navy sidebar, teal active-page indicators, soft cool-slate canvas (`#F3F7FB`), and `2016–2026` default analytical windows (preserving authentic pre-2016 Synthea history via slicers).

### Executive Overview
Network scorecard (`2016–2026` default): **48,397** encounters, **1,042** unique patients, **40.3 yrs** average age, **$133.44M** billed/settled claims, and **420** inpatient admissions — with annual trend, encounter mix, age distribution, department volume, and Top 7 facilities.

![MediPulse Executive Overview Dashboard](assets/screenshots/01-executive-overview.png)

### Hospital Operations
Inpatient throughput and bed utilization (`2024–2026` default across 3 monitored bed facilities, `735` beds): **110** admissions, **4.51** days ALOS, **79.62%** bed-weighted occupancy, **150** free beds, **5.66%** 30-day readmission rate, quarterly unit trends, and `2016–2026` admissions vs. discharges.

![MediPulse Hospital Operations Dashboard](assets/screenshots/02-hospital-operations.png)

### Revenue Cycle
Claim-level financial performance (`2016–2026` default): **$133.44M** billed and paid, **$0** balance, **100.00%** net collection ratio, **87,589** discrete claims, and **0.00%** denial rate (Synthea baseline), with annual billing trends, payer volume vs. average claim bubble chart, facility rankings, and US-formatted payer summary.

![MediPulse Revenue Cycle Dashboard](assets/screenshots/03-revenue-cycle.png)

### Patient Experience
Post-encounter satisfaction (`2023–2026` synthetic surveys across **513 / 798** facilities): **6,500** responses, **3.33 / 5.00** avg. satisfaction, **52.78%** positive feedback (4–5 stars), **21.5 min** average clinical wait time, highest/lowest facility benchmarks (`>= 10` responses), distributions, and wait-time vs. satisfaction scatter plot.

![MediPulse Patient Experience Dashboard](assets/screenshots/04-patient-experience.png)

### Data Quality Audit
Automated integrity and coverage governance across **798** unique `facility_id` organizations, separating **203,751** core ops/RCM audited rows from **272,793** clinical extension rows. Displays **8 / 8 PASS** integrity checks (**0** violations, **0** orphans, **0** failed checks), dynamic **REVIEW REQUIRED** coverage status, domain coverage bars, and facility-level audit table.

![MediPulse Data Quality Audit Dashboard](assets/screenshots/05-data-quality-audit.png)

### Clinical Insights
Clinical EHR analytics (`2016–2026` default; all-time: **40,636** conditions, **180,579** procedures, **51,578** medications): **12K** (`11,510`) clinical disorder records, **1,027** distinct patients with disorders, **151K** (`151,123`) procedures, **39K** (`39,200`) medication records, **$48.77M** medication cost (`7` outliers `>$100k` in `2016–2026`; `77` all-time), and **$30.67** median cost — with condition category split, Top 10 disorders/procedures/medications, annual trend, and age/gender demographics.

![MediPulse Clinical Insights Dashboard](assets/screenshots/06-clinical-insights.png)

---

## 3. Key Capabilities

- **Multi-domain analytics** across Operations, Revenue Cycle, Patient Experience, Clinical Insights, and Data Quality.
- **Version-controlled BI** using native `PBIP` / `TMDL` / `PBIR` (`27` TMDL tables incl. auto-date tables, **`191` DAX measures**, **`41` relationships** [`35` active, `6` inactive, `0` bidirectional], **`6` pages**, **`147` visuals**, **`36` wired `PageNavigation` links**).
- **Grain-safe dimensional modeling** with explicit `USERELATIONSHIP` and `CALCULATETABLE` DAX patterns preventing Cartesian blowups and filter-context errors.
- **Transparent synthetic governance** with deterministic (`seed=42`) bed, department, and survey extensions separated from Synthea EHR/claims records.
- **Clear project documentation** covering project overview, business requirements, KPI formulas, data dictionary, lineage, and UAT scenarios in [`docs/`](docs/).

---

## 4. Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **BI & Modeling** | Power BI Desktop (`PBIP`, `TMDL`, `PBIR`), DAX, Power Query (M) |
| **Engineering & EDA** | Python 3.13, pandas, NumPy, SciPy, matplotlib, seaborn, Jupyter |
| **Database & SQL** | PostgreSQL (ANSI SQL), SQLite |
| **Synthetic Data** | Synthea (`seed=42`) + deterministic Python extensions |
| **Validation** | Python JSON Schema (`jsonschema`), SQL integrity checks |

---

## 5. Data Architecture & Star Schema

```mermaid
erDiagram
    Dim_Patient ||--o{ Fact_Encounter : "attends"
    Dim_Facility ||--o{ Fact_Encounter : "hosts"
    Dim_Provider ||--o{ Fact_Encounter : "renders"
    Dim_Payer ||--o{ Fact_Encounter : "covers"
    Dim_Department ||--o{ Fact_Encounter : "assigns"
    Dim_Date ||--o{ Fact_Encounter : "starts on"

    Dim_Date ||--o{ Fact_Bed_Daily : "recorded on"
    Dim_Facility ||--o{ Fact_Bed_Daily : "located at"
    Dim_Department ||--o{ Fact_Bed_Daily : "operates"

    Dim_Patient ||--o{ Fact_Claim : "billed for"
    Dim_Provider ||--o{ Fact_Claim : "submitted by"
    Dim_Payer ||--o{ Fact_Claim : "adjudicated by"
    Dim_Date ||--o{ Fact_Claim : "serviced on"

    Fact_Claim ||--o{ Fact_Claim_Transaction : "generates lines"
    Fact_Encounter ||--o| Fact_Feedback : "generates survey"
    Dim_Patient ||--o{ Fact_Condition : "diagnosed"
    Dim_Patient ||--o{ Fact_Procedure : "undergoes"
    Dim_Patient ||--o{ Fact_Medication : "prescribed"
    Dim_Payer ||--o{ Fact_Medication : "covered by"
```

Core model tables tracked or generated: `Dim_Patient` (`1,119`), `Dim_Facility` (`798`), `Dim_Provider` (`798`), `Dim_Payer` (`10`), `Dim_Department` (`10`), `Dim_Date` (+ 4 role-playing date dims), `Fact_Encounter` (`64,849`), `Fact_Bed_Daily` (`15,975`), `Fact_Feedback` (`6,500`), `Fact_Claim` (`116,427` — regenerated locally, >50 MB), `Fact_Claim_Transaction` (`1,262,456` — regenerated locally, 247 MB), `Fact_Condition` (`40,636`), `Fact_Procedure` (`180,579`), `Fact_Medication` (`51,578`), and 3 DQ catalog tables (`DQ_Check_Catalog`, `DQ_Coverage_Bucket`, `DQ_Domain_Catalog`).

---

## 6. Key KPIs & Business Insights

| Domain | Metric | Default Window | All-Time / Context |
| :--- | :--- | :--- | :--- |
| **Executive** | Total Encounters (`2016–2026`) | **48,397** | 64,849 all-time (`1917+`) |
| **Executive** | Unique Patients (`2016–2026`) | **1,042** | 1,119 all-time |
| **Operations** | Inpatient ALOS (`2024–2026`) | **4.51 days** | 110 inpatient admissions |
| **Operations** | Weighted Bed Occupancy (`2024–2026`) | **79.62%** | 3 / 798 facilities; 735 beds |
| **Operations** | 30-Day Readmission Rate (`2024–2026`) | **5.66%** | 13.45% all-time |
| **Revenue** | Billed = Paid (`2016–2026`) | **$133.44M** | $163.17M all-time (100% settled) |
| **Revenue** | Claim Denial Rate | **0.00%** | 0 denials in Synthea baseline |
| **Experience** | Satisfaction / Positive % (`2023–2026`) | **3.33 / 5** (`52.78%`) | 6,500 surveys (513 / 798 facs) |
| **Experience** | Avg. Clinical Wait Time (`2023–2026`) | **21.5 min** | `Fact_Feedback[waiting_time_minutes]` |
| **Clinical** | Clinical Disorders (`2016–2026`) | **11,510** (`12K`) | 16,227 all-time (39.9% of conditions) |
| **Clinical** | Procedures / Medications (`2016–2026`) | **151,123** / **39,200** | 180,579 / 51,578 all-time |
| **Clinical** | Medication Cost / Median (`2016–2026`) | **$48.77M** / **$30.67** | $165.50M all-time (`77` outliers `>$100k`) |

---

## 7. Data Quality & Clinical Analytics

- **Automated Integrity Suite (Page 5):** 8 dynamic checks covering orphan patient/facility/provider encounters, negative claim costs, out-of-bounds bed occupancy, invalid satisfaction ratings, missing required dates, and invalid encounter chronology — **8 / 8 PASS (`0` violations)** alongside clinical orphan, classification, and cost checks.
- **Population Separation:** Core ops/RCM audited records (**203,751**) and clinical records (**272,793**) are explicitly reported separately.
- **Clinical Classification & Outliers:** Only **38.9%** (`11,510` / `29,606` in `2016–2026`; **39.9%** / `16,227` of `40,636` all-time) of condition rows are clinical disorders; the remainder are social findings (`14,750` all-time), administrative/preventive (`9,226`), or other (`433`). Medication cost is right-skewed by **`77` all-time outliers `>$100k` (`$126.92M`, `76.7%`)** — of which **`7` (`$32.32M`)** occur in `2016–2026` — so **Median Medication Cost (`$30.67`)** is shown alongside total spend.

### Clinical Insights Verified Metrics (`2016-01-01` to `2026-12-04` vs. All-Time)

| Metric | `2016–2026` (Dashboard Default) | All-Time (`1917–2026`) | Notes |
| :--- | ---: | ---: | :--- |
| **Clinical Disorder Records** | **11,510** (`12K` card) | `16,227` | Filtered to `is_clinical_disorder = TRUE` |
| **Patients w/ Clinical Disorders** | **1,027** | `1,110` | Distinct patients (`1,119` across all categories) |
| **Procedure Volume** | **151,123** (`151K` card) | `180,579` | Incl. screenings & assessments |
| **Procedure Base Cost** | **$138,775,661.64** | `$167,550,180.25` | Median `$431.40` (non-additive) |
| **Medication Records** | **39,200** (`39K` card) | `51,578` | Prescription records |
| **Total Medication Cost** | **$48,772,079.92** | `$165,503,646.73` | `7` outliers in window; `77` all-time (non-additive) |
| **Median Medication Cost** | **$30.67** | `$30.67` | Robust to high-cost outliers |

> Regenerate the three clinical CSVs anytime via `python scripts/etl_clinical.py` (see [`scripts/README.md`](scripts/README.md) and [`data/README.md`](data/README.md)).

---

## 8. Repository Structure

```text
medipulse-healthcare-analytics/
├── assets/
│   └── screenshots/                   # 6 full-page Power BI Desktop screenshots
├── data/
│   ├── processed/                     # Cleaned core & clinical CSVs (<50 MB tracked)
│   └── synthetic_extensions/          # Deterministic (seed=42) bed, dept & survey CSVs
├── docs/
│   ├── business_requirements.md       # Stakeholder & functional requirements
│   ├── data_dictionary.md             # Table & column catalog
│   ├── kpi_dictionary.md              # Mathematical KPI definitions
│   ├── project_overview.md            # Executive overview & architecture
│   ├── source_to_target_mapping.md    # ETL lineage rules
│   ├── uat_test_cases.md              # User acceptance scenarios
│   └── user_stories.md                # Agile user stories
├── notebooks/                         # 5 ETL, EDA, KPI & SQL validation notebooks
├── powerbi/
│   └── MediPulse_Dashboard.pbip       # 6-page PBIP project (PBIR + TMDL)
├── scripts/                           # ETL, validator & scripts guide
├── sql/                               # PostgreSQL DDL, DQ checks & business queries
├── .gitignore
├── README.md                          # Project overview, gallery & setup
└── requirements.txt                   # Python dependencies
```

---

## 9. Installation & Setup

```bash
git clone https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git
cd medipulse-healthcare-analytics
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

To regenerate excluded large files (`claims_cleaned.csv`, `claims_transactions_cleaned.csv`, `medipulse_warehouse.db`), follow [`data/README.md`](data/README.md): place Synthea raw CSV exports in `data/raw/` and run `notebooks/02_data_cleaning.ipynb` and `sql/schema.sql`.

---

## 10. Opening & Refreshing the Power BI Project

1. Open `powerbi/MediPulse_Dashboard.pbip` in Power BI Desktop (with `.pbip` preview enabled).
2. Click **Home → Refresh** to load the CSV tables into your local VertiPaq cache.
3. Navigate all **6 pages** via `Ctrl+Click` on the left sidebar (Edit mode) or the bottom page tabs.

---

## 11. Documentation

- **Project Overview & Requirements:** [`docs/project_overview.md`](docs/project_overview.md) · [`docs/business_requirements.md`](docs/business_requirements.md)
- **KPI & Data Dictionaries:** [`docs/kpi_dictionary.md`](docs/kpi_dictionary.md) · [`docs/data_dictionary.md`](docs/data_dictionary.md) · [`docs/source_to_target_mapping.md`](docs/source_to_target_mapping.md)
- **Stories & UAT:** [`docs/user_stories.md`](docs/user_stories.md) · [`docs/uat_test_cases.md`](docs/uat_test_cases.md)
- **Guides:** [`data/README.md`](data/README.md) · [`scripts/README.md`](scripts/README.md) · [`powerbi/MediPulse_Dashboard.pbip`](powerbi/MediPulse_Dashboard.pbip)

---

## 12. Data Limitations & Synthetic-Data Disclaimer

- **Synthetic Data Only:** All patient, clinical, encounter, and claim records come from **Synthea** (not real PHI/PII). Bed capacity, department assignments, and patient satisfaction surveys are deterministic synthetic extensions (`seed=42`).
- **Idealized Claims Baseline:** Synthea closes claims at 100% settlement with **0 denied claims**, so `0.00%` denial rate and `100.00%` collection ratio reflect the source baseline, not real-world RCM performance.
- **Partial Operational Coverage:** Daily bed snapshots cover **3 / 798** facilities (`2024–2026`, excluding `DEP_OBGYN`), and patient surveys cover **513 / 798** facilities (`2023–2026`).
- **Non-Additive Clinical Costs:** `Fact_Procedure[base_cost]` (`$167.55M`), `Fact_Medication[total_cost]` (`$165.50M`), and `Fact_Claim[total_billed_amount]` (`$163.17M`) are distinct, non-additive sources.
- **Deferred Observations:** `observations.csv` (`850,540` rows) is intentionally deferred from the Power BI model to keep cache size and refresh speed practical.
