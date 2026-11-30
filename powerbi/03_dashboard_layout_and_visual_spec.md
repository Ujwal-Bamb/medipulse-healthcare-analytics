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
| **Clinical Teal** | `#0D9488` | Primary visual data series, positive metrics, high satisfaction | Clinical precision, operational stability |
| **Warning Amber** | `#D97706` | Approaching capacity (80%-85%), outstanding AR, 30-45 min wait times | Elevated risk, requires monitoring |
| **Alert Crimson** | `#DC2626` | Capacity gridlock (>85%), claim denials, wait times >45 min, 1-2 star ratings | Urgent escalation required |

### Typography & Canvas Standard
- **Canvas Size:** 16:9 Standard Widescreen (`1280 x 720` pixels), outer padding `16px`, gutters `10px`-`12px`.
- **Global Font Family:** `Segoe UI` (Power BI default).
- **Card KPI Callouts:** `22pt` Bold, Primary Navy `#0F2537`.
- **Card Titles & Labels:** `9pt` to `11pt` Semi-bold, Slate Gray `#4A607A`.
- **Visual Titles:** `11pt` Bold, Deep Navy `#0F2537`.
- **Axis & Data Labels:** `9pt` to `10pt`, Regular, Slate Gray `#4A607A`.
- **Container Styling:** Pure White `#FFFFFF` card fill, 1px solid border `#E2E8F0`, 4px corner radius.

---

## 2. Global Layout Shell & Navigation Architecture

Every page shares a unified, purposeful executive layout featuring a **Dedicated Left Vertical Rail** (200px wide) and a **Structured Main Content Area** (1036px wide):

```text
+----------------------------------------------------------------------------------------------------+
| 0,0                16,16                             228,16                               1264,16  |
| [OUTER PADDING: 16px]                                                                              |
| +----------------+ +-----------------------------------------------------------------------------+ |
| | [LEFT RAIL]    | | [TOP HEADER STRIP] - Y: 16px, H: 64px                                       | |
| | W: 200px       | | [TITLE BANNER] (W: 376px)  [SLICER 1] (210px) [SLICER 2] (210px) [SLICER 3]  | |
| |                | +-----------------------------------------------------------------------------+ |
| | [BRAND BOX]    | | 228,88                                                             1264,180 | |
| | Y: 16, H: 64   | | [5 KPI CARDS] - Y: 88px, H: 92px (W: 199px-200px each) - Zero Number Clip    | |
| |                | +-----------------------------------------------------------------------------+ |
| | [PAGE NAV]     | | 228,188                                752,188                      1264,438| |
| | Y: 88, H: 224  | | [MAIN VISUAL 1] - W: 512px, H: 250px   [MAIN VISUAL 2] - W: 512px, H: 250px | |
| | (5 Nav Items)  | +-----------------------------------------------------------------------------+ |
| |                | | 228,446                                752,446                      1264,704| |
| | [SLICER LEFT 1]| | [MAIN VISUAL 3] - W: 512px, H: 258px   [MAIN VISUAL 4] - W: 512px, H: 258px | |
| | Y: 320, H: 186 | | (Note: Page 5 features a full 1036px-wide Cross-Facility Parity Ledger)     | |
| |                | +-----------------------------------------------------------------------------+ |
| | [SLICER LEFT 2]|                                                                                 |
| | Y: 514, H: 190 |                                                                                 |
| +----------------+                                                                                 |
| [BOTTOM PADDING: 16px] (Ends exactly at Y: 704px of 720px)                                         |
+----------------------------------------------------------------------------------------------------+
```

### Visual Shell Components
1. **Left Vertical Rail ($X: 16, W: 200$):**
   - **Brand Box ($Y: 16, H: 64$):** MediPulse Healthcare Intelligence branding and executive subtitle.
   - **Page Navigation (`pageNavigator`, $Y: 88, H: 224$):** Vertical page navigation menu linking all 5 pages (`Executive Overview`, `Hospital Operations`, `Revenue Cycle`, `Patient Experience`, `Data Quality Audit`) with zero text wrapping.
   - **Left Context Slicer 1 ($Y: 320, H: 186$):** Primary care setting or category filter.
   - **Left Context Slicer 2 ($Y: 514, H: 190$):** Hospital facility or specialty filter.
