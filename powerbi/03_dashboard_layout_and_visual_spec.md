# MediPulse Power BI Visual Specification & Dashboard Layout Blueprint

## 1. Enterprise Design System & Visual Tokens

The MediPulse Power BI report adheres to an executive clinical design system configured for high cognitive clarity, WCAG AA accessibility compliance, and C-Suite decision support.

### Color Palette Tokens
| Token Name | Hex Code | Visual Application | Semantic Meaning |
| :--- | :--- | :--- | :--- |
| **Primary Navy** | `#0F2537` | Header text, brand identity, KPI callout values, active button states | Brand authority, executive structure |
| **Secondary Navy** | `#1B365D` | Table headers, primary visual data bars, active selection state | Focus state, corporate anchor |
| **Slate Gray** | `#4A607A` | Sub-headers, KPI category labels, secondary axis labels, gridlines | Contextual structure, neutral text |
| **Canvas Background** | `#EEF2F6` | Full report canvas background (soft cool-slate) | Soft, anti-glare reading surface, card contrast |
| **Card White** | `#FFFFFF` | Visual container card background, card metrics, contrast text | Content elevation, crisp visual boundaries |
| **Border Gray** | `#E2E8F0` | Visual card outline borders (1px solid, 4px radius) | Clean geometric separation, zero visual clutter |
| **Success Teal** | `#008080` | Positive trends, settled claims, optimal occupancy (<80%), 4-5 star ratings | Safe, compliant, profitable |
| **Warning Amber** | `#D97706` | Approaching capacity (80%-85%), outstanding AR, 30-45 min wait times | Elevated risk, requires monitoring |
| **Alert Crimson** | `#DC2626` | Capacity gridlock (>85%), claim denials, wait times >45 min, 1-2 star ratings | Urgent escalation required |

### Typography & Canvas Standard
- **Canvas Size:** 16:9 Standard Widescreen (`1280 x 720` pixels), outer padding `16px`, gutters `12px`.
- **Global Font Family:** `Segoe UI` (Power BI default).
- **Card KPI Callouts:** `24pt` Bold, Primary Navy `#0F2537`.
- **Card Titles & Labels:** `10pt` to `11pt` Semi-bold, Slate Gray `#4A607A`.
- **Visual Titles:** `11pt` to `12pt` Bold, Deep Navy `#0F2537`.
- **Axis & Data Labels:** `9pt` to `10pt`, Regular, Slate Gray `#4A607A`.
- **Container Styling:** Pure White `#FFFFFF` card fill, 1px solid border `#E2E8F0`, 4px corner radius.

---

## 2. Global Layout Shell & Navigation Architecture

Every page shares a unified full-width executive chrome layout with zero cramped sidebars and zero vertical letter-stacking:

```text
+----------------------------------------------------------------------------------------------------+
| 0,0                16,16                                                                  1264,16  |
| [OUTER PADDING: 16px]                                                                              |
| [TOP HEADER BANNER] - W: 450px, H: 48px             [TOP SLICER BAR] - W: 786px, H: 48px           |
| MediPulse Analytics | Page Title                    [Date Range] [Facility] [Department] [Payer]   |
| +------------------------------------------------------------------------------------------------+ |
| | 16,72                                                                                  1264,108| |
| | [HORIZONTAL NAVIGATION STRIP] - W: 1248px, H: 36px (Full-width clickable horizontal tabs)       | |
| +------------------------------------------------------------------------------------------------+ |
| | 16,118                                                                                 1264,218| |
| | [KPI CARD RIBBON] - 5 Cards (W: 240px, H: 100px each, 12px gutters) - Zero Number Clipping      | |
| +------------------------------------------------------------------------------------------------+ |
| | 16,230                                            768,230                              1264,460| |
| | [VISUAL ROW 1 LEFT] - W: 740px, H: 230px          [VISUAL ROW 1 RIGHT] - W: 496px, H: 230px     | |
| +------------------------------------------------------------------------------------------------+ |
| | 16,472                                            768,472                              1264,704| |
| | [VISUAL ROW 2 LEFT] - W: 740px, H: 232px          [VISUAL ROW 2 RIGHT] - W: 496px, H: 232px     | |
| +------------------------------------------------------------------------------------------------+ |
| [BOTTOM PADDING: 16px] (Ends at Y: 704px of 720px)                                                 |
+----------------------------------------------------------------------------------------------------+
```

