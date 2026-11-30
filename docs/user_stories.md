# MediPulse: Agile User Stories & Acceptance Criteria
## Cross-Domain Feature Specifications for Healthcare Analytics

### 1. User Story Inventory & Persona Mapping

| Story ID | Persona | Epics / Domain | Story Summary | Priority |
| :--- | :--- | :--- | :--- | :--- |
| **US-OPS-01** | Chief Operating Officer | Hospital Operations | Monitor Daily Bed Occupancy & Congestion | Must Have |
| **US-OPS-02** | Director of Inpatient Medicine | Hospital Operations | Inpatient Length of Stay (ALOS) Benchmarking | Must Have |
| **US-OPS-03** | Chief Medical Officer | Hospital Operations | 30-Day Acute Readmission Tracking | Should Have |
| **US-REV-01** | Chief Financial Officer | Revenue Cycle | Net Collection Ratio & Reimbursement Yield | Must Have |
| **US-REV-02** | Revenue Cycle Director | Revenue Cycle | Payer Claim Denial Rate Analysis | Must Have |
| **US-REV-03** | Patient Financial Counselor | Revenue Cycle | Patient Out-of-Pocket Liability Visibility | Should Have |
| **US-EXP-01** | Patient Experience Director | Patient Experience | Waiting Time vs Satisfaction Correlation | Must Have |
| **US-EXP-02** | Chief Quality Officer | Patient Experience | Patient Grievance Root Cause Categorization | Should Have |
| **US-ENG-01** | Lead Data Architect | Data Engineering | Relational Star Schema Grain Enforcement | Must Have |
| **US-ENG-02** | Senior SQL Developer | Quality Assurance | Automated Parity Verification Suite | Must Have |

---

### 2. Detailed User Story Specifications

#### US-OPS-01: Daily Bed Occupancy & Congestion Monitoring
- **User Story:** As a Chief Operating Officer, I want to view daily weighted bed occupancy rates across all acute hospital facilities and clinical units, so that I can anticipate capacity gridlock (>85%) and proactively reallocate clinical nursing staff.
- **Acceptance Criteria:**
  - **Given** daily bed utilization data is populated in `fact_bed_daily`,
  - **When** I query occupancy rates by facility and clinical department,
  - **Then** occupancy must be calculated using bed-weighted aggregation `SUM(occupied_beds) / SUM(available_beds)` rather than arithmetic averaging of percentages,
  - **And** all units operating above 85% occupancy must be flagged as critical congestion events.

#### US-OPS-02: Inpatient Length of Stay (ALOS) Benchmarking
- **User Story:** As a Director of Inpatient Medicine, I want to analyze mean and median inpatient length of stay by clinical specialty, so that I can identify departments experiencing discharge bottlenecks and implement multidisciplinary morning rounds.
- **Acceptance Criteria:**
  - **Given** closed inpatient encounters in `fact_encounter`,
  - **When** I filter for `encounter_class = 'inpatient'`,
  - **Then** ALOS is computed in fractional days from exact timestamps `(stop_datetime - start_datetime)`,
  - **And** the enterprise ALOS baseline is benchmarked against the national target of 4.5 to 5.0 days.

#### US-OPS-03: 30-Day Acute Readmission Tracking
- **User Story:** As a Chief Medical Officer, I want to track patients who return for emergency or inpatient care within 30 days of discharge, so that we can mitigate avoidable readmission penalties under the CMS HRRP program.
- **Acceptance Criteria:**
  - **Given** patient longitudinal encounter histories,
  - **When** an acute encounter occurs within 1 to 30 calendar days following a previous acute discharge for the same patient,
  - **Then** the visit is classified as a 30-day readmission event,
  - **And** the readmission rate is reported as a percentage of total indexed acute encounters.