2. **Top Header Strip ($X: 228, Y: 16, H: 64$):**
   - **Title Banner ($W: 376$):** Page title (13pt Bold `#0F2537`) and contextual subtitle (9pt `#4A607A`).
   - **Top Slicers ($W: 210$ each):** Three horizontal slicers (Observation Date Range, Clinical Department, Primary Payer) aligned side-by-side with zero control clipping.
3. **KPI Cards Band ($X: 228, Y: 88, H: 92$):**
   - 5 KPI cards ($W: 199\text{ px}-200\text{ px}$ each, $H: 92\text{ px}$).
   - Callout value: **22 pt Bold Deep Navy** (`#0F2537`).
   - Category title: **9 pt Slate Gray** (`#4A607A`).
   - Generous height guarantees **zero clipping of numbers under normal views**.
4. **Main Visuals Grid ($X: 228, Y: 188$ to $Y: 704$):**
   - Row 1 ($Y: 188, H: 250$): Two side-by-side visual cards ($W: 512\text{ px}$ each, 12px gutter).
   - Row 2 ($Y: 446, H: 258$): Two side-by-side visual cards ($W: 512\text{ px}$ each, 12px gutter).
   - *Page 5 Special Layout:* Visual 5.1 spans full $1036\text{ px}$ width across Row 1 for detailed multi-column facility parity reporting.

---

## 3. Page-by-Page Visual Specifications

---

### Page 1: Executive Overview (`1280 x 720`)

#### Purpose
Executive briefing synthesizing operational volume, acute inpatient velocity, bed utilization, realized collections, and patient satisfaction.

#### Left Vertical Rail ($X: 16, W: 200$)
- **Brand Card:** `MediPulse Health` | `Executive Intelligence Suite` ($Y: 16, H: 64$)
- **Page Navigator:** Vertical menu linking 5 report pages ($Y: 88, H: 224$)
- **Left Slicer 1:** `Fact_Encounter[encounter_class]` (Care Setting Class, $Y: 320, H: 186$)
- **Left Slicer 2:** `Dim_Facility[facility_name]` (Hospital Facility, $Y: 514, H: 190$)

#### Top Header Strip ($X: 228, Y: 16, H: 64$)
- **Header Banner:** `MediPulse Analytics | Executive Overview` (Subtitle: Network Clinical Performance, ALOS, Bed Occupancy & Collections)
- **Top Slicer 1:** `Dim_Date[Date]` (Observation Period, $W: 210$)
- **Top Slicer 2:** `Dim_Department[department_name]` (Clinical Department, $W: 210$)
- **Top Slicer 3:** `Dim_Payer[payer_name]` (Primary Payer, $W: 210$)

#### KPI Card Ribbon ($Y: 88, H: 92$)
1. **Total Patients:** `[Total Unique Patients]` (1,119)
2. **Inpatient ALOS:** `[Inpatient ALOS]` (4.68 Days)
3. **Bed Occupancy Rate:** `[Weighted Bed Occupancy Rate]` (79.62%)
4. **Realized Collections:** `[Total Realized Collections]` (\$163.17M)
5. **Patient Satisfaction:** `[Average Patient Satisfaction]` (3.33 / 5.00 Stars)

#### Main Visuals Grid
- **Visual 1.1: Quarterly Encounter Trajectory by Care Setting** (`lineChart`, $X: 228, Y: 188, W: 512, H: 250$)
  - X: `Dim_Date[Date]`, Series: `Fact_Encounter[encounter_class]`, Y: `[Total Encounters]`
- **Visual 1.2: Gross Billed Charges by Primary Payer** (`donutChart`, $X: 752, Y: 188, W: 512, H: 250$)
  - Category: `Dim_Payer[payer_name]`, Values: `[Total Billed Amount]`
- **Visual 1.3: Facility Performance Scorecard** (`tableEx`, $X: 228, Y: 446, W: 512, H: 258$)
  - Rows: `Dim_Facility[facility_name]`
  - Columns: `Total Encounters`, `Inpatient ALOS`, `Weighted Bed Occupancy Rate`, `Total Facility Cost (Encounters)`, `Average Satisfaction Rating`
- **Visual 1.4: Departmental Bed Occupancy vs. 85% Congestion Cue** (`clusteredColumnChart`, $X: 752, Y: 446, W: 512, H: 258$)
  - X: `Dim_Department[department_name]`, Y: `[Weighted Bed Occupancy Rate]`

