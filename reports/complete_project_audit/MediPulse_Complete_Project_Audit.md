# MediPulse Healthcare Analytics — Complete Power BI Project Audit

- **Generated:** 2026-12-30 20:11:31
- **Project:** `powerbi/MediPulse_Dashboard.pbip`
- **Model Culture:** `en-IN` | **Source Query Culture:** `en-IN`

## 1. Project Inventory Summary

| Metric | Exact Count |
| :--- | ---: |
| Tables | 21 |
| Total Columns | 195 |
| Total Measures | 191 |
| Relationships | 36 (30 active, 6 inactive) |
| Report Pages | 5 |
| Total Visuals | 119 |
| Visual Type: `actionButton` | 25 |
| Visual Type: `card` | 30 |
| Visual Type: `clusteredBarChart` | 9 |
| Visual Type: `clusteredColumnChart` | 3 |
| Visual Type: `donutChart` | 1 |
| Visual Type: `image` | 5 |
| Visual Type: `lineChart` | 5 |
| Visual Type: `scatterChart` | 2 |
| Visual Type: `slicer` | 18 |
| Visual Type: `tableEx` | 6 |
| Visual Type: `textbox` | 15 |

## 2. Semantic Model Tables

| Table | Role | Rows | Columns | Measures | Mode | Source |
| :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| `DQ_Check_Catalog` | Utility / Audit Catalog | 8 | 2 | 0 | import | `Inline M #table` |
| `DQ_Coverage_Bucket` | Utility / Audit Catalog | 5 | 2 | 0 | import | `Inline M #table` |
| `DQ_Domain_Catalog` | Utility / Audit Catalog | 3 | 2 | 0 | import | `Inline M #table` |
| `Dim_Date` | Dimension |  | 16 | 0 | import | `Calculated / Other` |
| `Dim_Department` | Dimension | 10 | 5 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\departments.csv` |
| `Dim_Facility` | Dimension | 798 | 8 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\organizations_cleaned.csv` |
| `Dim_Operations_Date` | Dimension |  | 11 | 0 | import | `Calculated / Other` |
| `Dim_Patient` | Dimension | 1119 | 18 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\patients_cleaned.csv` |
| `Dim_Payer` | Dimension | 10 | 9 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\payers_cleaned.csv` |
| `Dim_Provider` | Dimension | 798 | 9 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\providers_cleaned.csv` |
| `Dim_Service_Date` | Dimension |  | 4 | 0 | import | `Calculated / Other` |
| `Dim_Survey_Date` | Dimension |  | 6 | 0 | import | `Calculated / Other` |
| `Fact_Bed_Daily` | Fact | 15975 | 7 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\fact_bed_daily.csv` |
| `Fact_Claim` | Fact | 116427 | 10 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\claims_cleaned.csv` |
| `Fact_Claim_Transaction` | Fact | 1262456 | 10 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\claims_transactions_cleaned.csv` |
| `Fact_Condition` | Fact | 40636 | 11 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\conditions_clinical.csv` |
| `Fact_Encounter` | Fact | 64849 | 22 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\encounters_cleaned.csv` |
| `Fact_Feedback` | Fact | 6500 | 12 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\fact_feedback.csv` |
| `Fact_Medication` | Fact | 51578 | 17 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\medications_clinical.csv` |
| `Fact_Procedure` | Fact | 180579 | 13 | 0 | import | `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\procedures_clinical.csv` |
| `_Measures` | Measure Container | 1 | 1 | 191 | import | `Calculated / Other` |

## 3. Relationships Inventory

