# MediPulse Power BI Visual Specification & Dashboard Layout Blueprint

## 1. Enterprise Design System & Visual Tokens

The MediPulse Power BI report adheres to an executive clinical design system configured for high cognitive clarity, WCAG AA accessibility compliance, and C-Suite decision support.

### Color Palette Tokens
| Token Name | Hex Code | Visual Application | Semantic Meaning |
| :--- | :--- | :--- | :--- |
| **Primary Navy** | `#0F2537` | Header text, brand identity, KPI callout values, active button states | Brand authority, executive structure |
| **Secondary Navy** | `#1E3A8A` | Financial & facility bar series, table accents | Corporate & financial anchor |
| **Slate Gray** | `#4A607A` | Sub-headers, KPI category labels, secondary axis labels, gridlines | Contextual structure, neutral text |
| **Canvas Background** | `#EEF2F6` | Full report canvas background (soft cool-slate) | Soft, anti-glare reading surface, card contrast |
| **Card White** | `#FFFFFF` | Visual container card background, card metrics, contrast text | Content elevation, crisp visual boundaries |
| **Border Gray** | `#E2E8F0` | Visual card outline borders (1px solid) | Clean geometric separation, zero visual clutter |
| **Clinical Teal** | `#0D9488` | Clinical & operational data series, satisfaction bars, scatter bubbles | Clinical precision, operational stability |
| **Warning Amber** | `#D97706` | Patient out-of-pocket exposure, approaching capacity (80%-85%) | Elevated risk, financial exposure |
| **Alert Crimson** | `#DC2626` | Grievance categories, capacity gridlock (>85%), violations | Escalation & quality focus |

### Typography & Canvas Standard
- **Canvas Size:** 16:9 Standard Widescreen (`1280 x 720` pixels), outer padding `16px`, gutters `10px`-`12px`.
- **Global Font Family:** `Segoe UI`.
- **Card KPI Callouts:** `20pt` Bold, Primary Navy `#0F2537` (`categoryLabels.show: false` for generous vertical breathing room and zero clipping).
- **Card Titles & Labels:** `10pt` Bold, Primary Navy `#0F2537` (with optional `8.5pt` `#4A607A` subtitle).
- **Visual Titles & Subtitles:** `11pt` Bold `#0F2537` title + `8.5pt` `#4A607A` contextual subtitle.
- **Axis & Data Labels:** `8.5pt` to `9pt`, Slate Gray `#4A607A`.
- **Container Styling:** Pure White `#FFFFFF` card fill, 1px solid border `#E2E8F0`, `6px`/`8px` internal padding.

---

## 2. Global Layout Shell & Analytical Proportions

Every page shares a cohesive `1280 x 720` executive frame (`x: 16..1264`, `y: 16..704`) with a **Dedicated Left Vertical Rail (`W: 196px`)** and **Asymmetric Analytical Content Grid (`W: 1040px`)** tailored to each page's highest-value charts:

- **Left Vertical Rail (`x: 16, w: 196`):**
  - Brand Box (`y: 16, h: 72`): `MediPulse Health` | `Healthcare Analytics`
  - Vertical `pageNavigator` (`y: 96, h: 224`): 5 readable single-line buttons (`Executive Overview`, `Hospital Operations`, `Revenue Cycle`, `Patient Experience`, `Data Quality Audit`)
  - Left Context Slicer 1 (`y: 328, h: 184`): Vertical list slicer
  - Left Context Slicer 2 (`y: 520, h: 184`): Vertical list slicer (zero duplicate fields with Top Strip)
- **Top Header Strip (`x: 224..1264, y: 16, h: 72`):**
  - Page Title & Subtitle Banner (`x: 224, w: 468, h: 72`)
  - Top Slicer 1 (`x: 704, w: 274, h: 72`, Date Range `Between`)
  - Top Slicer 2 (`x: 990, w: 274, h: 72`, `Dropdown` mode — zero clipping of long carrier/facility names)
- **KPI Cards Band (`x: 224..1264, y: 96, h: 88`):**
  - 5 KPI Cards (`w: 200`, `10px` gutters) with generous callout spacing and zero clipping.

---

## 3. Page-by-Page Visual Specifications (79 Schema-Validated Visuals)

### Page 1: Executive Overview (`16 visuals`)
- **Slicers (4 unique):** `Care Setting Class` (`Fact_Encounter.encounter_class_group`), `Hospital Facility` (`Dim_Facility.facility_name`), `Observation Date Range` (`Dim_Date.Date`), `Primary Payer` (`Dim_Payer.payer_name`).
- **5 KPI Cards:** `Total Unique Patients` (`1,119`), `Inpatient ALOS (Days)` (`4.68`), `Weighted Occupancy` (`79.62%`), `Total Claim Payments` (`$163.17M` — matches `$163.17M` billed), `Avg Satisfaction (1-5)` (`3.33`).
- **4 Main Visuals:**
  - `p1_v1_trajectory` (`lineChart`, `w: 590, h: 250`): Quarterly Encounter Trajectory by Care Setting (`Dim_Date[Year Quarter]`, filtered `Year >= 2016`, Series `Fact_Encounter[encounter_class_group]`).
  - `p1_v2_payer_share` (`clusteredBarChart`, `w: 438, h: 250`): Gross Billed Charges by Payer (Top 6 + Other via `Dim_Payer[payer_group_top6]` — replaces crowded 10-slice donut).
  - `p1_v3_facility_scorecard` (`tableEx`, `w: 590, h: 250`): Facility Performance Scorecard sorted by `Total Encounters` descending.
  - `p1_v4_dept_occupancy` (`clusteredBarChart`, `w: 438, h: 250`): Bed Occupancy Rate by Inpatient Unit (5 bed-bearing units vs. 85% threshold).