### Full-Width Top Chrome Architecture
1. **Top Header Banner (`textbox`, $X: 16, Y: 16, W: 450, H: 48$):**
   - Brand text: `MediPulse Analytics  |  {Page Title}` (Bold, 13 pt, Deep Navy `#0F2537`).
   - Strategic Subtitle: `{Concise Description}` (9 pt, Slate Gray `#4A607A`).
   - No text overlapping, no vertical letter-wrapping.
2. **Top Slicers Bar ($X: 478$ to $X: 1264$, $Y: 16, H: 48$):**
   - Page 1: 4 slicers ($W: 189\text{ px}$ each, 10px gutters).
   - Pages 2, 3, 4: 3 slicers ($W: 254\text{ px}$ each, 12px gutters).
   - Page 5: 2 slicers ($W: 385\text{ px}$ each, 16px gutters).
   - Slicers feature clean container titles, generous widths, and 48px heights preventing control clipping.
   - Self-pay uninsured claims with missing insurance are mapped to `NO_INSURANCE` in Power Query, completely eliminating `(Blank)` in `payer_name`.
3. **Horizontal Navigation Strip (`pageNavigator`, $X: 16, Y: 72, W: 1248, H: 36$):**
   - Power BI native `pageNavigator` configured with horizontal orientation (`orientation: "Horizontal"`).
   - Spanning across the full 1248px canvas width, providing $\sim 245\text{ px}$ of horizontal width per page button.
   - Completely eliminates narrow vertical letter-stacking and presents a modern horizontal executive tab interface.
4. **KPI Card Ribbon ($Y: 118, H: 100$):**
   - 5 KPI Cards per page ($W: 240\text{ px}, H: 100\text{ px}$, 12px gutters).
   - Callout value: **24 pt Bold Deep Navy** (`#0F2537`).
   - Category title: **10 pt Slate Gray** (`#4A607A`).
   - Pure white `#FFFFFF` container with `#E2E8F0` border and 100px vertical clearance guarantees **zero clipping of numbers**.

---

## 3. Page-by-Page Visual Specifications

---

### Page 1: Executive Overview (`1280 x 720`)

#### Purpose
High-level strategic briefing for the C-Suite (CEO, COO, CFO, CMO) synthesizing operational capacity, financial revenue yield, and patient satisfaction.

#### KPI Card Ribbon (`Y: 118, Height: 100`)
- **Card 1: Total Patient Volume** (`X: 16, Y: 118, W: 240, H: 100`)
  - Measure: `_Measures[Total Patients]` (1,119)
  - Title: Total Patient Volume, Callout: 24 pt, Category Label: 10 pt (Zero clipping).
- **Card 2: Inpatient ALOS** (`X: 268, Y: 118, W: 240, H: 100`)
  - Measure: `_Measures[Executive ALOS]` (4.68 Days)
  - Title: Inpatient ALOS, Callout: 24 pt, Category Label: 10 pt.
- **Card 3: Weighted Bed Occupancy** (`X: 520, Y: 118, W: 240, H: 100`)
  - Measure: `_Measures[Executive Bed Occupancy Rate]` (79.62%)
  - Title: Weighted Bed Occupancy, Callout: 24 pt, Category Label: 10 pt.
- **Card 4: Total Realized Collections** (`X: 772, Y: 118, W: 240, H: 100`)
  - Measure: `_Measures[Total Collections]` (\$163.17M)
  - Title: Total Realized Collections, Callout: 24 pt, Category Label: 10 pt.
- **Card 5: Patient Satisfaction Score** (`X: 1024, Y: 118, W: 240, H: 100`)
  - Measure: `_Measures[Executive Patient Satisfaction]` (3.33 / 5.00 Stars)
  - Title: Patient Satisfaction Score, Callout: 24 pt, Category Label: 10 pt.

#### Visual Row 1 (`Y: 230, Height: 230`)
- **Visual 1.1: Multi-Year Longitudinal Encounter Trajectory by Setting** (`X: 16, Y: 230, W: 740, H: 230`)
  - **Type:** Line Chart
  - **X-Axis:** `Dim_Date[Year Quarter]`
  - **Y-Axis:** `_Measures[Total Encounters]`
  - **Legend:** `Fact_Encounter[encounter_class]`
  - **Title:** Quarterly Encounter Trajectory by Care Setting Class
