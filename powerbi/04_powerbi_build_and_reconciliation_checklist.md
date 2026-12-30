# MediPulse Power BI Build & Reconciliation Checklist
## Manual Assembly Protocol & Quality Assurance Verification

This document provides the step-by-step operational procedure for assembling `MediPulse_Dashboard.pbix` inside Power BI Desktop. Every formula, relationship, and metric threshold references verified project outputs to guarantee zero discrepancy.

---

## 1. Step-by-Step Desktop Build Sequence

### Phase 1: Data Ingestion & Power Query Modeling
1. Launch **Power BI Desktop** (latest 64-bit release).
2. Open **Power Query Editor** (**Home** -> **Transform Data**).
3. **Deploy Dimension & Fact Queries:**
   - Create query `Dim_Date`: Paste Power Query script from `01_data_model_and_powerquery.md#script-1-dim_date`.
   - Create query `Dim_Patient`: Connect to `data/processed/patients_cleaned.csv` or paste Script 2.
   - Create query `Dim_Facility`: Connect to `data/processed/organizations_cleaned.csv` or paste Script 3.
   - Create query `Dim_Provider`: Connect to `data/processed/providers_cleaned.csv` or paste Script 4.
   - Create query `Dim_Payer`: Connect to `data/processed/payers_cleaned.csv` or paste Script 5.
   - Create query `Dim_Department`: Connect to `data/synthetic_extensions/departments.csv` or paste Script 6.
   - Create query `Fact_Encounter`: Connect to `data/processed/encounters_cleaned.csv`, merge with `encounter_department_mapping.csv` per Script 7.
   - Create query `Fact_Bed_Daily`: Connect to `data/synthetic_extensions/fact_bed_daily.csv` per Script 8.
   - Create query `Fact_Claim`: Connect to `data/processed/claims_cleaned.csv` per Script 9.
   - Create query `Fact_Claim_Transaction`: Connect to `data/processed/claims_transactions_cleaned.csv` per Script 10.
   - Create query `Fact_Feedback`: Connect to `data/synthetic_extensions/fact_feedback.csv` per Script 11.
4. Verify column data types in Power Query:
   - Ensure all `*_date` columns are typed as `Date`.
   - Ensure all `*_datetime` columns are typed as `Date/Time/Timezone` or `Date/Time`.
   - Ensure all currency columns are typed as `Fixed decimal number` (Currency).
   - Ensure IDs are typed as `Text`.
5. Click **Close & Apply**.

---

### Phase 2: Model View & Relationship Configuration
1. Navigate to **Model view** (left-hand sidebar).
2. **Mark Date Table:**
   - Right-click `Dim_Date` -> **Mark as date table** -> Select column `Date` -> Click **OK**.
3. **Sort Columns by Key:**
   - In `Dim_Date`: Select `Month` -> **Sort by column** -> `Month Number`.
   - In `Dim_Date`: Select `Month Short` -> **Sort by column** -> `Month Number`.
   - In `Dim_Date`: Select `Quarter` -> **Sort by column** -> `Quarter Number`.
   - In `Dim_Date`: Select `Year Month` -> **Sort by column** -> `Year Month Sort`.
   - In `Dim_Date`: Select `Day of Week` -> **Sort by column** -> `Day of Week Number`.
4. **Establish Star Schema Relationships:**
   Configure the 22 relationships defined in `01_data_model_and_powerquery.md#2-model-relationship-specifications`.
   - Ensure all cross-filter directions are set to `Single` (`Dimension -> Fact`).
   - Confirm `Dim_Date[Date]` 1:* `Fact_Encounter[start_date]` is **Active**.
   - Confirm `Dim_Date[Date]` 1:* `Fact_Encounter[stop_date]` is **Inactive**.
   - Confirm `Dim_Facility[facility_id]` 1:* `Dim_Provider[facility_id]` is **Inactive** (resolves ambiguous path error between `Dim_Facility` and `Fact_Encounter`).
   - Confirm `Fact_Claim[claim_id]` 1:* `Fact_Claim_Transaction[claim_id]` is **Inactive** (resolves triangular multi-path conflict with `Dim_Patient` and `Dim_Date`).
   - Verify that NO direct relationship exists between `Fact_Encounter` and `Fact_Claim_Transaction`.
5. **Hide Foreign Key Columns from Report View:**
   - In each Fact table, hide foreign key ID columns (`patient_id`, `facility_id`, `department_id`, `payer_id`, `provider_id`) to prevent report authors from slicing by un-indexed fact fields.

---

### Phase 3: Dedicated Measure Container & DAX Library Deployment
1. Go to **Report view**.
2. Click **Home** -> **Enter Data**.
   - Name table: `_Measures`
   - Rename column: `Placeholder`
   - Click **Load**.
