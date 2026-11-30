# MediPulse: Healthcare Intelligence & Hospital Performance Analytics Platform
## Project Overview & Architectural Blueprint

### 1. Executive Summary
MediPulse is an enterprise healthcare analytics platform designed to model, monitor, and optimize clinical, operational, and financial performance across a regional multi-facility hospital network. Developed for hospital chief executives, chief medical officers, and revenue cycle directors, MediPulse integrates disparate clinical encounters, bed utilization snapshots, financial claims, and patient satisfaction surveys into a unified, grain-preserved star schema data warehouse.

The platform provides an end-to-end analytical pipeline:
- **Raw Ingestion & Hygiene:** Processing 832.75 MB of synthetic EHR and billing data generated via Synthea.
- **Deterministic Synthetic Extensions:** Modeling daily bed availability, departmental routing, clinical waiting times, and patient feedback surveys with fixed random seeds (`seed=42`).
- **Standardized Data Warehouse:** Relational ANSI SQL schema implementing 6 dimension tables and 5 fact tables with enforced primary keys, foreign keys, not-null constraints, and performance indexes.
- **Cross-Domain Analytics:** Quantitative synthesis of hospital throughput, reimbursement velocity, and patient experience metrics across 25 exploratory charts and 10 formalized KPIs.

### 2. Business Problem & Opportunity
Regional healthcare systems face compounding pressures across three interrelated operational pillars:
1. **Capacity Congestion & Resource Allocation:** Uncoordinated patient flows create emergency department boarding, prolonged inpatient lengths of stay (ALOS), and bed occupancy rates exceeding safe operational thresholds (>85%).
2. **Revenue Cycle Inefficiencies:** Payer adjudication delays, unmonitored denial rates, and high patient deductible exposure erode operating cash flows and inflate days in accounts receivable (DAR).
3. **Patient Experience Degradation:** Clinical intake delays and prolonged waiting times directly degrade patient satisfaction ratings, triggering CMS value-based purchasing reimbursement penalties.

MediPulse provides cross-functional transparency, establishing quantitative links between operational bottlenecks, financial liabilities, and patient satisfaction decay.

### 3. Enterprise Scope & Analytical Domains

| Analytical Domain | Functional Focus | Core Business Questions | Primary Grain |
| :--- | :--- | :--- | :--- |
| **Hospital Operations** | Patient flow, inpatient admissions, bed capacity, and department throughput. | Which departments exceed 85% bed occupancy? What is the baseline ALOS for acute inpatient stays? | `fact_encounter` (Encounter level), `fact_bed_daily` (Daily unit level) |
| **Revenue Cycle & Claims** | Charge capture, billing, payer adjudication, and patient responsibility. | What is our Net Collection Ratio? Which commercial payers present the highest denial rates? | `fact_claim` (Claim header level), `fact_claim_transaction` (Line item) |
| **Patient Experience** | Survey satisfaction ratings, triage delays, and structured grievances. | What is the marginal rating penalty per minute of waiting time? Which clinics generate the highest grievance rates? | `fact_feedback` (Survey response level) |

### 4. Technical Architecture & Technology Stack

```text
+----------------------------------------------------------------------------------------------------+
|                                    MEDIPULSE SYSTEM ARCHITECTURE                                   |
+----------------------------------------------------------------------------------------------------+
| SOURCE LAYER          | Synthea EHR Generator (18 CSVs, 832.75 MB, 1,119 Patients, 64,849 Encounters)  |
|                       | + Deterministic Synthetic Extensions (Departments, Bed Daily, Feedback)     |
+-----------------------+----------------------------------------------------------------------------+
| PROCESSING LAYER      | Python 3.13 (pandas, numpy, scipy)                                         |
|                       | 01_data_understanding.ipynb -> 02_data_cleaning.ipynb                      |
|                       | Headless Verification via jupyter nbconvert                                |
+-----------------------+----------------------------------------------------------------------------+
| WAREHOUSE LAYER       | PostgreSQL 14+ / ANSI Relational Schema (Schema: medipulse)                |
|                       | 6 Dimensions: dim_date, dim_patient, dim_organization, dim_provider,       |
|                       |               dim_payer, dim_department                                    |
|                       | 5 Facts: fact_encounter, fact_bed_daily, fact_claim,                       |
|                       |          fact_claim_transaction, fact_feedback                             |
+-----------------------+----------------------------------------------------------------------------+
| ANALYTICS LAYER       | 03_exploratory_data_analysis.ipynb (25 Production Charts)                   |
|                       | 04_healthcare_kpi_business_analysis.ipynb (10 Healthcare Industry KPIs)    |
|                       | 05_data_validation_postgresql.ipynb (Zero-Tolerance DQ & Parity Suite)     |
+-----------------------+----------------------------------------------------------------------------+
| BI CONSUMPTION LAYER  | Power BI (RESERVED FOR MANUAL DEVELOPMENT FOLLOWING ENGINEERING SIGN-OFF)  |
+----------------------------------------------------------------------------------------------------+
```

### 5. Architectural Guardrails & Operating Standards
- **Strict Table Grain Preservation:** Fact tables maintain distinct grains. `fact_claim_transaction` is never joined directly to `fact_claim` or `fact_encounter` in aggregations without prior grouping.
- **Deterministic Synthetic Generation:** All extension data incorporates valid upstream foreign keys and fixed random seeds (`seed=42`).
- **Headless Execution Verification:** Notebooks and SQL suites execute without manual intervention from the root directory.
- **Power BI Boundary:** The `powerbi/` directory remains strictly empty during engineering execution; reporting dashboards are authored manually following data verification.