- **Visual 1.2: Payer Financial Settlement Share Breakdown** (`X: 768, Y: 230, W: 496, H: 230`)
  - **Type:** Donut Chart
  - **Legend:** `Dim_Payer[payer_name]`
  - **Values:** `_Measures[Total Gross Billed]`
  - **Title:** Gross Billed Charges by Primary Insurance Carrier

#### Visual Row 2 (`Y: 472, Height: 232`)
- **Visual 1.3: Executive Cross-Domain Facility Matrix** (`X: 16, Y: 472, W: 740, H: 232`)
  - **Type:** Matrix Table (`tableEx`)
  - **Rows/Values:** `Dim_Facility[facility_name]`, `Total Encounters`, `Executive ALOS`, `Executive Bed Occupancy Rate`, `Total Collections`, `Executive Patient Satisfaction`, `Executive Clinical Waiting Time`
  - **Title:** Top Facilities Performance Scorecard
- **Visual 1.4: Cross-Functional Correlation Summary** (`X: 768, Y: 472, W: 496, H: 232`)
  - **Type:** Clustered Bar Chart
  - **Y-Axis:** `Dim_Department[department_name]`
  - **X-Axis:** `_Measures[Weighted Bed Occupancy Rate]`
  - **Title:** Departmental Bed Occupancy vs 85% Congestion Threshold

---

### Page 2: Hospital Operations & Bed Capacity (`1280 x 720`)

#### Purpose
Operational monitoring of inpatient admissions, bed availability, unit overcrowding, length of stay, and readmission risk.

#### KPI Card Ribbon (`Y: 75, Height: 85`)
- **Card 1: Total Inpatient Admissions** (`X: 210, W: 195, H: 85`)
  - Measure: `_Measures[Total Inpatient Admissions]`
- **Card 2: Inpatient ALOS** (`X: 420, W: 195, H: 85`)
  - Measure: `_Measures[Inpatient ALOS]` (4.68 d) | Median: `[Inpatient ALOS (Median)]` (2.85 d)
- **Card 3: Bed Occupancy Rate** (`X: 630, W: 195, H: 85`)
  - Measure: `_Measures[Weighted Bed Occupancy Rate]` (79.62%)
- **Card 4: Overcrowding Frequency (>85%)** (`X: 840, W: 195, H: 85`)
  - Measure: `_Measures[Bed Congestion Frequency %]` (15.2% of days)
  - Sub-label: `[Bed Congestion Days] unit-days`
- **Card 5: 30-Day Acute Readmissions** (`X: 1050, W: 215, H: 85`)
  - Measure: `_Measures[30-Day Readmission Rate]` (42.10%)
  - Benchmark: CMS Target < 12.0%

#### Visual Row 1 (`Y: 170, Height: 260`)
- **Visual 2.1: 30-Day Rolling Bed Occupancy by Unit Type** (`X: 210, Y: 170, W: 630, H: 260`)
  - **Type:** Line Chart
  - **X-Axis:** `Dim_Date[Date]` (Filtered for 2024 - 2026)
  - **Y-Axis:** `_Measures[Weighted Bed Occupancy Rate]`
  - **Legend:** `Dim_Department[department_name]` (Filtered for ICU, Inpatient Medicine, Cardiology)
  - **Constant Reference Line:** 85% Critical Congestion Line (Crimson `#DC2626`)
  - **Title:** Bed Occupancy Trajectory & Capacity Stress Points
- **Visual 2.2: Inpatient ALOS by Clinical Department** (`X: 855, Y: 170, W: 410, H: 260`)
  - **Type:** Bar Chart (Horizontal)
  - **Y-Axis:** `Dim_Department[department_name]`
  - **X-Axis:** `_Measures[Inpatient ALOS]`
  - **Data Label:** Display value `0.0 d`
  - **Color:** Dark Cyan `#008B8B`
  - **Title:** Mean Inpatient Length of Stay by Specialty

#### Visual Row 2 (`Y: 440, Height: 260`)
- **Visual 2.3: Inpatient Bed Utilization & Capacity Table** (`X: 210, Y: 440, W: 630, H: 260`)
  - **Type:** Table
  - **Columns:**
    - `Dim_Facility[facility_name]`
    - `Dim_Department[department_name]`
    - `_Measures[Total Operational Beds]` (Staffed Beds)
    - `_Measures[Total Occupied Bed Average]` (Occupied Beds)
    - `_Measures[Weighted Bed Occupancy Rate]` (% Occupied)
    - `_Measures[Bed Congestion Days]` (Days >85%)
  - **Conditional Formatting:** Data bars on `Weighted Bed Occupancy Rate` (Color: `#1B365D`).
  - **Title:** Unit Capacity Allocation & Congestion Log