| From | To | Cardinality | Cross-Filter | Active |
| :--- | :--- | :--- | :--- | :--- |
| `Fact_Encounter.start_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Encounter.stop_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `False` |
| `Fact_Bed_Daily.date_id` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim.service_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Feedback.feedback_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim_Transaction.transaction_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Encounter.patient_id` | `Dim_Patient.patient_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim.patient_id` | `Dim_Patient.patient_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Feedback.patient_id` | `Dim_Patient.patient_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim_Transaction.patient_id` | `Dim_Patient.patient_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Encounter.facility_id` | `Dim_Facility.facility_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Bed_Daily.facility_id` | `Dim_Facility.facility_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Feedback.facility_id` | `Dim_Facility.facility_id` | `many:one` | `oneDirection` | `True` |
| `Dim_Provider.facility_id` | `Dim_Facility.facility_id` | `many:one` | `oneDirection` | `False` |
| `Fact_Encounter.department_id` | `Dim_Department.department_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Bed_Daily.department_id` | `Dim_Department.department_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Feedback.department_id` | `Dim_Department.department_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Encounter.provider_id` | `Dim_Provider.provider_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim.provider_id` | `Dim_Provider.provider_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Encounter.payer_id` | `Dim_Payer.payer_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim.primary_payer_id` | `Dim_Payer.payer_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim_Transaction.claim_id` | `Fact_Claim.claim_id` | `many:one` | `oneDirection` | `False` |
| `Fact_Bed_Daily.date_id` | `Dim_Operations_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Claim.service_date` | `Dim_Service_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Encounter.start_date` | `Dim_Service_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Feedback.feedback_date` | `Dim_Survey_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Condition.start_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Condition.patient_id` | `Dim_Patient.patient_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Condition.encounter_id` | `Fact_Encounter.encounter_id` | `many:one` | `oneDirection` | `False` |
| `Fact_Procedure.start_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Procedure.patient_id` | `Dim_Patient.patient_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Procedure.encounter_id` | `Fact_Encounter.encounter_id` | `many:one` | `oneDirection` | `False` |
| `Fact_Medication.start_date` | `Dim_Date.Date` | `many:one` | `oneDirection` | `True` |
| `Fact_Medication.patient_id` | `Dim_Patient.patient_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Medication.payer_id` | `Dim_Payer.payer_id` | `many:one` | `oneDirection` | `True` |
| `Fact_Medication.encounter_id` | `Fact_Encounter.encounter_id` | `many:one` | `oneDirection` | `False` |

## 4. Page-by-Page Visual Audit (All 5 Pages, 119 Visuals)

### Executive Overview (`0e6391ecfd172dd602ef`, 1440×810, 23 visuals)

| Visual ID | Title | Type | Pos (`x, y, w×h`) | Measures / Columns | Filters / Defaults |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `p1_kpi_age` | Average Patient Age | `card` | `612,108,194×86` | Card Average Patient Age | — |
| `p1_kpi_billed` | Total Billed Amount | `card` | `818,108,194×86` | Card Total Billed | — |
| `p1_kpi_encounters` | Total Encounters | `card` | `200,108,194×86` | Card Total Encounters | — |
| `p1_kpi_inpatient` | Inpatient Admissions | `card` | `1230,108,194×86` | Card Inpatient Admissions | — |
| `p1_kpi_paid` | Total Paid Amount | `card` | `1024,108,194×86` | Card Total Paid | — |
| `p1_kpi_patients` | Unique Patients | `card` | `406,108,194×86` | Total Unique Patients | — |
| `p1_slicer_date` | Observation Date (Default 2016–2026) | `slicer` | `642,12,286×86` | Dim_Date[Date] | Slicer: ['2016-01-01T00:00:00', '2026-12-04T00:00:00'] |
| `p1_slicer_dept` | Department | `slicer` | `1204,12,220×86` | Dim_Department[department_short_name] | — |
| `p1_slicer_facility` | Facility | `slicer` | `940,12,252×86` | Dim_Facility[facility_name] | — |
| `p1_v1_trend` | Patient Admissions Trend | `lineChart` | `200,206,700×288` | Total Encounters; Dim_Date[Year] | p1_v1_date_default_2016 |
| `p1_v2_encounter_mix` | Admissions by Encounter Type | `clusteredBarChart` | `912,206,512×288` | Total Encounters; Fact_Encounter[encounter_class_group]; Fact_Encounter[encounter_class_short] | — |
| `p1_v3_age_group` | Patients by Age Group | `clusteredColumnChart` | `200,500,340×296` | Total Unique Patients; Dim_Patient[age_group] | — |
| `p1_v4_dept_admissions` | Admissions by Department | `clusteredBarChart` | `552,500,444×296` | Total Encounters; Dim_Department[department_short_name] | — |
| `p1_v5_top_facilities` | Top 7 Facilities by Admissions | `clusteredBarChart` | `1008,500,416×296` | Top 7 Facility Encounters; Dim_Facility[facility_name] | — |
| `pg_header` | pg_header | `textbox` | `200,16,430×72` | — | — |
| `sb_brand` | sb_brand | `textbox` | `68,19,108×48` | — | — |
| `sb_footer` | sb_footer | `textbox` | `14,622,154×52` | — | — |
| `sb_logo` | sb_logo | `image` | `16,18,46×46` | — | — |
| `sb_nav_1` | sb_nav_1 | `actionButton` | `12,104,158×38` | — | — |
| `sb_nav_2` | sb_nav_2 | `actionButton` | `12,152,158×38` | — | — |
| `sb_nav_3` | sb_nav_3 | `actionButton` | `12,200,158×38` | — | — |
| `sb_nav_4` | sb_nav_4 | `actionButton` | `12,248,158×38` | — | — |
| `sb_nav_5` | sb_nav_5 | `actionButton` | `12,296,158×38` | — | — |