---

### Page 2: Hospital Operations & Bed Capacity (`1280 x 720`)

#### Purpose
Operational monitoring of inpatient admissions, bed availability, unit congestion, length of stay, and readmission risk.

#### Left Vertical Rail ($X: 16, W: 200$)
- **Brand Card:** `MediPulse Health` | `Executive Intelligence Suite` ($Y: 16, H: 64$)
- **Page Navigator:** Vertical menu ($Y: 88, H: 224$)
- **Left Slicer 1:** `Fact_Encounter[encounter_class]` (Encounter Class, $Y: 320, H: 186$)
- **Left Slicer 2:** `Dim_Department[department_name]` (Clinical Specialty, $Y: 514, H: 190$)

#### Top Header Strip ($X: 228, Y: 16, H: 64$)
- **Header Banner:** `MediPulse Analytics | Hospital Operations` (Subtitle: Inpatient Admissions, Discharge Velocity, Unit Capacity & Congestion Risk)
- **Top Slicer 1:** `Dim_Date[Date]` (Admission Date Range, $W: 210$)
- **Top Slicer 2:** `Dim_Department[department_name]` (Inpatient Bed Department, $W: 210$)
- **Top Slicer 3:** `Dim_Facility[facility_name]` (Hospital Facility, $W: 210$)

#### KPI Card Ribbon ($Y: 88, H: 92$)
1. **Inpatient Admissions:** `[Total Inpatient Admissions]` (3,576)
2. **Inpatient ALOS:** `[Inpatient ALOS]` (4.68 Days)
3. **Bed Occupancy Rate:** `[Weighted Bed Occupancy Rate]` (79.62%)
4. **Congestion Days (>85%):** `[Congestion Frequency % (>85%)]` (15.20%)
5. **30-Day Readmissions\*:** `[30-Day Readmission Rate]` (42.10% synthetic baseline)

#### Main Visuals Grid
- **Visual 2.1: Bed Occupancy Trend Over Time by Department** (`lineChart`, $X: 228, Y: 188, W: 512, H: 250$)
  - X: `Dim_Date[Date]`, Series: `Dim_Department[department_name]`, Y: `[Weighted Bed Occupancy Rate]`
- **Visual 2.2: Mean Inpatient Length of Stay by Specialty (Days)** (`clusteredBarChart`, $X: 752, Y: 188, W: 512, H: 250$)
  - Y: `Dim_Department[department_name]`, X: `[Inpatient ALOS]`
- **Visual 2.3: Unit Capacity & Congestion Inventory Table** (`tableEx`, $X: 228, Y: 446, W: 512, H: 258$)
  - Rows: `Dim_Department[department_name]`
  - Columns: `Total Occupied Bed-Days`, `Total Available Bed-Days`, `Weighted Bed Occupancy Rate`, `Congestion Frequency % (>85%)`, `Average Available Beds`
- **Visual 2.4: Inpatient Stay Duration vs. Inpatient Daily Cost** (`scatterChart`, $X: 752, Y: 446, W: 512, H: 258$)
  - Details: `Dim_Department[department_name]`, X: `[Inpatient ALOS]`, Y: `[Average Cost per Inpatient Day]`

---

### Page 3: Revenue Cycle & Insurance Claims (`1280 x 720`)

#### Purpose
Financial monitoring of gross billed charges, payer reimbursement velocity, outstanding AR balances, net collection ratios, and patient out-of-pocket financial liability.

#### Left Vertical Rail ($X: 16, W: 200$)
- **Brand Card:** `MediPulse Health` | `Executive Intelligence Suite` ($Y: 16, H: 64$)
- **Page Navigator:** Vertical menu ($Y: 88, H: 224$)
- **Left Slicer 1:** `Fact_Claim[claim_status]` (Claim Status: Closed/Paid, $Y: 320, H: 186$)
- **Left Slicer 2:** `Dim_Payer[ownership_type]` (Payer Category: Government, Private, Self-Pay, $Y: 514, H: 190$)