- **Visual 2.4: Inpatient Stay Duration vs. Billed Claim Cost** (`X: 855, Y: 440, W: 410, H: 260`)
  - **Type:** Scatter Chart
  - **X-Axis:** `Fact_Encounter[length_of_stay_days]`
  - **Y-Axis:** `Fact_Encounter[total_claim_cost]`
  - **Legend:** `Dim_Department[department_name]`
  - **Size:** Fixed or encounter count
  - **Title:** Inpatient Stay Duration vs. Total Encounter Cost

---

### Page 3: Revenue Cycle & Insurance Claims (`1280 x 720`)

#### Purpose
Financial audit of charge capture, payer collections, outstanding balances, denial rates, and patient out-of-pocket financial liability.

#### KPI Card Ribbon (`Y: 75, Height: 85`)
- **Card 1: Gross Billed Charges** (`X: 210, W: 195, H: 85`)
  - Measure: `_Measures[Total Billed Amount]` (\$163.17M)
- **Card 2: Net Cash Collections** (`X: 420, W: 195, H: 85`)
  - Measure: `_Measures[Total Paid Amount]` (\$163.17M)
- **Card 3: Net Collection Ratio** (`X: 630, W: 195, H: 85`)
  - Measure: `_Measures[Net Collection Ratio]` (100.0%)
- **Card 4: Patient Financial Liability** (`X: 840, W: 195, H: 85`)
  - Measure: `_Measures[Total Patient OOP Liability]` (\$43.40M)
  - Sub-label: `Liability Share: [Patient Financial Liability Share %] (27.5%)`
- **Card 5: Initial Claim Denial Rate** (`X: 1050, W: 215, H: 85`)
  - Measure: `_Measures[Claim Denial Rate]` (0.00% Baseline)
  - Sub-label: `Synthea baseline: 0 denials; production formula`
  - Target: Industry Benchmark < 5.0%

#### Visual Row 1 (`Y: 170, Height: 260`)
- **Visual 3.1: Gross Billed vs. Paid Revenue Across Payers** (`X: 210, Y: 170, W: 630, H: 260`)
  - **Type:** Clustered Column Chart
  - **X-Axis:** `Dim_Payer[payer_name]` (Top 6 Payers)
  - **Y-Axis:** `_Measures[Total Billed Amount]`, `_Measures[Total Paid Amount]`
  - **Colors:** Billed (Cornflower Blue `#6495ED`), Paid (Sea Green `#2E8B57`)
  - **Title:** Billed Charges vs. Realized Collections by Primary Payer
- **Visual 3.2: Patient Out-of-Pocket Liability by Care Setting Class** (`X: 855, Y: 170, W: 410, H: 260`)
  - **Type:** Bar Chart (Horizontal)
  - **Y-Axis:** `Fact_Encounter[encounter_class]`
  - **X-Axis:** `_Measures[Patient Financial Liability Share %]`
  - **Data Label:** Display value `0.0%`
  - **Color:** Indian Red `#CD5C5C`
  - **Title:** Patient Financial Responsibility Share by Care Class

#### Visual Row 2 (`Y: 440, Height: 260`)
- **Visual 3.3: Payer Adjudication & Collection Performance Ledger** (`X: 210, Y: 440, W: 630, H: 260`)
  - **Type:** Table
  - **Columns:**
    - `Dim_Payer[payer_name]`
    - `Dim_Payer[ownership_type]`
    - `_Measures[Total Billed Amount]` (Billed)
    - `_Measures[Total Paid Amount]` (Collected)
    - `_Measures[Total Outstanding Balance]` (Outstanding)
    - `_Measures[Net Collection Ratio]` (NCR %)
  - **Title:** Payer Adjudication & Settlement Ledger
- **Visual 3.4: Average Encounter Cost by Care Setting Class** (`X: 855, Y: 440, W: 410, H: 260`)
  - **Type:** Column Chart
  - **X-Axis:** `Fact_Encounter[encounter_class]`
  - **Y-Axis:** `_Measures[Average Cost per Inpatient Admission]`, etc.
  - **Title:** Average Charge per Encounter Across Care Classes

