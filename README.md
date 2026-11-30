# MediPulse: Healthcare Intelligence & Hospital Performance Analytics Platform

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat&logo=github)](https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Power BI PBIP](https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20TMDL%20%7C%20PBIR-F2C811?style=flat&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-ANSI%20SQL-4169E1?style=flat&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Schema Compliance](https://img.shields.io/badge/Fabric%20PBIR-2.1.0%20Verified-008080?style=flat)](powerbi/)

MediPulse is an enterprise healthcare analytics platform designed to model, monitor, and optimize clinical, operational, and financial performance across a regional multi-facility hospital network. Built with Python 3.13, PostgreSQL ANSI SQL, and Jupyter notebooks, MediPulse unifies electronic health records (EHR), daily bed capacity snapshots, insurance claim lifecycles, and patient satisfaction surveys into a star schema data warehouse.

---

## 1. Scope & Analytical Domains

The platform monitors performance across three core healthcare domains:
1. **Hospital Operations:** Patient encounter distribution, inpatient length of stay (ALOS), daily bed capacity, occupancy rates, and facility throughput.
2. **Revenue Cycle & Claims:** Gross billed charges, net realized collections, outstanding balances, claim adjudication statuses, denial rates, and patient out-of-pocket liability.
3. **Patient Experience:** Post-encounter satisfaction scores (1-5 Likert stars), clinical waiting times, structured grievances, and the empirical statistical decay of satisfaction per minute of clinical delay.

> [!NOTE]
> **Power BI Implementation Package & Desktop Project:**
> - **Code & Metadata Generation:** **COMPLETED** — Full Power BI Project delivered as `powerbi/MediPulse_Dashboard.pbip` with 22 validated single-direction TMDL relationships (19 active, 3 inactive; 0 ambiguous paths, 0 cycles in `MediPulse_Dashboard.SemanticModel/`), 82 clean DAX measures, and 84 fully populated PBIR visual definitions across all 5 report pages (`MediPulse_Dashboard.Report/definition/pages/`). Configured in a 16:9 widescreen layout (`1280 x 720`) with dedicated Left Vertical Rails (200px wide, brand box, vertical page navigator, 2 vertical context slicers), Top Header Strips (64px, title banner + 3 side-by-side top slicers), unclipped 92px-tall KPI cards (22pt bold callouts, 9pt labels), soft cool-slate canvas background (`#EEF2F6`), and pure white visual cards (`#FFFFFF`). 100% Microsoft Fabric PBIR 2.1.0 schema compliance (84/84 PASS). Complete specifications reside in `powerbi/01_data_model_and_powerquery.md`, `02_dax_measures.dax`, `03_dashboard_layout_and_visual_spec.md`, and `04_powerbi_build_and_reconciliation_checklist.md`.
> - **Power BI Desktop Visual Refresh:** **PENDING MANUAL DESKTOP REFRESH** — Visual canvas rendering and local VertiPaq engine cache population occur upon opening `powerbi/MediPulse_Dashboard.pbip` in Power BI Desktop and executing a model refresh. Any final visual spacing adjustments can be saved directly into `powerbi/MediPulse_Dashboard.pbix`.

---

## 2. Warehouse Architecture & Star Schema

The data warehouse implements a star schema adhering to strict entity grains:

```mermaid
erDiagram
    dim_patient ||--o{ fact_encounter : "attends"
    dim_organization ||--o{ fact_encounter : "hosts"
    dim_provider ||--o{ fact_encounter : "renders"
    dim_payer ||--o{ fact_encounter : "covers"
    dim_department ||--o{ fact_encounter : "assigns"
    dim_date ||--o{ fact_encounter : "starts on"

    dim_date ||--o{ fact_bed_daily : "recorded on"
    dim_organization ||--o{ fact_bed_daily : "located at"
    dim_department ||--o{ fact_bed_daily : "operates"

    dim_patient ||--o{ fact_claim : "billed for"
    dim_provider ||--o{ fact_claim : "submitted by"
    dim_payer ||--o{ fact_claim : "adjudicated by"
    dim_date ||--o{ fact_claim : "serviced on"

    fact_claim ||--o{ fact_claim_transaction : "generates lines"
    dim_patient ||--o{ fact_claim_transaction : "incurs"

    fact_encounter ||--o| fact_feedback : "generates survey"
    dim_patient ||--o{ fact_feedback : "rates"
    dim_organization ||--o{ fact_feedback : "evaluates"
    dim_department ||--o{ fact_feedback : "scores"
    dim_date ||--o{ fact_feedback : "submitted on"
```

### Table Inventory & Defined Grains

| Table | Type | Grain | Primary Key | Row Count | In Git Repo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `dim_patient` | Dimension | One row per unique patient | `patient_id` | 1,119 | Tracked (`patients_cleaned.csv`) |
| `dim_organization` | Dimension | One row per hospital facility | `facility_id` | 798 | Tracked (`organizations_cleaned.csv`) |
| `dim_provider` | Dimension | One row per healthcare clinician | `provider_id` | 798 | Tracked (`providers_cleaned.csv`) |
| `dim_payer` | Dimension | One row per insurance carrier | `payer_id` | 10 | Tracked (`payers_cleaned.csv`) |
| `dim_department` | Dimension | One row per clinical department | `department_id` | 10 | Tracked (`departments.csv`) |
| `dim_date` | Dimension | One row per calendar day | `date_id` | 4,383 | Generated in M / SQL |
| `fact_encounter` | Fact | One row per discrete encounter | `encounter_id` | 64,849 | Tracked (`encounters_cleaned.csv`) |
| `fact_bed_daily` | Fact | One row per facility, unit, day | `bed_daily_id` | 15,975 | Tracked (`fact_bed_daily.csv`) |
| `fact_claim` | Fact | One row per claim header | `claim_id` | 116,427 | Excluded (>50MB, generated via notebook) |
| `fact_claim_transaction` | Fact | One row per payment line item | `transaction_id` | 1,262,456 | Excluded (246MB, generated via notebook) |
| `fact_feedback` | Fact | One row per completed survey | `feedback_id` | 6,500 | Tracked (`fact_feedback.csv`) |

---

## 3. Repository Architecture & Large-Data Policy

To maintain clean source control and adhere to GitHub file size limits (50MB warning threshold, 100MB hard limit):

### Tracked Artifacts
- **Code & Logic:** All 5 Jupyter notebooks (`notebooks/`), ANSI PostgreSQL DDL & validation suites (`sql/`), and automation scripts (`scripts/`).
- **Power BI Implementation Package:** Full `powerbi/MediPulse_Dashboard.pbip` (TMDL model definition, Fabric PBIR visual layouts, and 4 comprehensive markdown/DAX specification guides).
- **Lightweight Datasets:** Cleaned dimension files (`data/processed/*.csv`), encounter records (`encounters_cleaned.csv`, ~24MB), and all synthetic extension files (`data/synthetic_extensions/*.csv`).
- **Documentation & Governance:** `AGENTS.md`, `.agent/rules/`, and 8 full architecture/BA guides in `docs/`.

### Excluded Artifacts (`.gitignore`)
- `tools/synthea-with-dependencies.jar` (187.9 MB binary)
- `output/` (5.2 GB Synthea FHIR & raw CSV output bundles)
- `data/raw/` (832.75 MB raw Synthea tables)
- `data/processed/claims_transactions_cleaned.csv` (246.76 MB — exceeds GitHub 100MB hard limit)
- `data/processed/claims_cleaned.csv` (51.63 MB — exceeds GitHub 50MB warning)
- `data/processed/medipulse_warehouse.db` (34.29 MB SQLite binary database)

### Reproducing Excluded Datasets
1. **Raw Ingestion:** Place Synthea raw CSV exports into `data/raw/` (or generate fresh cohorts using `tools/synthea-with-dependencies.jar -p 1000 -s 42 Massachusetts`).
2. **Cleaning & Transformation:** Run `notebooks/02_data_cleaning.ipynb` to regenerate `claims_cleaned.csv` and `claims_transactions_cleaned.csv`.
3. **Database Population:** Run `notebooks/05_data_validation_postgresql.ipynb` or execute `sql/schema.sql` against your local PostgreSQL or SQLite instance.

---

## 4. Approved Directory Layout

```text
medipulse_healthcare_analytics/
├── .agent/
│   └── rules/
│       └── senior-engineer.md         # Operational, PowerShell, and verification guardrails
├── AGENTS.md                          # Multi-agent data contract and operating standard
├── README.md                          # Project documentation, architecture, and quickstart
├── requirements.txt                   # Production Python package dependencies
├── data/
│   ├── raw/                           # Raw Synthea CSVs (excluded from git)
│   ├── synthetic_extensions/          # 5 validated deterministic synthetic extensions (tracked)
│   │   ├── bed_capacity.csv
│   │   ├── departments.csv
│   │   ├── encounter_department_mapping.csv
│   │   ├── fact_bed_daily.csv
│   │   └── fact_feedback.csv
│   └── processed/                     # Cleaned dimension & encounter datasets (tracked)
├── notebooks/
│   ├── 01_data_understanding.ipynb    # Raw profiling, schemas, dtypes, nulls, keys
│   ├── 02_data_cleaning.ipynb         # Date standardization, derivations, PII masking
│   ├── 03_exploratory_data_analysis.ipynb # 25 structured cross-domain charts
│   ├── 04_healthcare_kpi_business_analysis.ipynb # 10 standardized healthcare KPIs
│   └── 05_data_validation_postgresql.ipynb # Relational warehouse audits & parity suite
├── sql/
│   ├── schema.sql                     # ANSI PostgreSQL DDL with PKs, FKs, check constraints
│   ├── data_quality_checks.sql        # 14 automated integrity, range, and grain tests
│   └── business_analysis.sql          # 9 production KPI and facility scorecard queries
├── powerbi/                           # Production Power BI Implementation Package
│   ├── 01_data_model_and_powerquery.md # Star schema, 22 relationships, Power Query scripts
│   ├── 02_dax_measures.dax            # 63 validated DAX measures across 5 display folders
│   ├── 03_dashboard_layout_and_visual_spec.md # 5-page layout, visual grid, tokens, design system
│   ├── 04_powerbi_build_and_reconciliation_checklist.md # Build sequence & KPI reconciliation table
│   └── MediPulse_Dashboard.pbip       # Version-controlled Power BI Project
│       ├── MediPulse_Dashboard.Report/        # PBIR visual definitions (Fabric 2.1.0)
│       └── MediPulse_Dashboard.SemanticModel/ # TMDL tabular model definitions & relationships
├── docs/
│   ├── PROJECT_PLAN_AND_CHANGES.md    # Live milestone tracker and change audit ledger
│   ├── project_overview.md            # Architectural overview and business case
│   ├── business_requirements.md       # Stakeholder matrix, FRs, and NFRs
│   ├── kpi_dictionary.md              # Complete mathematical specifications for 10 KPIs
│   ├── data_dictionary.md             # Entity and column catalog for all 11 tables
│   ├── source_to_target_mapping.md    # Ingestion, transformation, and ETL lineage rules
│   ├── user_stories.md                # 10 Agile user stories with Gherkin acceptance criteria
│   └── uat_test_cases.md              # 12 verified user acceptance testing scenarios
└── scripts/
    ├── build_pbip.py                  # PBIP structure builder
    ├── build_tmdl.py                  # TMDL model generator
    ├── generate_all_pbir_visuals.py   # PBIR 2.1.0 visual layout generator
    └── validate_entire_model_and_report.py # Schema & model validation script
```

---

## 5. Key Performance Indicator Summary

All KPIs have been calculated directly from verified dataset inspection and confirmed with exact mathematical parity between Python and SQL:

| KPI ID | Metric Name | Category | Verified Value | Target Benchmark |
| :--- | :--- | :--- | :--- | :--- |
| **KPI-01** | Inpatient Average Length of Stay (ALOS) | Operations | **4.68 days** (Median: 2.85 d) | 4.0 - 5.0 days |
| **KPI-02** | Weighted Bed Occupancy Rate (BOR) | Operations | **79.62%** (Congestion >85%: 15.2%) | 75.0% - 82.0% |
| **KPI-03** | Mean Clinical Waiting Time | Experience | **21.5 minutes** (90th Pct: 41.0 min) | < 30.0 minutes |
| **KPI-04** | 30-Day Acute Readmission Rate | Operations | **42.10%** (Emergency/Urgent Care)* | < 12.0% (CMS HRRP) |
| **KPI-05** | Daily Patient Encounter Throughput | Operations | **17.8 encounters/day** | Growth trajectory |
| **KPI-06** | Net Collection Ratio (NCR) | Revenue | **100.00%** ($163.17M collected)** | 95.0% - 98.0% |
| **KPI-07** | Initial Claim Denial Rate | Revenue | **0.00%** (Synthea baseline)*** | < 5.0% |
| **KPI-08** | Patient Financial Liability Share | Revenue | **27.52%** ($43.40M of $157.71M)**** | < 15.0% |
| **KPI-09** | Patient Satisfaction Index (PSI) | Experience | **3.33 / 5.00 stars** (Top-Box: 52.8%) | >= 4.00 stars |
| **KPI-10** | Waiting-Time Rating Decay ($\beta$) | Experience | **-0.015 stars/min** ($r = -0.523$) | $\beta > -0.010$ |

*\* KPI-04 Note: In Synthea-generated cohorts, patients with chronic conditions have tightly clustered encounter trajectories, yielding an empirical acute return rate of 42.10% across sequential visits. This is an artifact of synthetic disease generation, not a real-world clinical quality breakdown.*  
*\*\* KPI-06 Note: Total billed claims ($163,173,915.20) and total paid claims ($163,173,915.20) match 100% because Synthea simulates an idealized billing cycle where all submitted charges are fully reimbursed across the observation window.*  
*\*\*\* KPI-07 Note: Synthea generates closed/billed claims with zero adjudication rejections; the empirical denial rate is 0.00% without fabricating synthetic denials.*  
*\*\*\*\* KPI-08 Note: 27.52% represents the verified empirical out-of-pocket sum ($43,400,887.07) against total encounter costs ($157,712,357.04); an earlier preliminary 18.42% figure reflected an unverified sample approximation.*

---

## 6. Quickstart & Verification Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git
cd medipulse-healthcare-analytics
```

### 2. Set Up Virtual Environment & Dependencies
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Headless Notebook Execution
All notebooks are configured for headless execution and validation:

```powershell
# 1. Data Understanding & Profiling
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/01_data_understanding.ipynb"

# 2. Data Cleaning & Feature Engineering
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/02_data_cleaning.ipynb"

# 3. Exploratory Data Analysis (25 Visualizations)
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/03_exploratory_data_analysis.ipynb"

# 4. Healthcare KPI & Business Analysis (10 Core Metrics)
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/04_healthcare_kpi_business_analysis.ipynb"

# 5. Warehouse Validation & Relational Integrity Suite
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/05_data_validation_postgresql.ipynb"
```

### 4. Power BI Desktop Launch & Refresh
1. Launch Microsoft Power BI Desktop (March 2024 or later with **Power BI Project (.pbip)** feature enabled under *Options > Preview Features*).
2. Open `powerbi/MediPulse_Dashboard.pbip`.
3. In the Home ribbon, click **Refresh** to query the underlying data files and build the local VertiPaq tabular cache.
4. Browse the 5 interactive pages:
   - **Executive Overview**
   - **Hospital Operations & Bed Capacity**
   - **Revenue Cycle & Insurance Claims**
   - **Patient Experience & Wait-Time Impact**
   - **Data Quality & Reconciliation Audit**
5. Save any local layout tweaks or export directly to `MediPulse_Dashboard.pbix` via **File > Save As**.

---

## 7. Verification & Data Quality Audit Results

The automated warehouse verification suite in `notebooks/05_data_validation_postgresql.ipynb` and `sql/data_quality_checks.sql` confirms:
- **Primary Key Uniqueness:** 0 duplicates across all 11 dimension and fact tables (100% PASS).
- **Foreign Key Integrity:** 0 orphan records across encounters, claims, feedback, and daily bed capacity (100% PASS).
- **Physical Bounds:** Zero negative financial amounts; bed occupancy strictly bounded within [0.0, 1.0]; satisfaction scores strictly within [1, 5] (100% PASS).
- **Python-vs-SQL Parity:** Absolute difference of **0.0** across ALOS, Bed Occupancy, Satisfaction, and Billed Claims.
- **TMDL Model Relationships:** 22 single-direction relationships (19 active, 3 inactive) with 0 cycles and 0 ambiguous active filter paths.
- **PBIR Visual Schema:** 84 visual cards across 5 pages validated 100% against Microsoft Fabric PBIR 2.1.0 schema (84 / 84 PASS).
- **Data Quality Automation:** `DQ Overall Test Status` dynamically evaluates all 4 integrity checks and fact row counts to output a verified `PASS` status.