### Hospital Operations (`1f74a2fdee283ee713f0`, 1440×810, 25 visuals)

| Visual ID | Title | Type | Pos (`x, y, w×h`) | Measures / Columns | Filters / Defaults |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `p2_kpi_admissions` | Inpatient Admissions | `card` | `200,94,194×82` | Card Inpatient Admissions | — |
| `p2_kpi_alos` | Avg. Length of Stay | `card` | `406,94,194×82` | Card Inpatient ALOS | — |
| `p2_kpi_capacity` | Total Bed Capacity | `card` | `1024,94,194×82` | Card Total Bed Capacity | — |
| `p2_kpi_free_beds` | Available Beds (Free) | `card` | `818,94,194×82` | Card Available Free Beds | — |
| `p2_kpi_occupancy` | Bed Occupancy Rate | `card` | `612,94,194×82` | Card Bed Occupancy Rate | — |
| `p2_kpi_readmission` | 30-Day Readmission Rate | `card` | `1230,94,194×82` | Card Acute 30-Day Return | — |
| `p2_slicer_class` | Encounter Type | `slicer` | `1254,10,170×78` | Fact_Encounter[encounter_class_group] | — |
| `p2_slicer_date` | Bed Snapshot Date (Default 2024–2026) | `slicer` | `552,10,276×78` | Dim_Operations_Date[Date] | Slicer: ['2024-01-01T00:00:00', '2026-11-30T00:00:00'] |
| `p2_slicer_dept` | Department | `slicer` | `1052,10,190×78` | Dim_Department[department_short_name] | — |
| `p2_slicer_facility` | Facility | `slicer` | `840,10,200×78` | Dim_Facility[facility_name] | — |
| `p2_v1_occ_trend` | Bed Occupancy Trend by Unit | `lineChart` | `200,186,548×290` | Weighted Bed Occupancy Rate; Dim_Department[department_short_name]; Dim_Operations_Date[Year Quarter] | — |
| `p2_v2_fac_util` | Bed Utilization by Facility | `clusteredBarChart` | `760,186,312×290` | Weighted Bed Occupancy Rate; Dim_Facility[facility_name] | — |
| `p2_v3_dept_inp` | Inpatient Admissions by Dept | `clusteredBarChart` | `1084,186,340×290` | Total Inpatient Admissions; Dim_Department[department_short_name] | — |
| `p2_v4_dept_alos` | Avg. Length of Stay by Dept | `clusteredBarChart` | `200,486,266×312` | Inpatient ALOS; Dim_Department[department_short_name] | — |
| `p2_v5_adm_disc_trend` | Admissions & Discharges Trend | `lineChart` | `478,486,416×312` | Total Inpatient Admissions; Total Inpatient Discharges; Dim_Date[Year] | p2_v5_date_default_2016 |
| `p2_v6_fac_summary` | Facility Operational Summary | `tableEx` | `906,486,518×312` | Card Bed Occupancy Rate; Card Congestion Frequency; Inpatient ALOS; Total Bed Capacity; Total Inpatient Admissions; Dim_Facility[facility_name] | — |
| `pg_header` | pg_header | `textbox` | `200,10,340×74` | — | — |
| `sb_brand` | sb_brand | `textbox` | `68,19,108×48` | — | — |
| `sb_footer` | sb_footer | `textbox` | `14,622,154×52` | — | — |
| `sb_logo` | sb_logo | `image` | `16,18,46×46` | — | — |
| `sb_nav_1` | sb_nav_1 | `actionButton` | `12,104,158×38` | — | — |
| `sb_nav_2` | sb_nav_2 | `actionButton` | `12,152,158×38` | — | — |
| `sb_nav_3` | sb_nav_3 | `actionButton` | `12,200,158×38` | — | — |
| `sb_nav_4` | sb_nav_4 | `actionButton` | `12,248,158×38` | — | — |
| `sb_nav_5` | sb_nav_5 | `actionButton` | `12,296,158×38` | — | — |

