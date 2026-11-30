# MediPulse: Business Requirements Document (BRD)
## Healthcare Intelligence & Hospital Performance Analytics Platform

### 1. Stakeholder Matrix & Governance

| Role | Key Stakeholder | Primary Objectives | Critical Success Metrics |
| :--- | :--- | :--- | :--- |
| **Chief Operating Officer (COO)** | VP of Hospital Operations | Optimize bed turnover, eliminate emergency boarding, and balance facility utilization. | Inpatient ALOS, Bed Occupancy Rate, 30-Day Readmission Rate |
| **Chief Financial Officer (CFO)** | VP of Revenue Cycle | Maximize net collections, minimize claim denials, and manage patient balance exposure. | Net Collection Ratio (NCR), Denial Rate, Outstanding AR |
| **Chief Medical Officer (CMO)** | Quality & Clinical Chairs | Standardize clinical throughput, reduce avoidable readmissions, and ensure care safety. | 30-Day Emergency Return Rate, Departmental Stay Benchmarks |
| **Director of Patient Experience** | Patient Relations Committee | Minimize waiting delays, resolve patient grievances, and elevate CMS HCAHPS scores. | Mean Star Rating, Top-Box % (4-5 Stars), Grievance Rate |
| **Lead Data Architect** | Data Engineering Team | Maintain star schema integrity, enforce entity grains, and ensure zero-error data loading. | 100% PK/FK integrity, Exact Python-to-SQL Metric Parity |

### 2. Business Objectives & Strategic Targets
1. **Capacity Optimization:** Maintain average inpatient bed occupancy between 75% and 82%, capping critical congestion days (>85%) below 10% of total operational days.
2. **Length of Stay Management:** Target an enterprise average inpatient length of stay under 4.8 days for general acute care through early multidisciplinary discharge planning.
3. **Revenue Realization:** Maintain an enterprise Net Collection Ratio of >=98% of expected contractual revenue and suppress initial claim denials below 5.0%.
4. **Service Quality Preservation:** Enforce a 30-minute clinical waiting time threshold to protect the enterprise Patient Satisfaction Index above 4.0 stars out of 5.0.

### 3. Functional Requirements (FR)

#### Domain 1: Hospital Operations Requirements
- **FR-OPS-01 (Encounter Ingestion):** The system shall ingest, clean, and standardize patient encounter records across all care classes (ambulatory, emergency, inpatient, urgent care, wellness).
- **FR-OPS-02 (Length of Stay Computation):** The platform shall compute length of stay in both fractional hours and fractional days based on timestamps (`stop_datetime - start_datetime`).
- **FR-OPS-03 (Bed Utilization Tracking):** The system shall calculate daily bed occupancy by unit and facility, enforcing weighted averaging `SUM(occupied_beds) / SUM(available_beds)` rather than arithmetic averaging of percentages.
- **FR-OPS-04 (Readmission Detection):** The platform shall track historical patient visits and identify all acute care readmissions occurring within 30 calendar days of a preceding encounter.

#### Domain 2: Revenue Cycle & Claims Requirements
- **FR-REV-01 (Claim Adjudication Tracking):** The system shall capture billed amounts, insurance paid amounts, outstanding balances, and adjudication statuses across all primary and secondary insurance payers.
- **FR-REV-02 (Net Collection Ratio Analysis):** The platform shall report Net Collection Ratio (NCR) at enterprise, payer, and care-class levels.
- **FR-REV-03 (Denial Monitoring):** The system shall identify denied claims, calculate payer-specific denial rates, and isolate financial revenue at risk.
- **FR-REV-04 (Patient Financial Obligation):** The system shall distinguish payer covered amounts from patient out-of-pocket liability (copayments, deductibles, coinsurance).

#### Domain 3: Patient Experience Requirements
- **FR-EXP-01 (Feedback Capture):** The platform shall ingest post-encounter survey feedback including 1-5 star satisfaction ratings, waiting times in minutes, and structured grievance categories.
- **FR-EXP-02 (Waiting-Time Elasticity):** The system shall model the regression decay rate of patient satisfaction per minute of clinical delay.
- **FR-EXP-03 (Grievance Rate Normalization):** The platform shall compute normalized complaint frequencies per 1,000 clinical encounters across facilities and departments.

### 4. Non-Functional Requirements (NFR)
- **NFR-PERF-01 (Execution Performance):** All data transformations, cleaning pipelines, and verification suites must execute end-to-end within 5 minutes on standard compute hardware.
- **NFR-QUAL-01 (Zero-Defect Quality Standards):** The relational warehouse must enforce 100% primary key uniqueness, 100% foreign key validity, and zero orphan records.
- **NFR-REPR-01 (Reproducibility):** All synthetic extensions must utilize deterministic seeds (`seed=42`) ensuring identical generation across environments.
- **NFR-SEC-01 (Privacy Compliance):** The platform shall utilize synthetic healthcare data exclusively, containing zero real Protected Health Information (PHI) or Personally Identifiable Information (PII).

### 5. Architectural Boundaries & Dependencies
- **PostgreSQL Database Dependency:** Database loading requires an active PostgreSQL instance or falls back to an offline relational verification engine when credentials are unavailable.
- **Power BI Manual Boundary:** BI report authoring and DAX measure formulation are strictly excluded from automated runs and reserved for subsequent manual development.