3. Copy and paste each measure from `powerbi/02_dax_measures.dax` into `_Measures`:
   - Assign display folders in Model view:
     - `01_Executive`
     - `02_Operations`
     - `03_Revenue_Cycle`
     - `04_Patient_Experience`
     - `05_Data_Quality`
4. Delete the empty `Placeholder` column from `_Measures`. The `_Measures` table will shift to the top of the Data pane with a calculator icon.

---

### Phase 4: Report Canvas Layout & Visual Authoring
1. Set Canvas Background:
   - Select page canvas -> **Format page** -> **Canvas background** -> Color `#F4F6F9`, Transparency: `0%`.
2. Construct the persistent Left Navigation Rail (`W: 200, H: 720`, Fill `#0F2537`).
   - Insert page navigation buttons linked to Pages 1 through 5.
3. Construct the persistent Top Slicer Bar (`X: 210, Y: 10, W: 1060, H: 55`, Fill `#FFFFFF`).
   - Add slicers: `Date`, `Facility`, `Department`, `Insurance Payer`.
   - In **Format** -> **Edit interactions**: Ensure slicers cross-filter all visuals on the active canvas.
4. Build Report Pages sequentially using the coordinates and visual specifications in `03_dashboard_layout_and_visual_spec.md`:
   - **Page 1: Executive Overview** (5 KPI cards, encounter trend line, payer donut, facility scorecard matrix, occupancy bar).
   - **Page 2: Hospital Operations** (5 KPI cards, 30-day occupancy trend, ALOS bar, unit capacity table, stay vs cost scatter).
   - **Page 3: Revenue Cycle & Claims** (5 KPI cards, billed vs paid clustered column, patient liability bar, payer ledger table, cost by class column).
   - **Page 4: Patient Experience** (5 KPI cards, satisfaction vs wait scatter with trendline, grievance bar, department clustered column, Likert distribution).
   - **Page 5: Data Quality & Audit** (5 audit cards, 3 verification scorecard tables).

---

### Phase 5: Verification, File Save & Screenshot Archiving
1. Validate every visual on Page 5 against the Reconciliation Table below.
2. File -> **Save As** -> `powerbi/MediPulse_Dashboard.pbix`.
3. Export high-resolution screenshots of all 5 pages into `powerbi/screenshots/`:
   - `01_executive_overview.png`
   - `02_hospital_operations.png`
   - `03_revenue_cycle.png`
   - `04_patient_experience.png`
   - `05_data_quality_audit.png`

---

## 2. Power BI Metric Reconciliation Ledger

Use this master audit table to verify each Power BI visual against the verified Python (`04_healthcare_kpi_business_analysis.ipynb`) and SQL (`sql/business_analysis.sql`) baselines:

| Metric Name | Upstream Data Lineage | Python / SQL Verified Baseline | Power BI DAX Measure | Expected Card Output | Tolerance | Audit Sign-Off |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Total Inpatient Admissions** | `Fact_Encounter` (`encounter_class = 'inpatient'`) | 829 inpatient encounters | `_Measures[Card Inpatient Admissions]` | **829** | Exact (0) | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Inpatient ALOS** | `Fact_Encounter[length_of_stay_days]` | 4.6848 days | `_Measures[Card Inpatient ALOS]` | **4.68** | < 0.01 d | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Inpatient ALOS (Median)** | `Fact_Encounter[length_of_stay_days]` | 2.52 days | `_Measures[Inpatient ALOS (Median)]` | **2.52** | < 0.01 d | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Weighted Bed Occupancy Rate** | `Fact_Bed_Daily[occupied_beds] / available_beds` | 79.62% (Unweighted: 78.91%) | `_Measures[Weighted Bed Occupancy Rate]` | **79.62%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Bed Congestion Days (>85%)** | `Fact_Bed_Daily[occupancy_rate] > 0.85` | 3,388 unit-days (21.21%) | `_Measures[Congestion Frequency % (>85%)]` | **21.21%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Acute 30-Day Return Rate** | `Fact_Encounter` (`emergency/inpatient/urgentcare`, SQL Query 1.3) | 39.75% (Inpatient-only: 10.86%) | `_Measures[30-Day Acute Readmission Rate]` | **39.75%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Total Gross Billed Charges** | `Fact_Claim[total_billed_amount]` | $163,173,915.20 | `_Measures[Total Billed Amount]` | **$163.17M** | < $0.01 | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Total Claim Payments** | `Fact_Claim[total_paid_amount]` | $163,173,915.20 | `_Measures[Total Paid Amount]` | **$163.17M** | < $0.01 | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Paid-to-Billed Ratio (NCR)** | `Paid / Billed` | 100.00% | `_Measures[Net Collection Ratio]` | **100.00%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Patient Out-of-Pocket Share** | `Fact_Encounter[patient_out_of_pocket]` | 27.52% ($43.40M of $157.71M) | `_Measures[Patient Financial Liability Share %]` | **27.52%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Claim Denial Rate** | `Fact_Claim[claim_status] = 'DENIED'` | 0.00% (0 Denials in Source) | `_Measures[Claim Denial Rate]` | **0.00%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Total Completed Surveys** | `Fact_Feedback` | 6,500 surveys | `_Measures[Completed Surveys]` | **6,500** | Exact (0) | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Patient Satisfaction Index** | `Fact_Feedback[satisfaction_score]` | 3.3322 stars | `_Measures[Card Average Satisfaction]` | **3.33** | < 0.01 | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Top-Box Rating % (4-5 Stars)** | `Fact_Feedback[satisfaction_score] >= 4` | 52.78% | `_Measures[Top-Box Rating % (4-5 Stars)]` | **52.78%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Bottom-Box % (1-2 Stars)** | `Fact_Feedback[satisfaction_score] <= 2` | 28.52% | `_Measures[Bottom-Box Rating % (1-2 Stars)]` | **28.52%** | < 0.01% | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Mean Clinical Waiting Time** | `Fact_Feedback[waiting_time_minutes]` | 21.5 minutes | `_Measures[Card Mean Waiting Time]` | **21.5** | < 0.1 min | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **90th Percentile Waiting Time** | `Fact_Feedback[waiting_time_minutes]` | 41.0 minutes | `_Measures[90th Percentile Waiting Time]` | **41.0** | < 0.1 min | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Total Grievances Filed** | `Fact_Feedback[complaint_category]` | 2,834 complaints | `_Measures[Total Grievances Filed]` | **2,834** | Exact (0) | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Grievance Rate per 1k Visits** | `Grievances / Encounters * 1000` | 43.70 per 1k | `_Measures[Grievance Rate per 1k Visits]` | **43.70** | < 0.01 | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |
| **Waiting-Time Decay Slope ($\beta$)** | OLS linear regression slope | -0.0095 stars/min ($r = -0.114$) | `_Measures[Waiting-Time Satisfaction Elasticity]` | **-0.0095** | < 0.0001 | **VERIFIED (DAX & TMDL) / PENDING MANUAL VISUAL INSPECTION** |