### Revenue Cycle (`2a85b3efef394ff824a1`, 1440×810, 23 visuals)

| Visual ID | Title | Type | Pos (`x, y, w×h`) | Measures / Columns | Filters / Defaults |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `p3_kpi_billed` | Total Billed Amount | `card` | `200,108,194×86` | Card Total Billed | — |
| `p3_kpi_claims` | Total Claims | `card` | `1024,108,194×86` | Card Total Claims | — |
| `p3_kpi_denial` | Claim Denial Rate | `card` | `1230,108,194×86` | Card Claim Denial Rate | — |
| `p3_kpi_ncr` | Net Collection Ratio | `card` | `818,108,194×86` | Card Net Collection Ratio | — |
| `p3_kpi_outstanding` | Outstanding Amount | `card` | `612,108,194×86` | Card Outstanding Balance | — |
| `p3_kpi_paid` | Total Paid Amount | `card` | `406,108,194×86` | Card Total Paid | — |
| `p3_slicer_date` | Service Date (Default 2016–2026) | `slicer` | `552,12,276×86` | Dim_Service_Date[Date] | Slicer: ['2016-01-01T00:00:00', '2026-11-30T00:00:00'] |
| `p3_slicer_facility` | Facility | `slicer` | `840,12,200×86` | Dim_Facility[facility_name] | — |
| `p3_slicer_payer` | Payer | `slicer` | `1052,12,190×86` | Dim_Payer[payer_name] | — |
| `p3_slicer_status` | Claim Status | `slicer` | `1254,12,170×86` | Fact_Claim[claim_status] | — |
| `p3_v2_trend` | Annual Billing Trend (Billed = Paid) | `lineChart` | `200,206,580×288` | Total Billed Amount; Total Billed Amount (USD); Dim_Service_Date[Year] | — |
| `p3_v3_payer_scatter` | Claims Volume vs. Avg. Claim Value | `scatterChart` | `792,206,632×288` | Average Claim Value; Average Claim Value (USD); Total Billed Amount; Total Billed Amount (USD); Total Claims Incurred; Total Paid Amount (USD); Dim_Payer[payer_group_top6] | — |
| `p3_v5_claims_fac` | Claims Billed by Facility | `clusteredBarChart` | `200,506,480×288` | Billed Claims by Facility; Total Billed Amount (USD); Dim_Facility[facility_name] | — |
| `p3_v6_claims_table` | Claims Summary by Payer | `tableEx` | `692,506,732×288` | Net Collection Ratio; Total Billed Amount (USD); Total Claims Incurred; Total Outstanding Balance; Total Paid Amount (USD); Dim_Payer[payer_group_top6] | — |
| `pg_header` | pg_header | `textbox` | `200,16,340×72` | — | — |
| `sb_brand` | sb_brand | `textbox` | `68,19,108×48` | — | — |
| `sb_footer` | sb_footer | `textbox` | `14,622,154×52` | — | — |
| `sb_logo` | sb_logo | `image` | `16,18,46×46` | — | — |
| `sb_nav_1` | sb_nav_1 | `actionButton` | `12,104,158×38` | — | — |
| `sb_nav_2` | sb_nav_2 | `actionButton` | `12,152,158×38` | — | — |
| `sb_nav_3` | sb_nav_3 | `actionButton` | `12,200,158×38` | — | — |
| `sb_nav_4` | sb_nav_4 | `actionButton` | `12,248,158×38` | — | — |
| `sb_nav_5` | sb_nav_5 | `actionButton` | `12,296,158×38` | — | — |

### Patient Experience (`3b96c4fffa4a5aa935b2`, 1440×810, 25 visuals)