### Page 2: Hospital Operations (`16 visuals`)
- **Slicers (4 unique):** `Care Setting Class` (`Fact_Encounter.encounter_class_group`), `Clinical Department` (`Dim_Department.department_name`), `Observation Date Range` (`Dim_Date.Date`), `Hospital Facility` (`Dim_Facility.facility_name`).
- **5 KPI Cards:** `Inpatient Admissions` (`829`), `Inpatient ALOS (Days)` (`4.68`), `Weighted Occupancy` (`79.62%`), `Congestion Days (>85%)` (`21.21%`), `Acute 30-Day Return*` (`39.75%` — dynamic `Fact_Encounter` acute-visit sequence metric per `sql/business_analysis.sql` Query 1.3).
- **4 Main Visuals:**
  - `p2_v1_occupancy_trend` (`lineChart`, `w: 620, h: 250`): Wide Monthly Bed Occupancy Trend by Clinical Unit (`Dim_Date[Year Month]`, 2024-2026).
  - `p2_v2_dept_alos` (`clusteredBarChart`, `w: 408, h: 250`): Mean Inpatient ALOS by Unit (Days).
  - `p2_v3_capacity_table` (`tableEx`, `w: 560, h: 250`): Unit Bed Capacity & Congestion Audit.
  - `p2_v4_stay_vs_cost` (`scatterChart`, `w: 468, h: 250`): Inpatient Stay Duration vs. Mean Admission Cost by Facility (`Dim_Facility[facility_name]`, Size `Total Inpatient Admissions`).

### Page 3: Revenue Cycle (`16 visuals`)
- **Slicers (4 unique):** `Payer Category` (`Dim_Payer.ownership_type`), `Insurance Carrier` (`Dim_Payer.payer_name`), `Service Date Range` (`Dim_Date.Date`), `Hospital Facility` (`Dim_Facility.facility_name`).
- **5 KPI Cards:** `Total Billed Amount` (`$163.17M`), `Total Paid Amount` (`$163.17M`), `Paid-to-Billed Ratio` (`100.00%`), `Patient OOP Share %` (`27.52%`), `Claim Denial Rate*` (`0.00%` dynamic — 0 denials in Synthea baseline).
- **4 Main Visuals:**
  - `p3_v1_billed_vs_paid` (`clusteredBarChart`, `w: 560, h: 266`): Billed vs. Paid Amount by Primary Payer (tall horizontal ranking across all 10 carriers including `Self-Pay / Uninsured`).
  - `p3_v2_oop_by_class` (`clusteredBarChart`, `w: 468, h: 266`): Patient Out-of-Pocket Liability by Care Setting (`Fact_Encounter[encounter_class_group]`).
  - `p3_v3_payer_ledger` (`tableEx`, `w: 560, h: 234`): Payer Adjudication & Balance Ledger.
  - `p3_v4_cost_by_class` (`clusteredBarChart`, `w: 468, h: 234`): Average Encounter Cost by Care Setting.

### Page 4: Patient Experience (`16 visuals`)
- **Slicers (4 unique):** `Star Rating Filter` (`Fact_Feedback.satisfaction_rating_label`), `Clinical Department` (`Dim_Department.department_name`), `Survey Date Range` (`Dim_Date.Date`), `Hospital Facility` (`Dim_Facility.facility_name`).
- **5 KPI Cards:** `Completed Surveys` (`6,500`), `Avg Satisfaction (1-5)` (`3.33`), `Top-Box % (4-5 Stars)` (`52.78%`), `Mean Waiting Time (m)` (`21.5`), `Grievances / 1k Visits` (`43.70`).
- **4 Main Visuals:**
  - `p4_v1_wait_vs_satisfaction` (`scatterChart`, `w: 580, h: 264`): Satisfaction vs. Triage Waiting Time by Department (`Size = Total Survey Responses`; dynamic OLS slope = `-0.0095` stars/min).
  - `p4_v2_grievances_breakdown` (`clusteredBarChart`, `w: 448, h: 264`): Grievance Root Causes (`2,834` complaints across 5 categories; PBIR filter excludes `"No Grievance"` & `"None"`).
  - `p4_v3_dept_experience` (`tableEx`, `w: 580, h: 236`): Departmental Experience & Wait Scorecard.
  - `p4_v4_rating_distribution` (`clusteredColumnChart`, `w: 448, h: 236`): Likert Star Rating Distribution (`"1 Star"` to `"5 Stars"`).

### Page 5: Data Quality Audit (`15 visuals`)
- **Slicers (4 unique):** `Audited Facility` (`Dim_Facility.facility_name`), `Clinical Department` (`Dim_Department.department_name`), `Audit Date Range` (`Dim_Date.Date`), `Primary Payer` (`Dim_Payer.payer_name`).
- **5 KPI Cards:** `Encounters Audited` (`64,849`), `Claims Audited` (`116,427`), `Bed Daily Snapshots` (`15,975`), `Feedback Surveys` (`6,500`), `DQ Overall Test Status` (Dynamic **`PASS`** / `FAIL` / `CHECK REQUIRED`).
- **3 Main Visuals:**
  - `p5_v1_kpi_parity` (`tableEx`, `w: 1040, h: 250`): Full-width Cross-Platform Facility Parity Reconciliation Ledger using conformed `Dim_Facility` metrics.
  - `p5_v2_relational_integrity` (`tableEx`, `w: 570, h: 250`): Relational Integrity & Boundary Violation Audit.
  - `p5_v3_volume_by_facility` (`clusteredBarChart`, `w: 458, h: 250`): Top 7 Facilities by Encounter Volume (`[Top 7 Facility Encounters]` via dynamic `TOPN(7)`).