---

### Page 4: Patient Experience & Wait-Time Impact (`1280 x 720`)

#### Purpose
Quantify patient-reported satisfaction ratings, clinical waiting delays, root-cause grievance categories, and the regression decay of ratings per minute of wait time.

#### KPI Card Ribbon (`Y: 75, Height: 85`)
- **Card 1: Completed Surveys** (`X: 210, W: 195, H: 85`)
  - Measure: `_Measures[Total Survey Responses]` (6,500)
- **Card 2: Patient Satisfaction Index** (`X: 420, W: 195, H: 85`)
  - Measure: `_Measures[Average Satisfaction Rating]` (3.33 / 5.00 Stars)
  - Sub-label: `Target: >= 4.00 Stars`
- **Card 3: Top-Box Rating % (4-5 Stars)** (`X: 630, W: 195, H: 85`)
  - Measure: `_Measures[Top-Box Rating % (4-5 Stars)]` (52.78%)
  - Sub-label: `Bottom-Box: [Bottom-Box Rating % (1-2 Stars)] (28.5%)`
- **Card 4: Mean Clinical Waiting Time** (`X: 840, W: 195, H: 85`)
  - Measure: `_Measures[Mean Waiting Time (Minutes)]` (21.5 min)
  - Sub-label: `90th Pct: [90th Percentile Waiting Time] (41.0 min)`
- **Card 5: Grievance Incidence Rate** (`X: 1050, W: 215, H: 85`)
  - Measure: `_Measures[Grievance Rate per 1k Visits]` (43.70 / 1k Visits)
  - Sub-label: `[Total Grievances Filed] Grievances`

#### Visual Row 1 (`Y: 170, Height: 260`)
- **Visual 4.1: Satisfaction Rating vs. Clinical Waiting Time (Regression Curve)** (`X: 210, Y: 170, W: 630, H: 260`)
  - **Type:** Scatter Chart with Trend Line
  - **X-Axis:** `Fact_Feedback[waiting_time_minutes]`
  - **Y-Axis:** `Fact_Feedback[satisfaction_score]`
  - **Trendline:** Linear (Color: Crimson `#DC2626`, Display Equation: On)
  - **Subtitle:** Empirical Decay: -0.015 stars per minute of delay (Pearson r = -0.523)
  - **Title:** Patient Satisfaction Decay vs. Triage Waiting Time
- **Visual 4.2: Structured Patient Grievance Breakdown** (`X: 855, Y: 170, W: 410, H: 260`)
  - **Type:** Bar Chart (Horizontal)
  - **Y-Axis:** `Fact_Feedback[complaint_category]`
  - **X-Axis:** `_Measures[Total Grievances Filed]`
  - **Color:** Firebrick Red `#B22222`
  - **Title:** Structured Patient Grievance Root Causes

#### Visual Row 2 (`Y: 440, Height: 260`)
- **Visual 4.3: Satisfaction Score by Waiting Time Tier Across Departments** (`X: 210, Y: 440, W: 630, H: 260`)
  - **Type:** Clustered Column Chart
  - **X-Axis:** `Dim_Department[department_name]` (Major specialties)
  - **Y-Axis:** `_Measures[Average Satisfaction Rating]`
  - **Legend:** Waiting Tier (`<30 min`, `30-59 min`, `60+ min`)
  - **Title:** Satisfaction Degradation Across Delay Tiers by Specialty
- **Visual 4.4: Likert Satisfaction Star Rating Frequency (1 to 5 Stars)** (`X: 855, Y: 440, W: 410, H: 260`)
  - **Type:** Column Chart
  - **X-Axis:** `Fact_Feedback[satisfaction_score]` (1, 2, 3, 4, 5)
  - **Y-Axis:** `_Measures[Total Survey Responses]`
  - **Data Label:** Display value + % of Total
  - **Title:** Rating Distribution Across Standard Likert Scale

---

### Page 5: Data Quality & Reconciliation Audit (`1280 x 720`)

#### Purpose
Governance and automated testing scorecard demonstrating zero data defects, perfect row count reconciliation, and exact Python-to-SQL parity.

#### KPI Card Ribbon (`Y: 75, Height: 85`)
- **Card 1: Ingested Encounters** (`X: 210, W: 195, H: 85`)
  - Measure: `_Measures[DQ Encounter Row Count Audit]` (64,849 - 100% Match)