| Visual ID | Title | Type | Pos (`x, y, w×h`) | Measures / Columns | Filters / Defaults |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `p4_kpi_highest` | Highest-Rated Fac. | `card` | `1024,108,194×86` | Highest-Rated Facility | — |
| `p4_kpi_lowest` | Lowest-Rated Fac. | `card` | `1230,108,194×86` | Lowest-Rated Facility | — |
| `p4_kpi_satisfaction` | Avg. Satisfaction | `card` | `406,108,194×86` | Card Average Satisfaction | — |
| `p4_kpi_surveys` | Feedback Responses | `card` | `200,108,194×86` | Completed Surveys | — |
| `p4_kpi_topbox` | Positive Feedback % | `card` | `612,108,194×86` | Card Top-Box Rating % | — |
| `p4_kpi_wait` | Avg. Wait Time | `card` | `818,108,194×86` | Card Mean Waiting Time | — |
| `p4_slicer_date` | Feedback Date (2023–2026) | `slicer` | `552,12,276×86` | Dim_Survey_Date[Date] | Slicer: ['2023-01-02T00:00:00', '2026-12-04T00:00:00'] |
| `p4_slicer_dept` | Department | `slicer` | `1052,12,190×86` | Dim_Department[department_short_name] | — |
| `p4_slicer_facility` | Facility | `slicer` | `840,12,200×86` | Dim_Facility[facility_name] | — |
| `p4_slicer_rating` | Rating | `slicer` | `1254,12,170×86` | Fact_Feedback[satisfaction_rating_label] | — |
| `p4_v1_sat_trend` | Patient Satisfaction Trend | `lineChart` | `200,206,480×288` | Average Satisfaction Rating; Dim_Survey_Date[Year Quarter] | — |
| `p4_v2_sat_dist` | Satisfaction Score Distribution | `clusteredColumnChart` | `692,206,340×288` | Completed Surveys; Fact_Feedback[satisfaction_rating_label] | — |
| `p4_v3_wait_dist` | Wait Time Distribution | `clusteredColumnChart` | `1044,206,380×288` | Completed Surveys; Fact_Feedback[waiting_time_bucket] | — |
| `p4_v4_dept_sat` | Satisfaction by Department | `clusteredBarChart` | `200,500,308×296` | Average Satisfaction Rating; Dim_Department[department_short_name] | — |
| `p4_v5_wait_vs_sat` | Wait Time vs. Avg. Satisfaction | `scatterChart` | `520,500,396×296` | Average Satisfaction Rating; Completed Surveys; Mean Waiting Time (Minutes); Dim_Department[department_name]; Dim_Department[department_short_name] | — |
| `p4_v6_fac_table` | Facility Satisfaction Summary | `tableEx` | `928,500,496×296` | Average Satisfaction Rating; Completed Surveys; Mean Waiting Time (Minutes); Satisfaction Tier; Dim_Facility[facility_name] | — |
| `pg_header` | pg_header | `textbox` | `200,16,340×72` | — | — |
| `sb_brand` | sb_brand | `textbox` | `68,19,108×48` | — | — |
| `sb_footer` | sb_footer | `textbox` | `14,622,154×52` | — | — |
| `sb_logo` | sb_logo | `image` | `16,18,46×46` | — | — |
| `sb_nav_1` | sb_nav_1 | `actionButton` | `12,104,158×38` | — | — |
| `sb_nav_2` | sb_nav_2 | `actionButton` | `12,152,158×38` | — | — |
| `sb_nav_3` | sb_nav_3 | `actionButton` | `12,200,158×38` | — | — |
| `sb_nav_4` | sb_nav_4 | `actionButton` | `12,248,158×38` | — | — |
| `sb_nav_5` | sb_nav_5 | `actionButton` | `12,296,158×38` | — | — |

### Data Quality Audit (`4ca7d5aabb5b6bb046c3`, 1440×810, 23 visuals)

