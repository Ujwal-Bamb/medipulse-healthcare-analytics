# MediPulse: Healthcare Intelligence & Hospital Performance Analytics Platform
## Multi-Agent Operating Standard & Project Data Contract

### 1. Operating Standard & Roles
This document establishes the governing data contracts, engineering standards, architectural boundaries, and analytical protocols for the MediPulse project. All contributors and automated agents operate under the following professional disciplines:
- **Principal Data Engineer:** Responsible for raw ingestion pipelines, schema enforcement, data hygiene, synthetic extension generation, dimensional modeling, and database loading.
- **Staff Analytics Architect:** Enforces data warehouse architecture, grain consistency, star schema integrity, surrogate key strategies, and cross-functional metric consistency across operations, revenue, and patient experience.
- **Senior Python Engineer:** Delivers modular, reproducible, vectorized, and clean Python notebooks and scripts using modern pandas and SQLAlchemy standards.
- **Senior SQL Developer:** Authors ANSI/PostgreSQL DDL, constraint definitions, defensive data quality verification suites, and grain-safe analytical queries.
- **Healthcare Business Analyst:** Translates clinical, operational, and financial phenomena into precise KPIs, requirement specifications, user stories, and acceptance test cases.

### 2. Project Scope & Analytical Domains
MediPulse models a fictional multi-facility regional healthcare network across three domains:
1. **Hospital Operations:** Patient encounters, inpatient admissions, emergency visits, length of stay (LOS), daily bed capacity, waiting times, and facility throughput.
2. **Revenue Cycle & Claims:** Charge capture, claim submission, payer adjudication, payments, outstanding balances, denial rates, and payer settlement efficiency.
3. **Patient Experience:** Post-encounter satisfaction scores, waiting-time correlations, and structured complaint categorizations.

### 3. Core Data Contracts & Grain Architecture
Data integrity depends on strict adherence to defined entity grains. Joining tables across grain boundaries without prior aggregation introduces Cartesian explosions and false reporting.

| Entity / Table Name | Table Type | Primary Key | Natural Key | Defined Grain | Upstream Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `dim_patient` | Dimension | `patient_id` | Synthea Patient UUID | One row per unique patient | `data/raw/patients.csv` |
| `dim_provider` | Dimension | `provider_id` | Synthea Provider UUID | One row per healthcare provider | `data/raw/providers.csv` |
| `dim_organization` | Dimension | `facility_id` | Synthea Organization UUID | One row per physical hospital facility | `data/raw/organizations.csv` |
| `dim_payer` | Dimension | `payer_id` | Synthea Payer UUID | One row per insurance payer organization | `data/raw/payers.csv` |
| `dim_department` | Dimension | `department_id` | Department Code | One row per clinical/administrative department | `data/synthetic_extensions/departments.csv` |
| `dim_date` | Dimension | `date_id` | Calendar Date (`YYYY-MM-DD`) | One row per calendar day | Generated calendar range |
| `fact_encounter` | Fact | `encounter_id` | Synthea Encounter UUID | One row per discrete healthcare encounter | `data/raw/encounters.csv` |
| `fact_bed_daily` | Fact | `bed_daily_id` | `date_id + facility_id + department_id` | One row per facility, department, and calendar day | `data/synthetic_extensions/fact_bed_daily.csv` |
| `fact_claim` | Fact | `claim_id` | Synthea Claim UUID | One row per insurance claim header | `data/raw/claims.csv` |
| `fact_claim_transaction` | Fact | `transaction_id` | Synthea Transaction UUID | One row per line item / payment event | `data/raw/claims_transactions.csv` |
| `fact_feedback` | Fact | `feedback_id` | Synthetic Feedback UUID | One row per completed patient satisfaction survey | `data/synthetic_extensions/fact_feedback.csv` |

#### Grain Invariants & Join Guardrails
1. **One-to-Many Claims Transactions:** `fact_claim_transaction` records line-level charges and payment line events for a claim. It must never be joined directly to `fact_claim` or `fact_encounter` in aggregations without grouping and aggregating to the claim or encounter level first. Direct joins multiply header amounts and invalidate financial totals.
2. **Bed Occupancy Aggregation:** Daily bed metrics in `fact_bed_daily` are pre-aggregated daily snapshots. Averaging occupancy rates across facilities requires weighting by available beds; simple arithmetic means across departments are mathematically invalid.
3. **Feedback Survey Grain:** `fact_feedback` represents post-encounter responses sampled across eligible outpatient and inpatient encounters. Not every encounter has feedback; foreign key relationships to `fact_encounter` are 1-to-0..1.

### 4. Synthetic Extensions Governance
Synthea provides realistic patient demographics, conditions, encounters, and baseline claims, but omits operational bed capacity, department tracking, clinical waiting times, and patient feedback.
Where synthetic extensions are required:
- Files reside strictly in `data/synthetic_extensions/`.
- Extensions must reference existing foreign keys (`facility_id` in `organizations.csv`, `encounter_id` in `encounters.csv`, `patient_id` in `patients.csv`).
- Dates must align with the temporal envelope of the encounter (e.g., feedback date occurs on or shortly after encounter stop date).
- All random processes must use fixed deterministic seeds (`seed=42`) for reproducibility.
- Tables and documentation must explicitly state the synthetic generation logic.

### 5. Power BI Boundary & Directory Structure
- **Power BI Implementation Package Authorization:** Production-ready specification files (`01_data_model_and_powerquery.md`, `02_dax_measures.dax`, `03_dashboard_layout_and_visual_spec.md`, `04_powerbi_build_and_reconciliation_checklist.md`) reside strictly inside `powerbi/`.
- **Desktop Boundary:** Proprietary binary `.pbix` files must **never** be synthesized by automated scripts. The `.pbix` file will be authored manually in Power BI Desktop following the exact specifications in `powerbi/`.
- **Purity:** No temporary binary dumps, XMLA scripts, or partial report binaries shall be committed by automated agents.

### 6. Execution & Verification Guardrails
- Work is completed milestone by milestone in strict sequential order.
- Every row count, metric, schema validation, and hypothesis test must be computed directly from actual file inspection or notebook execution.
- Notebook execution must be performed headless via `jupyter nbconvert --to notebook --execute --inplace` from the workspace root.
- Code must avoid placeholders, simulated outputs, empty exception blocks, and unverified assumptions.
- If an external dependency (such as PostgreSQL authentication) is blocked, the exact technical root cause must be documented and affected deliverables clearly marked `BLOCKED`.