#### Top Header Strip ($X: 228, Y: 16, H: 64$)
- **Header Banner:** `MediPulse Analytics | Revenue Cycle` (Subtitle: Gross Billed Charges, Adjudication, Collections & Patient OOP Share)
- **Top Slicer 1:** `Dim_Date[Date]` (Service Date Range, $W: 210$)
- **Top Slicer 2:** `Dim_Payer[payer_name]` (Insurance Carrier, $W: 210$)
- **Top Slicer 3:** `Dim_Facility[facility_name]` (Hospital Facility, $W: 210$)

#### KPI Card Ribbon ($Y: 88, H: 92$)
1. **Total Billed Amount:** `[Total Billed Amount]` (\$163.17M)
2. **Total Paid Amount:** `[Total Paid Amount]` (\$163.17M)
3. **Net Collection Ratio:** `[Net Collection Ratio]` (100.00%)
4. **Patient OOP Share %:** `[Patient Financial Liability Share %]` (27.52%)
5. **Claim Denial Rate\*:** `[Claim Denial Rate]` (0.00% Synthea baseline)

#### Main Visuals Grid
- **Visual 3.1: Gross Billed vs. Realized Paid Charges by Primary Payer** (`clusteredColumnChart`, $X: 228, Y: 188, W: 512, H: 250$)
  - X: `Dim_Payer[payer_name]`, Y: `[Total Billed Amount]`, `[Total Paid Amount]`
- **Visual 3.2: Patient Out-of-Pocket Liability by Care Setting Class** (`clusteredBarChart`, $X: 752, Y: 188, W: 512, H: 250$)
  - Y: `Fact_Encounter[encounter_class]`, X: `[Patient Out-of-Pocket Liability]`
- **Visual 3.3: Payer Adjudication & Collections Settlement Ledger** (`tableEx`, $X: 228, Y: 446, W: 512, H: 258$)
  - Rows: `Dim_Payer[payer_name]`
  - Columns: `Total Claims Incurred`, `Total Billed Amount`, `Total Paid Amount`, `Net Collection Ratio`, `Outstanding Balance Amount`
- **Visual 3.4: Average Charge per Encounter by Care Setting Class** (`clusteredColumnChart`, $X: 752, Y: 446, W: 512, H: 258$)
  - X: `Fact_Encounter[encounter_class]`, Y: `[Average Charge per Encounter]`

---

### Page 4: Patient Experience & Wait-Time Impact (`1280 x 720`)

#### Purpose
Patient experience monitoring analyzing post-encounter satisfaction scores, clinical waiting times, high-delay impacts, and structured grievance root causes.

#### Left Vertical Rail ($X: 16, W: 200$)
- **Brand Card:** `MediPulse Health` | `Executive Intelligence Suite` ($Y: 16, H: 64$)
- **Page Navigator:** Vertical menu ($Y: 88, H: 224$)
- **Left Slicer 1:** `Fact_Feedback[satisfaction_score]` (Rating Stars: 1-5, $Y: 320, H: 186$)
- **Left Slicer 2:** `Dim_Department[department_name]` (Surveyed Specialty, $Y: 514, H: 190$)

#### Top Header Strip ($X: 228, Y: 16, H: 64$)
- **Header Banner:** `MediPulse Analytics | Patient Experience` (Subtitle: Satisfaction Scores, Triage Waiting Delays & Grievance Distributions)
- **Top Slicer 1:** `Dim_Date[Date]` (Feedback Survey Date, $W: 210$)
- **Top Slicer 2:** `Dim_Department[department_name]` (Clinical Department, $W: 210$)
- **Top Slicer 3:** `Dim_Facility[facility_name]` (Hospital Facility, $W: 210$)

#### KPI Card Ribbon ($Y: 88, H: 92$)
1. **Completed Surveys:** `[Completed Surveys]` (6,500)
2. **Average Satisfaction:** `[Average Satisfaction Rating]` (3.33 / 5.00 Stars)
3. **Top-Box % (4-5 Stars):** `[Top-Box Rating % (4-5 Stars)]` (52.80%)
4. **Mean Waiting Time:** `[Mean Waiting Time (Minutes)]` (21.5 Minutes)
5. **Grievances per 1k Visits:** `[Grievance Rate per 1k Visits]` (43.70 per 1,000)

#### Main Visuals Grid
- **Visual 4.1: Satisfaction Rating vs. Clinical Waiting Time by Department** (`scatterChart`, $X: 228, Y: 188, W: 512, H: 250$)
  - Details: `Dim_Department[department_name]`, X: `[Mean Waiting Time (Minutes)]`, Y: `[Average Satisfaction Rating]`