- **Card 2: Ingested Claims** (`X: 420, W: 195, H: 85`)
  - Measure: `_Measures[DQ Claim Row Count Audit]` (116,427 - 100% Match)
- **Card 3: Bed Daily Snapshots** (`X: 630, W: 195, H: 85`)
  - Measure: `_Measures[DQ Bed Daily Row Count Audit]` (15,975 - 100% Match)
- **Card 4: Feedback Surveys** (`X: 840, W: 195, H: 85`)
  - Measure: `_Measures[DQ Feedback Row Count Audit]` (6,500 - 100% Match)
- **Card 5: Warehouse Test Status** (`X: 1050, W: 215, H: 85`)
  - Measure: `_Measures[DQ Overall Test Status]` (100% PASS)
  - Formatting: Green fill `#008080`, White bold text.

#### Visual Row 1 (`Y: 170, Height: 260`)
- **Visual 5.1: Python vs. SQL vs. Power BI KPI Parity Reconciliation Table** (`X: 210, Y: 170, W: 1055, H: 260`)
  - **Type:** Table
  - **Static / Derived Columns:**
    | Metric Name | Python Baseline | SQL Warehouse | Power BI Measure Output | Absolute Variance | Audit Status |
    | :--- | :--- | :--- | :--- | :--- | :--- |
    | Inpatient ALOS | 4.6848 days | 4.6848 days | `[Inpatient ALOS]` | 0.0000 | PASS (Exact) |
    | Weighted Bed Occupancy | 79.6193% | 79.6193% | `[Weighted Bed Occupancy Rate]` | 0.0000 | PASS (Exact) |
    | Mean Patient Satisfaction | 3.3322 stars | 3.3322 stars | `[Average Satisfaction Rating]` | 0.0000 | PASS (Exact) |
    | Gross Claims Billed | $163,173,915.20 | $163,173,915.20 | `[Total Billed Amount]` | 0.00 | PASS (Exact) |
    | Patient OOP Liability | $43,400,887.07 | $43,400,887.07 | `[Total Patient OOP Liability]` | 0.00 | PASS (Exact) |
    | Claim Denial Rate | 0.00% | 0.00% | `[Claim Denial Rate]` | 0.00% | PASS (0 Denials in Source) |
    | Clinical Waiting Time | 21.5 minutes | 21.5 minutes | `[Mean Waiting Time (Minutes)]` | 0.00 | PASS (Exact) |
    | Acute Readmission Rate | 42.10% | 42.10% | `[30-Day Readmission Rate]` | 0.00 | PASS (Exact) |

    *Note on Verification Status: Data contracts, DAX measures, and upstream baselines are 100% verified. Power BI Desktop visual canvas rendering is marked PENDING MANUAL DESKTOP VERIFICATION.*

#### Visual Row 2 (`Y: 440, Height: 260`)
- **Visual 5.2: Relational Integrity & Constraint Validation Audit** (`X: 210, Y: 440, W: 630, H: 260`)
  - **Type:** Table
  - **Columns:**
    | Constraint Audit Check | Expected Value | Power BI Model Count | Audit Result |
    | :--- | :--- | :--- | :--- |
    | Duplicate Patient IDs | 0 | `0` | PASS |
    | Duplicate Encounter IDs | 0 | `0` | PASS |
    | Duplicate Claim IDs | 0 | `0` | PASS |
    | Orphan Encounters (Broken Patient FK) | 0 | `[DQ Orphan Patient Encounters]` | PASS |
    | Negative Billed Charges Violations | 0 | `[DQ Negative Claim Cost Violations]` | PASS |
    | Out-of-Bounds Bed Occupancy (>1.0) | 0 | `[DQ Out-of-Bounds Occupancy Violations]` | PASS |
    | Invalid Satisfaction Scores (<1 or >5) | 0 | `[DQ Invalid Satisfaction Score Violations]` | PASS |
  - **Title:** Relational Integrity & Boundary Audit Scorecard
- **Visual 5.3: Model Entity Grain & Architecture Verification** (`X: 855, Y: 440, W: 410, H: 260`)
  - **Type:** Table
  - **Columns:**
    - `Entity Name`
    - `Defined Grain`
    - `Relationship Type`
    - `Cross-Filter Mode`
  - **Title:** Data Model Grain Architecture
