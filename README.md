# MediPulse: Healthcare Intelligence & Hospital Performance Analytics Platform

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat&logo=github)](https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Power BI PBIP](https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20TMDL%20%7C%20PBIR-F2C811?style=flat&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-ANSI%20SQL-4169E1?style=flat&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Dashboard Pages](https://img.shields.io/badge/Dashboard-6%20Pages%20%7C%20147%20Visuals-0F9D91?style=flat)](assets/screenshots/)

MediPulse is an end-to-end healthcare analytics platform designed to monitor, audit, and optimize clinical, operational, financial, and patient-experience performance across a multi-facility regional hospital network. Built with **Python 3.13**, **PostgreSQL ANSI SQL**, **Jupyter Notebooks**, and a version-controlled **Power BI Project (`PBIP` / `TMDL` / `PBIR`)**, MediPulse unifies electronic health records (EHR), daily bed capacity snapshots, insurance claims, patient satisfaction surveys, and clinical conditions/procedures/medications into a governed star schema warehouse.

---

## Dashboard Gallery (Power BI Desktop — 6 Pages)

All six pages render in a unified **16:9 widescreen (`1440 × 810`)** MediPulse Clinical design system with a dark navy left navigation rail, teal active-page indicators, soft slate canvas (`#F3F7FB`), and consistent `2016–2026` default analytical windows (with authentic pre-2016 Synthea history preserved and accessible via slicers).

### 1. Executive Overview
High-level network scorecard (`2016–2026` default window) tracking **48,397** encounters, **1,042** unique patients, **40.3 yrs** average patient age, **$133.44M** billed/settled claims, and **420** inpatient admissions, paired with the categorical annual encounter trend, encounter-type breakdown, age-group distribution, department volume, and Top 7 facilities.

![MediPulse Executive Overview Dashboard](assets/screenshots/01-executive-overview.png)

### 2. Hospital Operations
Inpatient throughput and bed-capacity monitoring (`2024–2026` default window) across the 3 monitored bed facilities (`735` total bed capacity), showing **110** inpatient admissions, **4.51** days ALOS, **79.62%** bed-weighted occupancy, **150** average free beds, **5.66%** 30-day readmission rate, quarterly unit occupancy trends, department ALOS, and the `2016–2026` annual admissions & discharges trend.

![MediPulse Hospital Operations Dashboard](assets/screenshots/02-hospital-operations.png)

### 3. Revenue Cycle
Claim-level financial performance (`2016–2026` default window) displaying **$133.44M** total billed and paid amounts, **$0** net balance, **100.00%** net collection ratio, **87,589** discrete claims, and **0.00%** denial rate (reflecting the idealized Synthea baseline without fabricated denials), with annual billing trends, payer volume-vs-average-claim bubble analysis, facility billing rankings, and US-formatted payer summary table.

![MediPulse Revenue Cycle Dashboard](assets/screenshots/03-revenue-cycle.png)

### 4. Patient Experience
Post-encounter satisfaction analytics (`2023–2026` synthetic survey window; **513 / 798** facilities) covering **6,500** feedback responses, **3.33 / 5.00** average satisfaction, **52.78%** positive feedback (4–5 stars), **21.5 min** average clinical wait time, and highest/lowest-rated facility benchmarks (`>= 10` responses), plus rating/wait-time distributions and a wait-time vs. satisfaction scatter plot.

![MediPulse Patient Experience Dashboard](assets/screenshots/04-patient-experience.png)

### 5. Data Quality Audit
Automated integrity and coverage governance separating **203,751** core operational/RCM audited rows from **272,793** clinical extension rows across **798** unique `facility_id` organizations. Highlights **8 / 8** automated integrity checks passing (**0** violations, **0** orphan records, **0** failed checks), dynamic **REVIEW REQUIRED** coverage status (partial bed/survey coverage), domain coverage bars, and the facility-level integrity & coverage audit table.

![MediPulse Data Quality Audit Dashboard](assets/screenshots/05-data-quality-audit.png)

### 6. Clinical Insights
Phase 3A clinical extension analytics (`2016–2026` default window; **40,636** conditions, **180,579** procedures, **51,578** medications all-time) displaying **12K** (`11,510`) clinical disorder records, **1,027** distinct patients with disorders, **151K** (`151,123`) procedures, **39K** (`39,200`) medication records, **$48.77M** medication cost, and **$30.67** median medication cost (robust to the 77 all-time `>$100k` cost outliers). Includes condition category split, Top 10 clinical disorders, procedures, medications, annual activity trend, and age/gender demographics.

![MediPulse Clinical Insights Dashboard](assets/screenshots/06-clinical-insights.png)

---

## 1. Key Features & Scope

- **Four Analytical Pillars:** Hospital Operations, Revenue Cycle & Claims, Patient Experience, and Clinical Insights — governed by a dedicated **Data Quality Audit** page.
- **Star Schema Discipline:** Strict grain enforcement with single-direction relationships (`0` bidirectional, `0` ambiguous active filter paths) and `USERELATIONSHIP` / `CALCULATETABLE` patterns for cross-domain and data-quality evaluations.
- **Version-Controlled Power BI Project:** Native `PBIP` / `TMDL` / `PBIR` architecture (`27` TMDL tables including `5` auto-generated `LocalDateTable_*` + `1` `DateTableTemplate_*`, **`191` DAX measures**, **`41` relationships** [`35` active, `6` inactive], **`6` pages**, **`147` visuals**, **`36` wired `PageNavigation` buttons**).
- **Transparent Synthetic Extensions:** Deterministic (`seed=42`) bed capacity, department mapping, and patient feedback extensions clearly distinguished from authentic Synthea EHR and claims baselines.
- **Complete Technical Audit Trail:** Full 191-measure verbatim DAX catalog, 119+ visual-to-measure mappings, semantic model inventory, and QA checklists in [`reports/complete_project_audit/`](reports/complete_project_audit/).

---

## 2. Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **BI & Visualization** | Power BI Desktop (`PBIP`, `TMDL`, `PBIR 2.1.0 / 2.16.0`), DAX, Power Query (M) |
| **Data Engineering & EDA** | Python 3.13, pandas, NumPy, Jupyter Notebooks (`nbconvert`) |
| **Database & SQL** | PostgreSQL ANSI SQL, SQLite (local validation warehouse) |
| **Data Generation** | Synthea synthetic EHR generator (`seed=42`) + deterministic Python extensions |
| **Automation & QA** | Custom Python PBIP/TMDL/PBIR builders & JSON Schema validator (`scripts/`) |

---

## 3. Warehouse Architecture & Star Schema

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

    dim_patient ||--o{ fact_condition : "diagnosed"
    dim_date ||--o{ fact_condition : "recorded on"
    dim_patient ||--o{ fact_procedure : "undergoes"
    dim_date ||--o{ fact_procedure : "performed on"
    dim_patient ||--o{ fact_medication : "prescribed"
    dim_payer ||--o{ fact_medication : "covered by"
    dim_date ||--o{ fact_medication : "started on"
```

### Core Table Inventory & Defined Grains

| Table | Type | Grain | Row Count | In Git Repo |
| :--- | :--- | :--- | ---: | :--- |
| `Dim_Patient` | Dimension | One row per unique patient | 1,119 | Tracked (`patients_cleaned.csv`) |
| `Dim_Facility` | Dimension | One row per hospital facility | 798 | Tracked (`organizations_cleaned.csv`) |
| `Dim_Provider` | Dimension | One row per healthcare clinician | 798 | Tracked (`providers_cleaned.csv`) |
| `Dim_Payer` | Dimension | One row per insurance carrier | 10 | Tracked (`payers_cleaned.csv`) |
| `Dim_Department` | Dimension | One row per clinical department | 10 | Tracked (`departments.csv`) |
| `Dim_Date` (+ 4 role-playing) | Dimension | One row per calendar day | — | Generated in M / SQL |
| `Fact_Encounter` | Fact | One row per discrete encounter | 64,849 | Tracked (`encounters_cleaned.csv`, 24.3 MB) |
| `Fact_Bed_Daily` | Fact | One row per facility, unit, day | 15,975 | Tracked (`fact_bed_daily.csv`) |
| `Fact_Claim` | Fact | One row per claim header | 116,427 | Excluded (>50 MB; regenerated via notebook) |
| `Fact_Claim_Transaction` | Fact | One row per payment line item | 1,262,456 | Excluded (246.8 MB; regenerated via notebook) |
| `Fact_Feedback` | Fact | One row per completed survey | 6,500 | Tracked (`fact_feedback.csv`) |
| `Fact_Condition` | Fact | One row per condition record | 40,636 | Tracked (`conditions_clinical.csv`, 7.2 MB) |
| `Fact_Procedure` | Fact | One row per procedure record | 180,579 | Tracked (`procedures_clinical.csv`, 42.0 MB) |
| `Fact_Medication` | Fact | One row per medication record | 51,578 | Tracked (`medications_clinical.csv`, 14.8 MB) |
| `DQ_Check_Catalog` | Audit | One row per automated DQ check | 8 | Inline M `#table` |
| `DQ_Coverage_Bucket` | Audit | One row per facility coverage tier | 5 | Inline M `#table` |
| `DQ_Domain_Catalog` | Audit | One row per audited data domain | 3 | Inline M `#table` |

> **Analytical Guardrails:** `Fact_Procedure[base_cost]` (`$167.55M`), `Fact_Medication[total_cost]` (`$165.50M`), and `Fact_Claim[total_billed_amount]` (`$163.17M`) represent **separate, non-additive** sources and are never summed together as revenue. `observations.csv` (`850,540` rows) remains intentionally deferred.

---

## 4. Repository Structure

```text
medipulse_healthcare_analytics/
├── .agent/rules/                      # Engineering, PowerShell & verification guardrails
├── assets/
│   └── screenshots/                   # 6 full-page Power BI Desktop screenshots (tracked)
│       ├── 01-executive-overview.png
│       ├── 02-hospital-operations.png
│       ├── 03-revenue-cycle.png
│       ├── 04-patient-experience.png
│       ├── 05-data-quality-audit.png
│       └── 06-clinical-insights.png
├── data/
│   ├── raw/                           # Raw Synthea CSVs (ignored in Git)
│   ├── synthetic_extensions/          # 5 deterministic synthetic extension CSVs (tracked)
│   └── processed/                     # Cleaned core & clinical CSVs (<50 MB tracked)
├── docs/                              # Architecture, BA, KPI/data dictionaries & assessments
│   ├── clinical_integration_assessment/
│   └── data_quality_assessment/
├── notebooks/                         # 5 reproducible ETL, EDA, KPI & SQL validation notebooks
├── powerbi/                           # Version-controlled Power BI Project & specs
│   ├── 01_data_model_and_powerquery.md
│   ├── 02_dax_measures.dax
│   ├── 03_dashboard_layout_and_visual_spec.md
│   ├── 04_powerbi_build_and_reconciliation_checklist.md
│   └── MediPulse_Dashboard.pbip
│       ├── MediPulse_Dashboard.Report/        # 6 PBIR pages, 147 visuals, theme & assets
│       └── MediPulse_Dashboard.SemanticModel/ # 27 TMDL tables, 191 measures, 41 relationships
├── reports/
│   └── complete_project_audit/        # Verbatim DAX catalog, mappings, inventories & QA CSVs
├── scripts/                           # ETL, PBIP/TMDL/PBIR builders & schema validator
├── sql/                               # PostgreSQL DDL, DQ checks & business analysis SQL
├── AGENTS.md                          # Multi-agent data contract and operating standard
├── README.md                          # Project overview, gallery & quickstart
└── requirements.txt                   # Python dependencies
```

### Excluded Artifacts (`.gitignore`)
- Raw Synthea bundles (`data/raw/`, `output/`, `tools/*.jar`)
- Oversized processed CSVs and binaries (`claims_cleaned.csv` 51.6 MB, `claims_transactions_cleaned.csv` 246.8 MB, `medipulse_warehouse.db` 34.3 MB)
- Local Power BI Desktop caches & binary saves (`**/.pbi/cache.abf`, `**/.pbi/localSettings.json`, `*.pbix`)
- Local backup snapshots (`backups/`, `_backup/`), virtual environments, Python caches (`__pycache__/`), logs, and secrets

---

## 5. Key Metrics & Reconciliation Highlights

| Domain | Metric | Default Window Value | All-Time / Note |
| :--- | :--- | :--- | :--- |
| **Executive** | Total Encounters (`2016–2026`) | **48,397** | 64,849 all-time (`1917+`) |
| **Executive** | Unique Patients (`2016–2026`) | **1,042** | 1,119 all-time |
| **Operations** | Inpatient ALOS (`2024–2026`) | **4.51 days** | 110 admissions (`2024–2026`) |
| **Operations** | Weighted Bed Occupancy (`2024–2026`) | **79.62%** | 3 / 798 facilities; 735 beds |
| **Operations** | 30-Day Readmission Rate (`2024–2026`) | **5.66%** | 13.45% all-time |
| **Revenue** | Total Billed = Total Paid (`2016–2026`) | **$133.44M** | $163.17M all-time (Synthea 100% settled) |
| **Revenue** | Claim Denial Rate | **0.00%** | 0 denied claims in Synthea baseline |
| **Experience** | Avg. Satisfaction / Positive % (`2023–2026`) | **3.33 / 5** (`52.78%`) | 6,500 surveys (513 / 798 facilities) |
| **Experience** | Avg. Clinical Wait Time (`2023–2026`) | **21.5 min** | Source column `waiting_time_minutes` |
| **Data Quality** | Automated Integrity Checks | **8 / 8 PASS** (`0` violations) | 203,751 core + 272,793 clinical (separate) |
| **Clinical** | Clinical Disorders (`2016–2026`) | **11,510** (`12K`) | 16,227 all-time (39.9% of all conditions) |
| **Clinical** | Procedures / Medications (`2016–2026`) | **151,123** / **39,200** | 180,579 / 51,578 all-time |
| **Clinical** | Medication Cost / Median (`2016–2026`) | **$48.77M** / **$30.67** | $165.50M all-time (77 outliers `>$100k`) |

---

## 6. Quickstart

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/Ujwal-Bamb/medipulse-healthcare-analytics.git
cd medipulse-healthcare-analytics
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Run Clinical ETL & Notebooks (Optional Regeneration)
```powershell
python scripts\etl_phase3a_clinical.py
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/02_data_cleaning.ipynb"
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/04_healthcare_kpi_business_analysis.ipynb"
python -m jupyter nbconvert --to notebook --execute --inplace "notebooks/05_data_validation_postgresql.ipynb"
```

### 3. Open in Power BI Desktop
1. Open `powerbi/MediPulse_Dashboard.pbip` in Power BI Desktop (with `.pbip` preview enabled).
2. Click **Home → Refresh** to rebuild the local VertiPaq cache against `data/processed/` and `data/synthetic_extensions/`.
3. Navigate all **6 pages** using `Ctrl+Click` on the left sidebar (Edit mode) or the bottom page tabs.

---

## 7. Documentation & Audit Reports

- **Complete Project Audit:** [`reports/complete_project_audit/MediPulse_Complete_Project_Audit.md`](reports/complete_project_audit/MediPulse_Complete_Project_Audit.md)
- **Full 191-Measure DAX Catalog:** [`reports/complete_project_audit/MediPulse_Complete_DAX_Measure_Catalog.md`](reports/complete_project_audit/MediPulse_Complete_DAX_Measure_Catalog.md)
- **Phase 6 Clinical Insights Summary:** [`reports/complete_project_audit/MediPulse_Page6_Clinical_Insights_Summary.md`](reports/complete_project_audit/MediPulse_Page6_Clinical_Insights_Summary.md)
- **Data Quality & Clinical Assessments:** [`docs/data_quality_assessment/`](docs/data_quality_assessment/) · [`docs/clinical_integration_assessment/`](docs/clinical_integration_assessment/)
- **Governance & Dictionaries:** [`AGENTS.md`](AGENTS.md) · [`docs/kpi_dictionary.md`](docs/kpi_dictionary.md) · [`docs/data_dictionary.md`](docs/data_dictionary.md)