---

## 3. Power BI Verification & Desktop Execution Status

- **Data Contracts, Schemas & Upstream Baselines:** `VERIFIED`
  All underlying CSV files in `data/processed/` and `data/synthetic_extensions/`, SQLite and PostgreSQL schemas, and analytical metrics tie out against verified source outputs.
- **DAX Formulas & Power Query M Expressions:** `VERIFIED`
  Formulas are dynamically computed (zero hardcoded KPIs or test results), defensively coalesced for KPI cards while keeping table aggregations grain-safe, and `Dim_Date` spans `1917-01-01` to `2026-12-31` to prevent `(Blank)` date joins.
- **Power BI Desktop GUI Rendering & Visual Inspection:** `PENDING MANUAL VISUAL INSPECTION`
  Headless screenshot rendering is unavailable in this CLI environment. Visual canvas rendering, data refresh, and visual inspection across all 5 pages occur upon opening `powerbi/MediPulse_Dashboard.pbip` in Power BI Desktop and clicking **Refresh**.
- **Text-Based Power BI Project (.pbip) Artifacts:** `COMPLETED`
  `powerbi/MediPulse_Dashboard.pbip` contains PBIR multi-page report definitions (`79` visual containers across 5 pages configured in a `1280 x 720` layout with Dedicated Left Vertical Rail, Top Header Strip, unclipped KPI cards, and `#EEF2F6` canvas theme) and TMDL tabular metadata.
- **TMDL & PBIR Automated Schema Validation:** `VERIFIED (100% PASS)`
  All 12 TMDL table definitions, 22 relationships (19 active, 3 inactive), 89 DAX measures, and 79 PBIR visual containers passed Microsoft Fabric PBIR 2.1.0 schema validation and pairwise bounding-box overlap checks with 0 errors and 0 warnings.

---

## 4. Power BI Desktop Troubleshooting & Guardrail Notes

1. **Circular Dependency Error on Date Ingestion:**
   - If an error occurs when marking `Dim_Date` as a Date Table, ensure `Dim_Date[Date]` contains zero duplicate dates and zero null values. In Power Query, verify `Table.Distinct(..., {"Date"})`.
2. **Double Counting on Claims Transactions:**
   - Never add `Fact_Claim_Transaction[line_amount]` to a visual containing `Fact_Encounter` fields unless calculating through `_Measures[Total Line Payments (Transactions)]`. Keep claim transaction analyses isolated to financial auditing visuals.
3. **Card Formatting Standards:**
   - For all dollar measures (`Total Billed Amount`, `Total Paid Amount`), set **Format** -> `Currency`, **Display units** -> `Millions ($0.00M)`.
   - For rate measures (`Net Collection Ratio`, `Weighted Bed Occupancy Rate`), set **Format** -> `Percentage (0.00%)`.
   - For stay durations (`Inpatient ALOS`), set **Format** -> `Decimal number (0.00)`.