| Visual ID | Title | Type | Pos (`x, y, w×h`) | Measures / Columns | Filters / Defaults |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `p5_kpi_coverage` | Coverage Status | `card` | `612,108,194×86` | DQ Coverage Status | — |
| `p5_kpi_integrity` | Passed Checks | `card` | `406,108,194×86` | Passed DQ Checks | — |
| `p5_kpi_orphans` | Orphan Records | `card` | `1024,108,194×86` | DQ Total Orphan Records | — |
| `p5_kpi_overall` | Total DQ Checks | `card` | `200,108,194×86` | Total DQ Checks | — |
| `p5_kpi_records` | Records Audited | `card` | `818,108,194×86` | Card DQ Total Records Audited | — |
| `p5_kpi_violations` | Failed Checks | `card` | `1230,108,194×86` | Failed DQ Checks | — |
| `p5_slicer_date` | Audit Date (Full Historical Scope) | `slicer` | `642,12,286×86` | Dim_Date[Date] | — |
| `p5_slicer_dept` | Department | `slicer` | `1204,12,220×86` | Dim_Department[department_short_name] | — |
| `p5_slicer_facility` | Facility (Search Enabled) | `slicer` | `940,12,252×86` | Dim_Facility[facility_name] | — |
| `p5_v1_check_summary` | Data Quality Violation Breakdown | `tableEx` | `200,204,412×306` | DQ Check Status Label; DQ Check Violation Count; DQ_Check_Catalog[CheckName] | — |
| `p5_v2_coverage_donut` | Facility Coverage Overview (798 IDs) | `donutChart` | `624,204,412×306` | DQ Coverage Bucket Facilities; DQ_Coverage_Bucket[CoverageCategory] | — |
| `p5_v3_domain_cov` | Coverage by Data Domain | `clusteredBarChart` | `1048,204,376×306` | DQ Domain Coverage %; DQ_Domain_Catalog[DomainName] | — |
| `p5_v4_facility_audit` | Facility-Level Integrity & Coverage Audit (798 Unique facility_id) | `tableEx` | `200,520,928×274` | DQ Bed Coverage Status; DQ Encounter Coverage Status; DQ Invalid Satisfaction Score Violations; DQ Missing Required Date Violations; DQ Negative Claim Cost Violations; DQ Orphan Patient Encounters; DQ Out-of-Bounds Occupancy Violations; DQ Record Integrity Status; DQ Survey Coverage Status; Dim_Facility[facility_id_short]; Dim_Facility[facility_name] | — |
| `p5_v5_missing_cov` | Missing Bed & Survey Gaps | `tableEx` | `1140,520,284×274` | DQ Domain Coverage %; DQ Domain Covered Facilities; DQ Domain Missing Facilities; DQ_Domain_Catalog[DomainName] | — |
| `pg_header` | pg_header | `textbox` | `200,16,430×72` | — | — |
| `sb_brand` | sb_brand | `textbox` | `68,19,108×48` | — | — |
| `sb_footer` | sb_footer | `textbox` | `14,622,154×52` | — | — |
| `sb_logo` | sb_logo | `image` | `16,18,46×46` | — | — |
| `sb_nav_1` | sb_nav_1 | `actionButton` | `12,104,158×38` | — | — |
| `sb_nav_2` | sb_nav_2 | `actionButton` | `12,152,158×38` | — | — |
| `sb_nav_3` | sb_nav_3 | `actionButton` | `12,200,158×38` | — | — |
| `sb_nav_4` | sb_nav_4 | `actionButton` | `12,248,158×38` | — | — |
| `sb_nav_5` | sb_nav_5 | `actionButton` | `12,296,158×38` | — | — |

## 5. Key Domain Notes

- **Average Wait Time unit (Page 4):** Verified source column is `Fact_Feedback[waiting_time_minutes]` (**minutes**).
- **Page 5 Audited Populations:** Core operational/RCM audited population is **203,751** rows; clinical extension tables (`Fact_Condition`, `Fact_Procedure`, `Fact_Medication`) total **272,793** rows separately (not combined).
- **Recent Root-Cause Fix Verified on Disk:** 7 invalid `CALCULATE(VALUES(...), REMOVEFILTERS(...))` calls in `_Measures.tmdl` were corrected to `CALCULATETABLE(VALUES(...), REMOVEFILTERS(...))`.
- **Desktop Runtime Status:** `NOT VERIFIED` post-fix — reopen and Refresh `MediPulse_Dashboard.pbip` in Power BI Desktop, then save (`Ctrl+S`).