#### US-REV-01: Net Collection Ratio (NCR) & Reimbursement Yield
- **User Story:** As a Chief Financial Officer, I want to monitor the Net Collection Ratio across commercial and public insurance payers, so that I can evaluate our realized revenue yield against gross chargemaster billings.
- **Acceptance Criteria:**
  - **Given** adjudicated claims in `fact_claim`,
  - **When** I aggregate total paid amount versus total billed amount,
  - **Then** the Net Collection Ratio is calculated as `(SUM(total_paid_amount) / SUM(total_billed_amount)) * 100`,
  - **And** the metric is breakable by primary insurance carrier.

#### US-REV-02: Payer Claim Denial Rate Analysis
- **User Story:** As a Revenue Cycle Director, I want to identify payers with elevated claim denial rates, so that our billing appeal team can target high-friction carriers and recoup disputed receivables.
- **Acceptance Criteria:**
  - **Given** insurance claims with adjudication statuses,
  - **When** a claim has status `DENIED`,
  - **Then** the denial rate is calculated as `Count of Denied Claims / Total Adjudicated Claims`,
  - **And** payers exceeding the 5.0% industry threshold are highlighted for contract renegotiation.

#### US-REV-03: Patient Out-of-Pocket Liability Visibility
- **User Story:** As a Patient Financial Counselor, I want visibility into the patient out-of-pocket share across encounter care classes, so that we can offer pre-service financial counseling and structured payment plans prior to elective admissions.
- **Acceptance Criteria:**
  - **Given** encounter-level billing in `fact_encounter`,
  - **When** calculating patient responsibility `TOTAL_CLAIM_COST - PAYER_COVERAGE`,
  - **Then** the patient financial liability percentage is reported across ambulatory, emergency, and inpatient settings.

#### US-EXP-01: Waiting Time vs. Satisfaction Correlation
- **User Story:** As a Patient Experience Director, I want to quantify the statistical relationship between clinical waiting time and patient satisfaction scores, so that executive leadership can justify capital investments in queue management technology.
- **Acceptance Criteria:**
  - **Given** patient survey responses in `fact_feedback`,
  - **When** correlating waiting time in minutes against satisfaction score (1 to 5),
  - **Then** the linear regression decay slope ($\beta$) and Pearson correlation coefficient ($r$) are computed,
  - **And** satisfaction ratings are categorized into discrete waiting tiers (<30 min, 30-59 min, 60-89 min, 90+ min).

#### US-EXP-02: Patient Grievance Root Cause Categorization
- **User Story:** As a Chief Quality Officer, I want to aggregate structured patient complaint categories, so that our hospital network can address the leading operational drivers of negative patient sentiment.
- **Acceptance Criteria:**
  - **Given** completed feedback surveys with complaint categories,
  - **When** filtering for non-null grievances,
  - **Then** grievances are grouped by category (Waiting Time, Cleanliness, Billing, Staff Communication),
  - **And** complaint rates are normalized per 1,000 clinical encounters.

#### US-ENG-01: Relational Star Schema Grain Enforcement
- **User Story:** As a Lead Data Architect, I want the data warehouse DDL to enforce entity grains, primary keys, and foreign keys, so that analysts cannot execute Cartesian product queries or multiply financial balances.
- **Acceptance Criteria:**
  - **Given** ANSI DDL in `sql/schema.sql`,
  - **When** table structures are deployed,
  - **Then** `fact_encounter`, `fact_claim`, and `fact_feedback` maintain discrete primary keys,
  - **And** `fact_claim_transaction` cannot be directly joined into encounter aggregations without grouping first.

#### US-ENG-02: Automated Parity Verification Suite
- **User Story:** As a Senior SQL Developer, I want an automated Python-to-SQL reconciliation suite, so that executive stakeholders can trust that metrics computed in Python notebooks match warehouse SQL queries with zero variance.
- **Acceptance Criteria:**
  - **Given** processed warehouse tables,
  - **When** running `05_data_validation_postgresql.ipynb`,
  - **Then** ALOS, Bed Occupancy, Satisfaction, and Billed Claims are computed via both pandas and SQL,
  - **And** absolute differences between Python and SQL results must evaluate to 0.0.