- **Visual 4.2: Grievance Root Causes by Category (Excluding No Grievance)** (`clusteredBarChart`, $X: 752, Y: 188, W: 512, H: 250$)
  - Y: `Fact_Feedback[complaint_category]`, X: `[Total Grievances Filed]`
- **Visual 4.3: Departmental Patient Experience & Waiting Scorecard** (`tableEx`, $X: 228, Y: 446, W: 512, H: 258$)
  - Rows: `Dim_Department[department_name]`
  - Columns: `Total Survey Responses`, `Average Satisfaction Rating`, `Top-Box Rating % (4-5 Stars)`, `Mean Waiting Time (Minutes)`, `90th Percentile Waiting Time`, `Total Grievances Filed`
- **Visual 4.4: Likert Star Rating Distribution (1 to 5 Stars)** (`clusteredColumnChart`, $X: 752, Y: 446, W: 512, H: 258$)
  - X: `Fact_Feedback[satisfaction_score]`, Y: `[Total Survey Responses]`

---

### Page 5: Data Quality & Reconciliation Audit (`1280 x 720`)

#### Purpose
Governance and automated warehouse verification dashboard auditing row counts, mathematical parity between Python and SQL, referential integrity, and physical boundary constraints.

#### Left Vertical Rail ($X: 16, W: 200$)
- **Brand Card:** `MediPulse Health` | `Executive Intelligence Suite` ($Y: 16, H: 64$)
- **Page Navigator:** Vertical menu ($Y: 88, H: 224$)
- **Left Slicer 1:** `Dim_Facility[facility_name]` (Audited Facility, $Y: 320, H: 186$)
- **Left Slicer 2:** `Dim_Department[department_name]` (Audited Department, $Y: 514, H: 190$)

#### Top Header Strip ($X: 228, Y: 16, H: 64$)
- **Header Banner:** `MediPulse Analytics | Data Quality Audit` (Subtitle: Cross-Platform Warehouse Verification, Parity & Integrity Suite)
- **Top Slicer 1:** `Dim_Date[Date]` (Audit Observation Date, $W: 210$)
- **Top Slicer 2:** `Dim_Facility[facility_name]` (Facility Filter, $W: 210$)
- **Top Slicer 3:** `Dim_Department[department_name]` (Department Filter, $W: 210$)

#### KPI Card Ribbon ($Y: 88, H: 92$)
1. **Ingested Encounters Audit:** `[DQ Encounter Row Count Audit]` (64,849)
2. **Ingested Claims Audit:** `[DQ Claim Row Count Audit]` (116,427)
3. **Bed Daily Snapshots Audit:** `[DQ Bed Daily Row Count Audit]` (15,975)
4. **Feedback Surveys Audit:** `[DQ Feedback Row Count Audit]` (6,500)
5. **Warehouse Integrity Status:** `[DQ Overall Test Status]` (**PASS** — dynamic multi-condition evaluation)

#### Main Visuals Grid
- **Visual 5.1: Cross-Platform Metric Parity Reconciliation Ledger by Hospital Facility** (`tableEx`, $X: 228, Y: 188, W: 1036, H: 250$)
  - Full-width ledger providing complete visibility across all 8 conformed facility metrics:
  - Rows: `Dim_Facility[facility_name]`
  - Columns: `Total Encounters`, `Inpatient ALOS`, `Weighted Bed Occupancy Rate`, `Total Facility Cost (Encounters)`, `Patient Out-of-Pocket Liability`, `Average Satisfaction Rating`, `Mean Waiting Time (Minutes)`, `Total Grievances Filed`
- **Visual 5.2: Relational Integrity & Boundary Violation Audit** (`tableEx`, $X: 228, Y: 446, W: 512, H: 258$)
  - Rows: `Dim_Facility[facility_name]`
  - Columns: `DQ Orphan Patient Encounters` (0), `DQ Negative Claim Cost Violations` (0), `DQ Out-of-Bounds Occupancy Violations` (0), `DQ Invalid Satisfaction Score Violations` (0)
- **Visual 5.3: Encounters Ingested Volume by Hospital Facility** (`clusteredBarChart`, $X: 752, Y: 446, W: 512, H: 258$)
  - Y: `Dim_Facility[facility_name]`, X: `[Total Encounters]`
