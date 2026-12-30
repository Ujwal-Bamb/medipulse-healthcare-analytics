# MediPulse Healthcare Analytics — Complete DAX Measure Catalog

- **Generated:** 2026-12-30 20:11:31
- **Total Measures Documented:** `191`
- **Home Table:** `_Measures`
- **Note:** All formulas are extracted verbatim from `powerbi/MediPulse_Dashboard.SemanticModel/definition/tables/_Measures.tmdl` with no abbreviations or ellipses.

| # | Measure Name | Display Folder | Format String | Used On Page(s) | Direct Visual Count | Indirect Refs | Source Tables | Dependencies | Validation |
| ---: | :--- | :--- | :--- | :--- | ---: | ---: | :--- | :--- | :--- |
| 1 | `Total Patients` | `01_Executive` | `#,##0` | Unused | 0 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 2 | `Total Unique Patients` | `01_Executive` | `#,##0` | Executive Overview | 2 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 3 | `Total Encounters` | `01_Executive` | `#,##0` | Executive Overview | 3 | 8 | — | — | Static OK / Desktop Pending |
| 4 | `Top 7 Facility Encounters` | `01_Executive` | `#,##0` | Executive Overview | 1 | 0 | — | Total Encounters | Static OK / Desktop Pending |
| 5 | `Total Gross Billed` | `01_Executive` | `$#,##0.00` | Indirect only | 0 | 2 | Dim_Facility, Dim_Provider, Fact_Claim | — | Static OK / Desktop Pending |
| 6 | `Total Claim Payments` | `01_Executive` | `$#,##0.00` | Indirect only | 0 | 2 | Dim_Facility, Dim_Provider, Fact_Claim | — | Static OK / Desktop Pending |
| 7 | `Net Collection Ratio` | `01_Executive` | `0.00%` | Revenue Cycle | 1 | 1 | — | Total Claim Payments, Total Gross Billed | Static OK / Desktop Pending |
| 8 | `Card Net Collection Ratio` | `01_Executive` | `` | Revenue Cycle | 1 | 0 | — | Net Collection Ratio | Static OK / Desktop Pending |
| 9 | `Executive ALOS` | `01_Executive` | `0.00` | Unused | 0 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 10 | `Executive Bed Occupancy Rate` | `01_Executive` | `0.00%` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 11 | `Executive Patient Satisfaction` | `01_Executive` | `0.00` | Unused | 0 | 0 | Fact_Feedback | — | Static OK / Desktop Pending |
| 12 | `Executive Clinical Waiting Time` | `01_Executive` | `0.0` | Unused | 0 | 0 | Fact_Feedback | — | Static OK / Desktop Pending |
| 13 | `Card Total Billed` | `01_Executive` | `$#,##0.00` | Executive Overview, Revenue Cycle | 2 | 0 | — | Total Gross Billed | Static OK / Desktop Pending |
| 14 | `Card Total Paid` | `01_Executive` | `$#,##0.00` | Executive Overview, Revenue Cycle | 2 | 0 | — | Total Claim Payments | Static OK / Desktop Pending |
| 15 | `Card Inpatient ALOS` | `01_Executive` | `` | Hospital Operations | 1 | 0 | — | Inpatient ALOS | Static OK / Desktop Pending |
| 16 | `Weighted Bed Occupancy Display` | `01_Executive` | `` | Indirect only | 0 | 1 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 17 | `Card Bed Occupancy Rate` | `01_Executive` | `` | Hospital Operations | 2 | 0 | — | Weighted Bed Occupancy Display | Static OK / Desktop Pending |
| 18 | `Card Average Satisfaction` | `01_Executive` | `` | Patient Experience | 1 | 0 | — | Average Satisfaction Rating | Static OK / Desktop Pending |
| 19 | `Total Inpatient Admissions` | `02_Operations` | `#,##0` | Hospital Operations | 3 | 1 | Dim_Date, Dim_Operations_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 20 | `Card Inpatient Admissions` | `02_Operations` | `#,##0` | Executive Overview, Hospital Operations | 2 | 0 | — | Total Inpatient Admissions | Static OK / Desktop Pending |
| 21 | `Total Inpatient Discharges` | `02_Operations` | `#,##0` | Hospital Operations | 1 | 0 | Dim_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 22 | `Total Emergency Encounters` | `02_Operations` | `#,##0` | Unused | 0 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 23 | `Total Ambulatory Visits` | `02_Operations` | `#,##0` | Unused | 0 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 24 | `Inpatient ALOS` | `02_Operations` | `0.00` | Hospital Operations | 2 | 1 | Dim_Date, Dim_Operations_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 25 | `Inpatient ALOS (Discharge Date)` | `02_Operations` | `0.00` | Unused | 0 | 0 | Dim_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 26 | `Total Clinicians by Facility` | `02_Operations` | `#,##0` | Unused | 0 | 0 | Dim_Facility, Dim_Provider | — | Static OK / Desktop Pending |
| 27 | `Inpatient ALOS (Median)` | `02_Operations` | `0.00` | Unused | 0 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 28 | `Total Inpatient Bed Days` | `02_Operations` | `#,##0.0` | Indirect only | 0 | 1 | Dim_Date, Dim_Operations_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 29 | `Total Inpatient Cost` | `02_Operations` | `$#,##0.00` | Indirect only | 0 | 1 | Dim_Date, Dim_Operations_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 30 | `Average Cost per Inpatient Admission` | `02_Operations` | `$#,##0.00` | Unused | 0 | 0 | Dim_Date, Dim_Operations_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 31 | `Average Cost per Inpatient Day` | `02_Operations` | `$#,##0.00` | Unused | 0 | 0 | — | Total Inpatient Bed Days, Total Inpatient Cost | Static OK / Desktop Pending |
| 32 | `Weighted Bed Occupancy Rate` | `02_Operations` | `0.00%` | Hospital Operations | 2 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 33 | `Unweighted Bed Occupancy Rate` | `02_Operations` | `0.00%` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 34 | `Total Operational Beds` | `02_Operations` | `#,##0.0` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 35 | `Total Occupied Bed Average` | `02_Operations` | `#,##0.0` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 36 | `Total Occupied Bed-Days` | `02_Operations` | `#,##0` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 37 | `Total Available Bed-Days` | `02_Operations` | `#,##0` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 38 | `Average Available Beds` | `02_Operations` | `#,##0.0` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 39 | `Bed Congestion Days` | `02_Operations` | `#,##0` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 40 | `Bed Congestion Frequency %` | `02_Operations` | `0.00%` | Indirect only | 0 | 2 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 41 | `Congestion Frequency % (>85%)` | `02_Operations` | `0.00%` | Unused | 0 | 0 | — | Bed Congestion Frequency % | Static OK / Desktop Pending |
| 42 | `Card Congestion Frequency` | `02_Operations` | `` | Hospital Operations | 1 | 0 | — | Bed Congestion Frequency % | Static OK / Desktop Pending |
| 43 | `Eligible Inpatient Index Discharges` | `02_Operations` | `#,##0` | Indirect only | 0 | 2 | Dim_Date, Dim_Operations_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 44 | `Inpatient 30-Day Return Discharges` | `02_Operations` | `#,##0` | Indirect only | 0 | 1 | Dim_Date, Dim_Operations_Date, Fact_Encounter | — | Static OK / Desktop Pending |
| 45 | `30-Day Acute Readmission Rate` | `02_Operations` | `0.00%` | Indirect only | 0 | 2 | — | Eligible Inpatient Index Discharges, Inpatient 30-Day Return Discharges | Static OK / Desktop Pending |
| 46 | `Inpatient 30-Day Readmission Rate` | `02_Operations` | `0.00%` | Unused | 0 | 0 | — | 30-Day Acute Readmission Rate | Static OK / Desktop Pending |
| 47 | `Card Acute 30-Day Return` | `02_Operations` | `` | Hospital Operations | 1 | 0 | — | 30-Day Acute Readmission Rate, Eligible Inpatient Index Discharges | Static OK / Desktop Pending |
| 48 | `Encounters MoM %` | `02_Operations` | `0.00%` | Unused | 0 | 0 | Dim_Date | Total Encounters | Static OK / Desktop Pending |
| 49 | `Encounters YoY %` | `02_Operations` | `0.00%` | Unused | 0 | 0 | Dim_Date | Total Encounters | Static OK / Desktop Pending |
| 50 | `Total Billed Amount` | `03_Revenue_Cycle` | `$#,##0.00` | Revenue Cycle | 2 | 5 | Dim_Facility, Dim_Provider, Fact_Claim | — | Static OK / Desktop Pending |
| 51 | `Total Paid Amount` | `03_Revenue_Cycle` | `$#,##0.00` | Indirect only | 0 | 2 | Dim_Facility, Dim_Provider, Fact_Claim | — | Static OK / Desktop Pending |
| 52 | `Total Outstanding Balance` | `03_Revenue_Cycle` | `$#,##0.00` | Revenue Cycle | 1 | 2 | Dim_Facility, Dim_Provider, Fact_Claim | — | Static OK / Desktop Pending |
| 53 | `Outstanding Balance Amount` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | — | Total Outstanding Balance | Static OK / Desktop Pending |
| 54 | `Total Claims Incurred` | `03_Revenue_Cycle` | `#,##0` | Revenue Cycle | 2 | 4 | Dim_Facility, Dim_Provider | — | Static OK / Desktop Pending |
| 55 | `Total Patient OOP Liability` | `03_Revenue_Cycle` | `$#,##0.00` | Indirect only | 0 | 2 | Fact_Encounter | — | Static OK / Desktop Pending |
| 56 | `Patient Out-of-Pocket Liability` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | — | Total Patient OOP Liability | Static OK / Desktop Pending |
| 57 | `Patient Financial Liability Share %` | `03_Revenue_Cycle` | `0.00%` | Indirect only | 0 | 1 | Fact_Encounter | Total Patient OOP Liability | Static OK / Desktop Pending |
| 58 | `Card Patient OOP Share %` | `03_Revenue_Cycle` | `` | Unused | 0 | 0 | — | Patient Financial Liability Share % | Static OK / Desktop Pending |
| 59 | `Total Insurance Coverage` | `03_Revenue_Cycle` | `$#,##0.00` | Indirect only | 0 | 1 | Fact_Encounter | — | Static OK / Desktop Pending |
| 60 | `Payer Coverage Ratio %` | `03_Revenue_Cycle` | `0.00%` | Unused | 0 | 0 | Fact_Encounter | Total Insurance Coverage | Static OK / Desktop Pending |
| 61 | `Total Denied Claims` | `03_Revenue_Cycle` | `#,##0` | Indirect only | 0 | 1 | Dim_Facility, Dim_Provider, Fact_Claim | Total Claims Incurred | Static OK / Desktop Pending |
| 62 | `Claim Denial Rate` | `03_Revenue_Cycle` | `0.00%` | Indirect only | 0 | 1 | — | Total Claims Incurred, Total Denied Claims | Static OK / Desktop Pending |
| 63 | `Card Claim Denial Rate` | `03_Revenue_Cycle` | `` | Revenue Cycle | 1 | 0 | — | Claim Denial Rate | Static OK / Desktop Pending |
| 64 | `Total Line Charges (Transactions)` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | Fact_Claim_Transaction | — | Static OK / Desktop Pending |
| 65 | `Total Line Payments (Transactions)` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | Fact_Claim_Transaction | — | Static OK / Desktop Pending |
| 66 | `Average Cost per Emergency Visit` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 67 | `Average Cost per Ambulatory Visit` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | Fact_Encounter | — | Static OK / Desktop Pending |
| 68 | `Average Cost per Encounter` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | Fact_Encounter | Total Encounters | Static OK / Desktop Pending |
| 69 | `Total Encounter Charges` | `03_Revenue_Cycle` | `$#,##0.00` | Indirect only | 0 | 1 | Fact_Encounter | — | Static OK / Desktop Pending |
| 70 | `Total Facility Cost (Encounters)` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | — | Total Encounter Charges | Static OK / Desktop Pending |
| 71 | `Billed Claims by Facility` | `03_Revenue_Cycle` | `$#,##0.00` | Revenue Cycle | 1 | 0 | — | Total Billed Amount | Static OK / Desktop Pending |
| 72 | `Paid Claims by Facility` | `03_Revenue_Cycle` | `$#,##0.00` | Unused | 0 | 0 | — | Total Paid Amount | Static OK / Desktop Pending |
| 73 | `Billed Amount MoM %` | `03_Revenue_Cycle` | `0.00%` | Unused | 0 | 0 | Dim_Date | Total Billed Amount | Static OK / Desktop Pending |
| 74 | `Billed Amount YoY %` | `03_Revenue_Cycle` | `0.00%` | Unused | 0 | 0 | Dim_Date | Total Billed Amount | Static OK / Desktop Pending |
| 75 | `Total Survey Responses` | `04_Patient_Experience` | `#,##0` | Indirect only | 0 | 3 | — | — | Static OK / Desktop Pending |
| 76 | `Completed Surveys` | `04_Patient_Experience` | `#,##0` | Patient Experience | 5 | 4 | — | — | Static OK / Desktop Pending |
| 77 | `Average Satisfaction Rating` | `04_Patient_Experience` | `0.00` | Patient Experience | 4 | 7 | Fact_Feedback | — | Static OK / Desktop Pending |
| 78 | `Top-Box Rating % (4-5 Stars)` | `04_Patient_Experience` | `0.00%` | Indirect only | 0 | 1 | Fact_Feedback | Total Survey Responses | Static OK / Desktop Pending |
| 79 | `Card Top-Box Rating %` | `04_Patient_Experience` | `` | Patient Experience | 1 | 0 | — | Top-Box Rating % (4-5 Stars) | Static OK / Desktop Pending |
| 80 | `Bottom-Box Rating % (1-2 Stars)` | `04_Patient_Experience` | `0.00%` | Unused | 0 | 0 | Fact_Feedback | Total Survey Responses | Static OK / Desktop Pending |
| 81 | `Mean Waiting Time (Minutes)` | `04_Patient_Experience` | `0.0` | Patient Experience | 2 | 1 | Fact_Feedback | — | Static OK / Desktop Pending |
| 82 | `Card Mean Waiting Time` | `04_Patient_Experience` | `` | Patient Experience | 1 | 0 | — | Mean Waiting Time (Minutes) | Static OK / Desktop Pending |
| 83 | `Median Waiting Time (Minutes)` | `04_Patient_Experience` | `0.0` | Unused | 0 | 0 | Fact_Feedback | — | Static OK / Desktop Pending |
| 84 | `90th Percentile Waiting Time` | `04_Patient_Experience` | `0.0` | Unused | 0 | 0 | Fact_Feedback | — | Static OK / Desktop Pending |
| 85 | `High-Delay Share % (>45 Min)` | `04_Patient_Experience` | `0.00%` | Unused | 0 | 0 | Fact_Feedback | Total Survey Responses | Static OK / Desktop Pending |
| 86 | `Total Grievances Filed` | `04_Patient_Experience` | `#,##0` | Indirect only | 0 | 1 | Fact_Feedback | — | Static OK / Desktop Pending |
| 87 | `Grievance Rate per 1k Visits` | `04_Patient_Experience` | `0.00` | Indirect only | 0 | 1 | Dim_Date, Dim_Survey_Date | Total Encounters, Total Grievances Filed | Static OK / Desktop Pending |
| 88 | `Card Grievance Rate per 1k Visits` | `04_Patient_Experience` | `` | Unused | 0 | 0 | — | Grievance Rate per 1k Visits | Static OK / Desktop Pending |
| 89 | `Waiting-Time Satisfaction Elasticity` | `04_Patient_Experience` | `0.0000` | Unused | 0 | 0 | Fact_Feedback | — | Static OK / Desktop Pending |
| 90 | `DQ Encounter Row Count Audit` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 5 | — | — | Static OK / Desktop Pending |
| 91 | `DQ Claim Row Count Audit` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 3 | Dim_Facility, Dim_Provider | — | Static OK / Desktop Pending |
| 92 | `DQ Bed Daily Row Count Audit` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 6 | — | — | Static OK / Desktop Pending |
| 93 | `DQ Feedback Row Count Audit` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 6 | — | — | Static OK / Desktop Pending |
| 94 | `DQ Orphan Patient Encounters` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 4 | Dim_Patient, Fact_Encounter | — | Static OK / Desktop Pending |
| 95 | `DQ Negative Claim Cost Violations` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 4 | Fact_Encounter | — | Static OK / Desktop Pending |
| 96 | `DQ Out-of-Bounds Occupancy Violations` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 4 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 97 | `DQ Invalid Satisfaction Score Violations` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 4 | Fact_Feedback | — | Static OK / Desktop Pending |
| 98 | `DQ Missing Required Date Violations` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 4 | Dim_Facility, Dim_Provider, Fact_Bed_Daily, Fact_Claim, Fact_Encounter, Fact_Feedback | — | Static OK / Desktop Pending |
| 99 | `DQ Invalid Encounter Chronology Violations` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 4 | Fact_Encounter | — | Static OK / Desktop Pending |
| 100 | `DQ Facility Coverage Status` | `05_Data_Quality` | `` | Indirect only | 0 | 1 | — | — | Static OK / Desktop Pending |
| 101 | `DQ Record Integrity Status` | `05_Data_Quality` | `` | Data Quality Audit | 1 | 3 | — | DQ Bed Daily Row Count Audit, DQ Claim Row Count Audit, DQ Clinical Cost Violations, DQ Clinical Orphan Violations, DQ Condition Classification Violations, DQ Encounter Row Count Audit, DQ Feedback Row Count Audit, DQ Invalid Encounter Chronology Violations, DQ Invalid Satisfaction Score Violations, DQ Missing Required Date Violations, DQ Negative Claim Cost Violations, DQ Orphan Patient Encounters, DQ Out-of-Bounds Occupancy Violations | Static OK / Desktop Pending |
| 102 | `DQ Integrity Status` | `05_Data_Quality` | `` | Unused | 0 | 0 | — | DQ Record Integrity Status | Static OK / Desktop Pending |
| 103 | `DQ Encounter Coverage Status` | `05_Data_Quality` | `` | Data Quality Audit | 1 | 1 | — | DQ Encounter Row Count Audit | Static OK / Desktop Pending |
| 104 | `DQ Bed Coverage Status` | `05_Data_Quality` | `` | Data Quality Audit | 1 | 1 | Dim_Department, Dim_Facility, Fact_Bed_Daily, Fact_Encounter | DQ Bed Daily Row Count Audit | Static OK / Desktop Pending |
| 105 | `DQ Survey Coverage Status` | `05_Data_Quality` | `` | Data Quality Audit | 1 | 1 | Dim_Facility, Fact_Encounter, Fact_Feedback | DQ Feedback Row Count Audit | Static OK / Desktop Pending |
| 106 | `DQ Coverage Status` | `05_Data_Quality` | `` | Data Quality Audit | 1 | 2 | — | DQ Bed Coverage Status, DQ Encounter Coverage Status, DQ Survey Coverage Status | Static OK / Desktop Pending |
| 107 | `DQ Overall Test Status` | `05_Data_Quality` | `` | Indirect only | 0 | 1 | — | DQ Coverage Status, DQ Record Integrity Status | Static OK / Desktop Pending |
| 108 | `DQ Warehouse Integrity Score %` | `05_Data_Quality` | `0.0%` | Unused | 0 | 0 | — | DQ Bed Daily Row Count Audit, DQ Claim Row Count Audit, DQ Encounter Row Count Audit, DQ Feedback Row Count Audit, DQ Invalid Encounter Chronology Violations, DQ Invalid Satisfaction Score Violations, DQ Missing Required Date Violations, DQ Negative Claim Cost Violations, DQ Orphan Patient Encounters, DQ Out-of-Bounds Occupancy Violations | Static OK / Desktop Pending |
| 109 | `DQ Overall Status Color` | `05_Data_Quality` | `` | Unused | 0 | 0 | — | DQ Overall Test Status | Static OK / Desktop Pending |
| 110 | `Average Patient Age` | `01_Executive` | `0.0` | Indirect only | 0 | 1 | Dim_Patient, Fact_Encounter | — | Static OK / Desktop Pending |
| 111 | `Card Average Patient Age` | `01_Executive` | `` | Executive Overview | 1 | 0 | — | Average Patient Age | Static OK / Desktop Pending |
| 112 | `Card Total Encounters` | `01_Executive` | `` | Executive Overview | 1 | 0 | — | Total Encounters | Static OK / Desktop Pending |
| 113 | `Total Bed Capacity` | `02_Operations` | `#,##0` | Hospital Operations | 1 | 1 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 114 | `Card Total Bed Capacity` | `02_Operations` | `` | Hospital Operations | 1 | 0 | — | Total Bed Capacity | Static OK / Desktop Pending |
| 115 | `Average Daily Free Beds` | `02_Operations` | `#,##0.0` | Indirect only | 0 | 1 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 116 | `Card Available Free Beds` | `02_Operations` | `` | Hospital Operations | 1 | 0 | — | Average Daily Free Beds | Static OK / Desktop Pending |
| 117 | `Total Daily Occupied Beds` | `02_Operations` | `#,##0.0` | Unused | 0 | 0 | Fact_Bed_Daily | — | Static OK / Desktop Pending |
| 118 | `Card Total Claims` | `03_Revenue_Cycle` | `` | Revenue Cycle | 1 | 0 | — | Total Claims Incurred | Static OK / Desktop Pending |
| 119 | `Card Outstanding Balance` | `03_Revenue_Cycle` | `` | Revenue Cycle | 1 | 0 | — | Total Outstanding Balance | Static OK / Desktop Pending |
| 120 | `Facilities with Feedback` | `04_Patient_Experience` | `#,##0` | Indirect only | 0 | 1 | Fact_Feedback | — | Static OK / Desktop Pending |
| 121 | `Card Facilities with Feedback` | `04_Patient_Experience` | `` | Unused | 0 | 0 | — | Facilities with Feedback | Static OK / Desktop Pending |
| 122 | `Feedback Coverage %` | `04_Patient_Experience` | `0.0%` | Indirect only | 0 | 1 | Fact_Feedback | — | Static OK / Desktop Pending |
| 123 | `Card Feedback Coverage` | `04_Patient_Experience` | `` | Unused | 0 | 0 | — | Feedback Coverage % | Static OK / Desktop Pending |
| 124 | `Highest-Rated Facility` | `04_Patient_Experience` | `` | Patient Experience | 1 | 0 | Dim_Facility | Average Satisfaction Rating, Completed Surveys | Static OK / Desktop Pending |
| 125 | `Highest-Rated Facility Name` | `04_Patient_Experience` | `` | Unused | 0 | 0 | Dim_Facility | Average Satisfaction Rating, Completed Surveys | Static OK / Desktop Pending |
| 126 | `Lowest-Rated Facility` | `04_Patient_Experience` | `` | Patient Experience | 1 | 0 | Dim_Facility | Average Satisfaction Rating, Completed Surveys | Static OK / Desktop Pending |
| 127 | `Lowest-Rated Facility Name` | `04_Patient_Experience` | `` | Unused | 0 | 0 | Dim_Facility | Average Satisfaction Rating, Completed Surveys | Static OK / Desktop Pending |
| 128 | `Satisfaction Tier` | `04_Patient_Experience` | `` | Patient Experience | 1 | 0 | — | Average Satisfaction Rating | Static OK / Desktop Pending |
| 129 | `Satisfaction Tier Color` | `04_Patient_Experience` | `` | Unused | 0 | 0 | — | Average Satisfaction Rating | Static OK / Desktop Pending |
| 130 | `DQ Orphan Facility Encounters` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 2 | Dim_Facility, Fact_Encounter | — | Static OK / Desktop Pending |
| 131 | `DQ Orphan Provider Encounters` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 2 | Dim_Provider, Fact_Encounter | — | Static OK / Desktop Pending |
| 132 | `DQ Total Orphan Records` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 1 | — | DQ Orphan Facility Encounters, DQ Orphan Patient Encounters, DQ Orphan Provider Encounters | Static OK / Desktop Pending |
| 133 | `DQ Total Violation Count` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | — | DQ Clinical Cost Violations, DQ Clinical Orphan Violations, DQ Condition Classification Violations, DQ Invalid Encounter Chronology Violations, DQ Invalid Satisfaction Score Violations, DQ Missing Required Date Violations, DQ Negative Claim Cost Violations, DQ Out-of-Bounds Occupancy Violations, DQ Total Orphan Records | Static OK / Desktop Pending |
| 134 | `DQ Total Records Audited` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | — | DQ Bed Daily Row Count Audit, DQ Claim Row Count Audit, DQ Encounter Row Count Audit, DQ Feedback Row Count Audit | Static OK / Desktop Pending |
| 135 | `Card DQ Total Records Audited` | `05_Data_Quality` | `` | Data Quality Audit | 1 | 0 | — | DQ Total Records Audited | Static OK / Desktop Pending |
| 136 | `DQ Check Violation Count` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 2 | DQ_Check_Catalog | DQ Invalid Encounter Chronology Violations, DQ Invalid Satisfaction Score Violations, DQ Missing Required Date Violations, DQ Negative Claim Cost Violations, DQ Orphan Facility Encounters, DQ Orphan Patient Encounters, DQ Orphan Provider Encounters, DQ Out-of-Bounds Occupancy Violations, DQ Total Violation Count | Static OK / Desktop Pending |
| 137 | `DQ Check Status Label` | `05_Data_Quality` | `` | Data Quality Audit | 1 | 2 | — | DQ Check Violation Count | Static OK / Desktop Pending |
| 138 | `Total DQ Checks` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 0 | DQ_Check_Catalog | — | Static OK / Desktop Pending |
| 139 | `Passed DQ Checks` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 0 | DQ_Check_Catalog | DQ Check Status Label | Static OK / Desktop Pending |
| 140 | `Failed DQ Checks` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 0 | DQ_Check_Catalog | DQ Check Status Label | Static OK / Desktop Pending |
| 141 | `DQ Check Status Color` | `05_Data_Quality` | `` | Unused | 0 | 0 | — | DQ Check Violation Count | Static OK / Desktop Pending |
| 142 | `DQ Coverage Bucket Facilities` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 0 | DQ_Coverage_Bucket, Dim_Facility | DQ Facility Coverage Status | Static OK / Desktop Pending |
| 143 | `DQ Domain Covered Facilities` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 2 | DQ_Domain_Catalog, Dim_Facility | DQ Bed Daily Row Count Audit, DQ Encounter Row Count Audit, DQ Feedback Row Count Audit | Static OK / Desktop Pending |
| 144 | `DQ Domain Missing Facilities` | `05_Data_Quality` | `#,##0` | Data Quality Audit | 1 | 0 | Dim_Facility | DQ Domain Covered Facilities | Static OK / Desktop Pending |
| 145 | `DQ Domain Coverage %` | `05_Data_Quality` | `0.0%` | Data Quality Audit | 2 | 0 | Dim_Facility | DQ Domain Covered Facilities | Static OK / Desktop Pending |
| 146 | `DQ Missing Bed Data Indicator` | `05_Data_Quality` | `0` | Unused | 0 | 0 | — | DQ Bed Daily Row Count Audit | Static OK / Desktop Pending |
| 147 | `DQ Missing Survey Data Indicator` | `05_Data_Quality` | `0` | Unused | 0 | 0 | — | DQ Feedback Row Count Audit | Static OK / Desktop Pending |
| 148 | `DQ Integrity Status Color` | `05_Data_Quality` | `` | Unused | 0 | 0 | — | DQ Record Integrity Status | Static OK / Desktop Pending |
| 149 | `DQ Coverage Status Color` | `05_Data_Quality` | `` | Unused | 0 | 0 | — | DQ Coverage Status | Static OK / Desktop Pending |
| 150 | `Average Claim Value` | `03_Revenue_Cycle` | `$#,##0.00` | Revenue Cycle | 1 | 1 | — | Total Billed Amount, Total Claims Incurred | Static OK / Desktop Pending |
| 151 | `Total Billed Amount (USD)` | `03_Revenue_Cycle` | `` | Revenue Cycle | 4 | 0 | — | Total Billed Amount | Static OK / Desktop Pending |
| 152 | `Total Paid Amount (USD)` | `03_Revenue_Cycle` | `` | Revenue Cycle | 2 | 0 | — | Total Paid Amount | Static OK / Desktop Pending |
| 153 | `Total Condition Records` | `06_Clinical_Insights` | `#,##0` | Indirect only | 0 | 1 | — | — | Static OK / Desktop Pending |
| 154 | `Total Clinical Disorder Records` | `06_Clinical_Insights` | `#,##0` | Indirect only | 0 | 1 | Fact_Condition | — | Static OK / Desktop Pending |
| 155 | `Distinct Clinical Conditions` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Condition | — | Static OK / Desktop Pending |
| 156 | `Patients with Clinical Conditions` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Condition | — | Static OK / Desktop Pending |
| 157 | `Ongoing Condition Records` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Condition | — | Static OK / Desktop Pending |
| 158 | `Clinical Disorder Share %` | `06_Clinical_Insights` | `0.0%` | Unused | 0 | 0 | — | Total Clinical Disorder Records, Total Condition Records | Static OK / Desktop Pending |
| 159 | `Clinical Conditions per Encounter` | `06_Clinical_Insights` | `0.00` | Unused | 0 | 0 | Fact_Condition, Fact_Encounter | Total Encounters | Static OK / Desktop Pending |
| 160 | `Total Procedure Volume` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | — | — | Static OK / Desktop Pending |
| 161 | `Total Procedure Base Cost` | `06_Clinical_Insights` | `$#,##0.00` | Unused | 0 | 0 | Fact_Procedure | — | Static OK / Desktop Pending |
| 162 | `Average Procedure Cost` | `06_Clinical_Insights` | `$#,##0.00` | Unused | 0 | 0 | Fact_Procedure | — | Static OK / Desktop Pending |
| 163 | `Median Procedure Cost` | `06_Clinical_Insights` | `$#,##0.00` | Unused | 0 | 0 | Fact_Procedure | — | Static OK / Desktop Pending |
| 164 | `Distinct Procedures` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Procedure | — | Static OK / Desktop Pending |
| 165 | `Patients with Procedures` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Procedure | — | Static OK / Desktop Pending |
| 166 | `Procedures per Encounter` | `06_Clinical_Insights` | `0.00` | Unused | 0 | 0 | Fact_Encounter, Fact_Procedure | Total Encounters | Static OK / Desktop Pending |
| 167 | `Total Medication Records` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | — | — | Static OK / Desktop Pending |
| 168 | `Medication Dispenses` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Medication | — | Static OK / Desktop Pending |
| 169 | `Total Medication Cost` | `06_Clinical_Insights` | `$#,##0.00` | Indirect only | 0 | 1 | Fact_Medication | — | Static OK / Desktop Pending |
| 170 | `Average Medication Cost` | `06_Clinical_Insights` | `$#,##0.00` | Unused | 0 | 0 | Fact_Medication | — | Static OK / Desktop Pending |
| 171 | `Median Medication Cost` | `06_Clinical_Insights` | `$#,##0.00` | Unused | 0 | 0 | Fact_Medication | — | Static OK / Desktop Pending |
| 172 | `Distinct Medications` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Medication | — | Static OK / Desktop Pending |
| 173 | `Patients with Medication Records` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Medication | — | Static OK / Desktop Pending |
| 174 | `Medication Cost Outlier Records` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Medication | — | Static OK / Desktop Pending |
| 175 | `Medication Cost Outlier Spend` | `06_Clinical_Insights` | `$#,##0.00` | Indirect only | 0 | 1 | Fact_Medication | — | Static OK / Desktop Pending |
| 176 | `DQ Condition Row Count Audit` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | — | — | Static OK / Desktop Pending |
| 177 | `DQ Procedure Row Count Audit` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | — | — | Static OK / Desktop Pending |
| 178 | `DQ Medication Row Count Audit` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | — | — | Static OK / Desktop Pending |
| 179 | `DQ Clinical Patient Orphan Keys` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | Dim_Patient, Fact_Condition, Fact_Medication, Fact_Procedure | — | Static OK / Desktop Pending |
| 180 | `DQ Clinical Encounter Orphan Keys` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | Fact_Condition, Fact_Encounter, Fact_Medication, Fact_Procedure | — | Static OK / Desktop Pending |
| 181 | `DQ Clinical Payer & Date Orphan Keys` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 1 | Dim_Date, Dim_Payer, Fact_Condition, Fact_Medication, Fact_Procedure | — | Static OK / Desktop Pending |
| 182 | `DQ Clinical Orphan Row Count` | `05_Data_Quality` | `#,##0` | Unused | 0 | 0 | Dim_Patient, Dim_Payer, Fact_Condition, Fact_Encounter, Fact_Medication, Fact_Procedure | — | Static OK / Desktop Pending |
| 183 | `DQ Clinical Orphan Violations` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 2 | — | DQ Clinical Encounter Orphan Keys, DQ Clinical Patient Orphan Keys, DQ Clinical Payer & Date Orphan Keys | Static OK / Desktop Pending |
| 184 | `DQ Condition Classification Violations` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 2 | Fact_Condition | — | Static OK / Desktop Pending |
| 185 | `DQ Clinical Cost Violations` | `05_Data_Quality` | `#,##0` | Indirect only | 0 | 2 | Fact_Medication, Fact_Procedure | — | Static OK / Desktop Pending |
| 186 | `Social Finding Count` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Condition | — | Static OK / Desktop Pending |
| 187 | `Administrative/Preventive Count` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Condition | — | Static OK / Desktop Pending |
| 188 | `Other Condition Count` | `06_Clinical_Insights` | `#,##0` | Unused | 0 | 0 | Fact_Condition | — | Static OK / Desktop Pending |
| 189 | `High-Cost Medication Cost %` | `06_Clinical_Insights` | `0.00%` | Unused | 0 | 0 | — | Medication Cost Outlier Spend, Total Medication Cost | Static OK / Desktop Pending |
| 190 | `DQ Clinical Records Audited` | `05_Data_Quality` | `#,##0` | Unused | 0 | 0 | — | DQ Condition Row Count Audit, DQ Medication Row Count Audit, DQ Procedure Row Count Audit | Static OK / Desktop Pending |
| 191 | `Average Claim Value (USD)` | `03_Revenue_Cycle` | `` | Revenue Cycle | 1 | 0 | — | Average Claim Value | Static OK / Desktop Pending |

---

## Full Verbatim DAX Formulas

### 1. `Total Patients`
- **Display Folder:** `01_Executive` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
DISTINCTCOUNT(Fact_Encounter[patient_id])
```

### 2. `Total Unique Patients`
- **Display Folder:** `01_Executive` | **Format:** `#,##0` | **Direct Visuals:** `2`
- **Used In:** Executive Overview: p1_kpi_patients, Executive Overview: p1_v3_age_group
```dax
COALESCE(DISTINCTCOUNT(Fact_Encounter[patient_id]), 0)
```

### 3. `Total Encounters`
- **Display Folder:** `01_Executive` | **Format:** `#,##0` | **Direct Visuals:** `3`
- **Used In:** Executive Overview: p1_v1_trend, Executive Overview: p1_v2_encounter_mix, Executive Overview: p1_v4_dept_admissions
- **Referenced By:** Average Cost per Encounter, Card Total Encounters, Clinical Conditions per Encounter, Encounters MoM %, Encounters YoY %, Grievance Rate per 1k Visits, Procedures per Encounter, Top 7 Facility Encounters
```dax
COUNTROWS(Fact_Encounter)
```

### 4. `Top 7 Facility Encounters`
- **Display Folder:** `01_Executive` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Executive Overview: p1_v5_top_facilities
```dax
VAR TopFacs = TOPN(7, ALLSELECTED(Dim_Facility), [Total Encounters], DESC)
RETURN
CALCULATE([Total Encounters], KEEPFILTERS(TopFacs))
```

### 5. `Total Gross Billed`
- **Display Folder:** `01_Executive` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** Card Total Billed, Net Collection Ratio
```dax
CALCULATE(SUM(Fact_Claim[total_billed_amount]), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 6. `Total Claim Payments`
- **Display Folder:** `01_Executive` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** Card Total Paid, Net Collection Ratio
```dax
CALCULATE(SUM(Fact_Claim[total_paid_amount]), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 7. `Net Collection Ratio`
- **Display Folder:** `01_Executive` | **Format:** `0.00%` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_v6_claims_table
- **Referenced By:** Card Net Collection Ratio
```dax
DIVIDE([Total Claim Payments], [Total Gross Billed])
```

### 8. `Card Net Collection Ratio`
- **Display Folder:** `01_Executive` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_kpi_ncr
```dax
VAR Ratio = [Net Collection Ratio]
RETURN
IF(ISBLANK(Ratio), "N/A", FORMAT(Ratio, "0.00%"))
```

### 9. `Executive ALOS`
- **Display Folder:** `01_Executive` | **Format:** `0.00` | **Direct Visuals:** `0`
```dax
CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
```

### 10. `Executive Bed Occupancy Rate`
- **Display Folder:** `01_Executive` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
VAR Avail = SUM(Fact_Bed_Daily[available_beds])
RETURN
IF(COUNTROWS(Fact_Bed_Daily) > 0 && Avail > 0, DIVIDE(SUM(Fact_Bed_Daily[occupied_beds]), Avail), BLANK())
```

### 11. `Executive Patient Satisfaction`
- **Display Folder:** `01_Executive` | **Format:** `0.00` | **Direct Visuals:** `0`
```dax
AVERAGE(Fact_Feedback[satisfaction_score])
```

### 12. `Executive Clinical Waiting Time`
- **Display Folder:** `01_Executive` | **Format:** `0.0` | **Direct Visuals:** `0`
```dax
AVERAGE(Fact_Feedback[waiting_time_minutes])
```

### 13. `Card Total Billed`
- **Display Folder:** `01_Executive` | **Format:** `$#,##0.00` | **Direct Visuals:** `2`
- **Used In:** Executive Overview: p1_kpi_billed, Revenue Cycle: p3_kpi_billed
```dax
COALESCE([Total Gross Billed], 0.0)
```

### 14. `Card Total Paid`
- **Display Folder:** `01_Executive` | **Format:** `$#,##0.00` | **Direct Visuals:** `2`
- **Used In:** Executive Overview: p1_kpi_paid, Revenue Cycle: p3_kpi_paid
```dax
COALESCE([Total Claim Payments], 0.0)
```

### 15. `Card Inpatient ALOS`
- **Display Folder:** `01_Executive` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Hospital Operations: p2_kpi_alos
```dax
VAR Val = [Inpatient ALOS]
RETURN
IF(ISBLANK(Val), "N/A", FORMAT(Val, "0.00"))
```

### 16. `Weighted Bed Occupancy Display`
- **Display Folder:** `01_Executive` | **Format:** `` | **Direct Visuals:** `0`
- **Referenced By:** Card Bed Occupancy Rate
```dax
VAR BedRows = COUNTROWS(Fact_Bed_Daily)
VAR Avail = SUM(Fact_Bed_Daily[available_beds])
RETURN
IF(BedRows > 0 && Avail > 0, FORMAT(DIVIDE(SUM(Fact_Bed_Daily[occupied_beds]), Avail), "0.00%"), "N/A")
```

### 17. `Card Bed Occupancy Rate`
- **Display Folder:** `01_Executive` | **Format:** `` | **Direct Visuals:** `2`
- **Used In:** Hospital Operations: p2_kpi_occupancy, Hospital Operations: p2_v6_fac_summary
```dax
[Weighted Bed Occupancy Display]
```

### 18. `Card Average Satisfaction`
- **Display Folder:** `01_Executive` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Patient Experience: p4_kpi_satisfaction
```dax
VAR Val = [Average Satisfaction Rating]
RETURN
IF(ISBLANK(Val), "N/A", FORMAT(Val, "0.00"))
```

### 19. `Total Inpatient Admissions`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `3`
- **Used In:** Hospital Operations: p2_v3_dept_inp, Hospital Operations: p2_v5_adm_disc_trend, Hospital Operations: p2_v6_fac_summary
- **Referenced By:** Card Inpatient Admissions
```dax
IF(
ISFILTERED(Dim_Operations_Date),
CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"), KEEPFILTERS(TREATAS(VALUES(Dim_Operations_Date[Date]), Dim_Date[Date]))),
CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
)
```

### 20. `Card Inpatient Admissions`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `2`
- **Used In:** Executive Overview: p1_kpi_inpatient, Hospital Operations: p2_kpi_admissions
```dax
COALESCE([Total Inpatient Admissions], 0)
```

### 21. `Total Inpatient Discharges`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Hospital Operations: p2_v5_adm_disc_trend
```dax
CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"), USERELATIONSHIP(Fact_Encounter[stop_date], Dim_Date[Date]))
```

### 22. `Total Emergency Encounters`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(Fact_Encounter[encounter_class] = "emergency"))
```

### 23. `Total Ambulatory Visits`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(Fact_Encounter[encounter_class] IN {"ambulatory", "outpatient", "wellness"}))
```

### 24. `Inpatient ALOS`
- **Display Folder:** `02_Operations` | **Format:** `0.00` | **Direct Visuals:** `2`
- **Used In:** Hospital Operations: p2_v4_dept_alos, Hospital Operations: p2_v6_fac_summary
- **Referenced By:** Card Inpatient ALOS
```dax
IF(
ISFILTERED(Dim_Operations_Date),
CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"), KEEPFILTERS(TREATAS(VALUES(Dim_Operations_Date[Date]), Dim_Date[Date]))),
CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
)
```

### 25. `Inpatient ALOS (Discharge Date)`
- **Display Folder:** `02_Operations` | **Format:** `0.00` | **Direct Visuals:** `0`
```dax
CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"), USERELATIONSHIP(Fact_Encounter[stop_date], Dim_Date[Date]))
```

### 26. `Total Clinicians by Facility`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
CALCULATE(DISTINCTCOUNT(Dim_Provider[provider_id]), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 27. `Inpatient ALOS (Median)`
- **Display Folder:** `02_Operations` | **Format:** `0.00` | **Direct Visuals:** `0`
```dax
CALCULATE(MEDIAN(Fact_Encounter[length_of_stay_days]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
```

### 28. `Total Inpatient Bed Days`
- **Display Folder:** `02_Operations` | **Format:** `#,##0.0` | **Direct Visuals:** `0`
- **Referenced By:** Average Cost per Inpatient Day
```dax
IF(
ISFILTERED(Dim_Operations_Date),
CALCULATE(SUM(Fact_Encounter[length_of_stay_days]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"), KEEPFILTERS(TREATAS(VALUES(Dim_Operations_Date[Date]), Dim_Date[Date]))),
CALCULATE(SUM(Fact_Encounter[length_of_stay_days]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
)
```

### 29. `Total Inpatient Cost`
- **Display Folder:** `02_Operations` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** Average Cost per Inpatient Day
```dax
IF(
ISFILTERED(Dim_Operations_Date),
CALCULATE(SUM(Fact_Encounter[total_claim_cost]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"), KEEPFILTERS(TREATAS(VALUES(Dim_Operations_Date[Date]), Dim_Date[Date]))),
CALCULATE(SUM(Fact_Encounter[total_claim_cost]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
)
```

### 30. `Average Cost per Inpatient Admission`
- **Display Folder:** `02_Operations` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
IF(
ISFILTERED(Dim_Operations_Date),
CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"), KEEPFILTERS(TREATAS(VALUES(Dim_Operations_Date[Date]), Dim_Date[Date]))),
CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
)
```

### 31. `Average Cost per Inpatient Day`
- **Display Folder:** `02_Operations` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
DIVIDE([Total Inpatient Cost], [Total Inpatient Bed Days])
```

### 32. `Weighted Bed Occupancy Rate`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `2`
- **Used In:** Hospital Operations: p2_v1_occ_trend, Hospital Operations: p2_v2_fac_util
```dax
VAR Avail = SUM(Fact_Bed_Daily[available_beds])
RETURN
IF(COUNTROWS(Fact_Bed_Daily) > 0 && Avail > 0, DIVIDE(SUM(Fact_Bed_Daily[occupied_beds]), Avail), BLANK())
```

### 33. `Unweighted Bed Occupancy Rate`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
AVERAGE(Fact_Bed_Daily[occupancy_rate])
```

### 34. `Total Operational Beds`
- **Display Folder:** `02_Operations` | **Format:** `#,##0.0` | **Direct Visuals:** `0`
```dax
AVERAGEX(VALUES(Fact_Bed_Daily[date_id]), CALCULATE(SUM(Fact_Bed_Daily[available_beds])))
```

### 35. `Total Occupied Bed Average`
- **Display Folder:** `02_Operations` | **Format:** `#,##0.0` | **Direct Visuals:** `0`
```dax
AVERAGEX(VALUES(Fact_Bed_Daily[date_id]), CALCULATE(SUM(Fact_Bed_Daily[occupied_beds])))
```

### 36. `Total Occupied Bed-Days`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
SUM(Fact_Bed_Daily[occupied_beds])
```

### 37. `Total Available Bed-Days`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
SUM(Fact_Bed_Daily[available_beds])
```

### 38. `Average Available Beds`
- **Display Folder:** `02_Operations` | **Format:** `#,##0.0` | **Direct Visuals:** `0`
```dax
AVERAGE(Fact_Bed_Daily[available_beds])
```

### 39. `Bed Congestion Days`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COUNTROWS(FILTER(Fact_Bed_Daily, Fact_Bed_Daily[occupancy_rate] > 0.85))
```

### 40. `Bed Congestion Frequency %`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `0`
- **Referenced By:** Card Congestion Frequency, Congestion Frequency % (>85%)
```dax
VAR TotalAvail = SUM(Fact_Bed_Daily[available_beds])
VAR CongAvail = CALCULATE(SUM(Fact_Bed_Daily[available_beds]), KEEPFILTERS(Fact_Bed_Daily[occupancy_rate] > 0.85))
RETURN
IF(COUNTROWS(Fact_Bed_Daily) > 0 && TotalAvail > 0, DIVIDE(COALESCE(CongAvail, 0), TotalAvail), BLANK())
```

### 41. `Congestion Frequency % (>85%)`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
[Bed Congestion Frequency %]
```

### 42. `Card Congestion Frequency`
- **Display Folder:** `02_Operations` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Hospital Operations: p2_v6_fac_summary
```dax
VAR Rate = [Bed Congestion Frequency %]
RETURN
IF(ISBLANK(Rate), "N/A", FORMAT(Rate, "0.00%"))
```

### 43. `Eligible Inpatient Index Discharges`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** 30-Day Acute Readmission Rate, Card Acute 30-Day Return
```dax
VAR MaxObsDate = CALCULATE(MAX(Fact_Encounter[stop_date]), REMOVEFILTERS(Fact_Encounter), REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Operations_Date), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department))
VAR CutoffDate = MaxObsDate - 30
RETURN
IF(
ISFILTERED(Dim_Operations_Date),
CALCULATE(
COUNTROWS(Fact_Encounter),
KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"),
KEEPFILTERS(Fact_Encounter[stop_date] <= CutoffDate),
KEEPFILTERS(TREATAS(VALUES(Dim_Operations_Date[Date]), Dim_Date[Date]))
),
CALCULATE(
COUNTROWS(Fact_Encounter),
KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"),
KEEPFILTERS(Fact_Encounter[stop_date] <= CutoffDate)
)
)
```

### 44. `Inpatient 30-Day Return Discharges`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** 30-Day Acute Readmission Rate
```dax
VAR MaxObsDate = CALCULATE(MAX(Fact_Encounter[stop_date]), REMOVEFILTERS(Fact_Encounter), REMOVEFILTERS(Dim_Date), REMOVEFILTERS(Dim_Operations_Date), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department))
VAR CutoffDate = MaxObsDate - 30
VAR EligibleDischarges =
IF(
ISFILTERED(Dim_Operations_Date),
CALCULATE(
SUMX(
FILTER(
Fact_Encounter,
Fact_Encounter[encounter_class] = "inpatient" &&
Fact_Encounter[stop_date] <= CutoffDate
),
VAR CurrPatient = Fact_Encounter[patient_id]
VAR CurrStopDT = Fact_Encounter[stop_datetime]
VAR CurrStopDate = Fact_Encounter[stop_date]
VAR NextInpatientDate =
CALCULATE(
MIN(Fact_Encounter[start_date]),
REMOVEFILTERS(Fact_Encounter),
REMOVEFILTERS(Dim_Date),
REMOVEFILTERS(Dim_Operations_Date),
REMOVEFILTERS(Dim_Facility),
REMOVEFILTERS(Dim_Department),
Fact_Encounter[patient_id] = CurrPatient,
Fact_Encounter[encounter_class] = "inpatient",
Fact_Encounter[start_datetime] > CurrStopDT
)
RETURN
IF(
NOT(ISBLANK(NextInpatientDate)) && NextInpatientDate >= CurrStopDate,
IF(DATEDIFF(CurrStopDate, NextInpatientDate, DAY) >= 1 && DATEDIFF(CurrStopDate, NextInpatientDate, DAY) <= 30, 1, 0),
0
)
),
KEEPFILTERS(TREATAS(VALUES(Dim_Operations_Date[Date]), Dim_Date[Date]))
),
SUMX(
FILTER(
Fact_Encounter,
Fact_Encounter[encounter_class] = "inpatient" &&
Fact_Encounter[stop_date] <= CutoffDate
),
VAR CurrPatient = Fact_Encounter[patient_id]
VAR CurrStopDT = Fact_Encounter[stop_datetime]
VAR CurrStopDate = Fact_Encounter[stop_date]
VAR NextInpatientDate =
CALCULATE(
MIN(Fact_Encounter[start_date]),
REMOVEFILTERS(Fact_Encounter),
REMOVEFILTERS(Dim_Date),
REMOVEFILTERS(Dim_Operations_Date),
REMOVEFILTERS(Dim_Facility),
REMOVEFILTERS(Dim_Department),
Fact_Encounter[patient_id] = CurrPatient,
Fact_Encounter[encounter_class] = "inpatient",
Fact_Encounter[start_datetime] > CurrStopDT
)
RETURN
IF(
NOT(ISBLANK(NextInpatientDate)) && NextInpatientDate >= CurrStopDate,
IF(DATEDIFF(CurrStopDate, NextInpatientDate, DAY) >= 1 && DATEDIFF(CurrStopDate, NextInpatientDate, DAY) <= 30, 1, 0),
0
)
)
)
RETURN
EligibleDischarges
```

### 45. `30-Day Acute Readmission Rate`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `0`
- **Referenced By:** Card Acute 30-Day Return, Inpatient 30-Day Readmission Rate
```dax
DIVIDE([Inpatient 30-Day Return Discharges], [Eligible Inpatient Index Discharges])
```

### 46. `Inpatient 30-Day Readmission Rate`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
[30-Day Acute Readmission Rate]
```

### 47. `Card Acute 30-Day Return`
- **Display Folder:** `02_Operations` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Hospital Operations: p2_kpi_readmission
```dax
VAR Elig = [Eligible Inpatient Index Discharges]
VAR Rate = [30-Day Acute Readmission Rate]
RETURN
IF(ISBLANK(Elig) || Elig = 0 || ISBLANK(Rate), "N/A", FORMAT(Rate, "0.00%"))
```

### 48. `Encounters MoM %`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
VAR PrevMonth = CALCULATE([Total Encounters], DATEADD(Dim_Date[Date], -1, MONTH))
RETURN
DIVIDE([Total Encounters] - PrevMonth, PrevMonth, 0.00)
```

### 49. `Encounters YoY %`
- **Display Folder:** `02_Operations` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
VAR PrevYear = CALCULATE([Total Encounters], SAMEPERIODLASTYEAR(Dim_Date[Date]))
RETURN
DIVIDE([Total Encounters] - PrevYear, PrevYear, 0.00)
```

### 50. `Total Billed Amount`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `2`
- **Used In:** Revenue Cycle: p3_v2_trend, Revenue Cycle: p3_v3_payer_scatter
- **Referenced By:** Average Claim Value, Billed Amount MoM %, Billed Amount YoY %, Billed Claims by Facility, Total Billed Amount (USD)
```dax
CALCULATE(SUM(Fact_Claim[total_billed_amount]), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 51. `Total Paid Amount`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** Paid Claims by Facility, Total Paid Amount (USD)
```dax
CALCULATE(SUM(Fact_Claim[total_paid_amount]), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 52. `Total Outstanding Balance`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_v6_claims_table
- **Referenced By:** Card Outstanding Balance, Outstanding Balance Amount
```dax
CALCULATE(SUM(Fact_Claim[outstanding_amount]), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 53. `Outstanding Balance Amount`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
COALESCE([Total Outstanding Balance], 0.0)
```

### 54. `Total Claims Incurred`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `#,##0` | **Direct Visuals:** `2`
- **Used In:** Revenue Cycle: p3_v3_payer_scatter, Revenue Cycle: p3_v6_claims_table
- **Referenced By:** Average Claim Value, Card Total Claims, Claim Denial Rate, Total Denied Claims
```dax
CALCULATE(COUNTROWS(Fact_Claim), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 55. `Total Patient OOP Liability`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** Patient Financial Liability Share %, Patient Out-of-Pocket Liability
```dax
SUM(Fact_Encounter[patient_out_of_pocket])
```

### 56. `Patient Out-of-Pocket Liability`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
[Total Patient OOP Liability]
```

### 57. `Patient Financial Liability Share %`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `0.00%` | **Direct Visuals:** `0`
- **Referenced By:** Card Patient OOP Share %
```dax
DIVIDE([Total Patient OOP Liability], SUM(Fact_Encounter[total_claim_cost]))
```

### 58. `Card Patient OOP Share %`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR ShareVal = [Patient Financial Liability Share %]
RETURN
IF(ISBLANK(ShareVal), "N/A", FORMAT(ShareVal, "0.00%"))
```

### 59. `Total Insurance Coverage`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** Payer Coverage Ratio %
```dax
SUM(Fact_Encounter[payer_coverage])
```

### 60. `Payer Coverage Ratio %`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
DIVIDE([Total Insurance Coverage], SUM(Fact_Encounter[total_claim_cost]))
```

### 61. `Total Denied Claims`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** Claim Denial Rate
```dax
VAR ClaimsCnt = [Total Claims Incurred]
VAR DeniedCnt = CALCULATE(COUNTROWS(Fact_Claim), KEEPFILTERS(Fact_Claim[claim_status] = "DENIED"), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
RETURN
IF(ClaimsCnt > 0, COALESCE(DeniedCnt, 0), BLANK())
```

### 62. `Claim Denial Rate`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `0.00%` | **Direct Visuals:** `0`
- **Referenced By:** Card Claim Denial Rate
```dax
VAR ClaimsCnt = [Total Claims Incurred]
RETURN
IF(ClaimsCnt > 0, DIVIDE(COALESCE([Total Denied Claims], 0), ClaimsCnt), BLANK())
```

### 63. `Card Claim Denial Rate`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_kpi_denial
```dax
VAR Rate = [Claim Denial Rate]
RETURN
IF(ISBLANK(Rate), "N/A", FORMAT(Rate, "0.00%"))
```

### 64. `Total Line Charges (Transactions)`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
CALCULATE(SUM(Fact_Claim_Transaction[line_amount]), KEEPFILTERS(Fact_Claim_Transaction[transaction_type] = "CHARGE"))
```

### 65. `Total Line Payments (Transactions)`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
CALCULATE(SUM(Fact_Claim_Transaction[line_payments]), KEEPFILTERS(Fact_Claim_Transaction[transaction_type] = "PAYMENT"))
```

### 66. `Average Cost per Emergency Visit`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), KEEPFILTERS(Fact_Encounter[encounter_class] = "emergency"))
```

### 67. `Average Cost per Ambulatory Visit`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), KEEPFILTERS(Fact_Encounter[encounter_class] = "ambulatory"))
```

### 68. `Average Cost per Encounter`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
DIVIDE(SUM(Fact_Encounter[total_claim_cost]), [Total Encounters])
```

### 69. `Total Encounter Charges`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** Total Facility Cost (Encounters)
```dax
SUM(Fact_Encounter[total_claim_cost])
```

### 70. `Total Facility Cost (Encounters)`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
[Total Encounter Charges]
```

### 71. `Billed Claims by Facility`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_v5_claims_fac
```dax
[Total Billed Amount]
```

### 72. `Paid Claims by Facility`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
[Total Paid Amount]
```

### 73. `Billed Amount MoM %`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
VAR PrevMonth = CALCULATE([Total Billed Amount], DATEADD(Dim_Date[Date], -1, MONTH))
RETURN
DIVIDE([Total Billed Amount] - PrevMonth, PrevMonth, 0.00)
```

### 74. `Billed Amount YoY %`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
VAR PrevYear = CALCULATE([Total Billed Amount], SAMEPERIODLASTYEAR(Dim_Date[Date]))
RETURN
DIVIDE([Total Billed Amount] - PrevYear, PrevYear, 0.00)
```

### 75. `Total Survey Responses`
- **Display Folder:** `04_Patient_Experience` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** Bottom-Box Rating % (1-2 Stars), High-Delay Share % (>45 Min), Top-Box Rating % (4-5 Stars)
```dax
COUNTROWS(Fact_Feedback)
```

### 76. `Completed Surveys`
- **Display Folder:** `04_Patient_Experience` | **Format:** `#,##0` | **Direct Visuals:** `5`
- **Used In:** Patient Experience: p4_kpi_surveys, Patient Experience: p4_v2_sat_dist, Patient Experience: p4_v3_wait_dist, Patient Experience: p4_v5_wait_vs_sat, Patient Experience: p4_v6_fac_table
- **Referenced By:** Highest-Rated Facility, Highest-Rated Facility Name, Lowest-Rated Facility, Lowest-Rated Facility Name
```dax
COALESCE(COUNTROWS(Fact_Feedback), 0)
```

### 77. `Average Satisfaction Rating`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.00` | **Direct Visuals:** `4`
- **Used In:** Patient Experience: p4_v1_sat_trend, Patient Experience: p4_v4_dept_sat, Patient Experience: p4_v5_wait_vs_sat, Patient Experience: p4_v6_fac_table
- **Referenced By:** Card Average Satisfaction, Highest-Rated Facility, Highest-Rated Facility Name, Lowest-Rated Facility, Lowest-Rated Facility Name, Satisfaction Tier, Satisfaction Tier Color
```dax
AVERAGE(Fact_Feedback[satisfaction_score])
```

### 78. `Top-Box Rating % (4-5 Stars)`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.00%` | **Direct Visuals:** `0`
- **Referenced By:** Card Top-Box Rating %
```dax
VAR TotalSurveys = [Total Survey Responses]
RETURN
IF(TotalSurveys > 0, DIVIDE(COALESCE(CALCULATE(COUNTROWS(Fact_Feedback), KEEPFILTERS(Fact_Feedback[satisfaction_score] >= 4)), 0), TotalSurveys), BLANK())
```

### 79. `Card Top-Box Rating %`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Patient Experience: p4_kpi_topbox
```dax
VAR Rate = [Top-Box Rating % (4-5 Stars)]
RETURN
IF(ISBLANK(Rate), "N/A", FORMAT(Rate, "0.00%"))
```

### 80. `Bottom-Box Rating % (1-2 Stars)`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
VAR TotalSurveys = [Total Survey Responses]
RETURN
IF(TotalSurveys > 0, DIVIDE(COALESCE(CALCULATE(COUNTROWS(Fact_Feedback), KEEPFILTERS(Fact_Feedback[satisfaction_score] <= 2)), 0), TotalSurveys), BLANK())
```

### 81. `Mean Waiting Time (Minutes)`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.0` | **Direct Visuals:** `2`
- **Used In:** Patient Experience: p4_v5_wait_vs_sat, Patient Experience: p4_v6_fac_table
- **Referenced By:** Card Mean Waiting Time
```dax
AVERAGE(Fact_Feedback[waiting_time_minutes])
```

### 82. `Card Mean Waiting Time`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Patient Experience: p4_kpi_wait
```dax
VAR Val = [Mean Waiting Time (Minutes)]
RETURN
IF(ISBLANK(Val), "N/A", FORMAT(Val, "0.0"))
```

### 83. `Median Waiting Time (Minutes)`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.0` | **Direct Visuals:** `0`
```dax
MEDIAN(Fact_Feedback[waiting_time_minutes])
```

### 84. `90th Percentile Waiting Time`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.0` | **Direct Visuals:** `0`
```dax
PERCENTILE.INC(Fact_Feedback[waiting_time_minutes], 0.90)
```

### 85. `High-Delay Share % (>45 Min)`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
VAR TotalSurveys = [Total Survey Responses]
RETURN
IF(TotalSurveys > 0, DIVIDE(COALESCE(CALCULATE(COUNTROWS(Fact_Feedback), KEEPFILTERS(Fact_Feedback[waiting_time_minutes] > 45)), 0), TotalSurveys), BLANK())
```

### 86. `Total Grievances Filed`
- **Display Folder:** `04_Patient_Experience` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** Grievance Rate per 1k Visits
```dax
CALCULATE(COUNTROWS(Fact_Feedback), KEEPFILTERS(NOT(ISBLANK(Fact_Feedback[complaint_category])) && Fact_Feedback[complaint_category] <> "None" && Fact_Feedback[complaint_category] <> "No Grievance"))
```

### 87. `Grievance Rate per 1k Visits`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.00` | **Direct Visuals:** `0`
- **Referenced By:** Card Grievance Rate per 1k Visits
```dax
VAR EncCnt =
IF(
ISFILTERED(Dim_Date),
[Total Encounters],
CALCULATE([Total Encounters], KEEPFILTERS(TREATAS(VALUES(Dim_Survey_Date[Date]), Dim_Date[Date])))
)
RETURN
IF(EncCnt > 0 && COUNTROWS(Fact_Feedback) > 0, DIVIDE(COALESCE([Total Grievances Filed], 0), EncCnt) * 1000, BLANK())
```

### 88. `Card Grievance Rate per 1k Visits`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR Val = [Grievance Rate per 1k Visits]
RETURN
IF(ISBLANK(Val), "N/A", FORMAT(Val, "0.00"))
```

### 89. `Waiting-Time Satisfaction Elasticity`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.0000` | **Direct Visuals:** `0`
```dax
VAR MeanW = AVERAGE(Fact_Feedback[waiting_time_minutes])
VAR MeanS = AVERAGE(Fact_Feedback[satisfaction_score])
VAR CovSum = SUMX(Fact_Feedback, (Fact_Feedback[waiting_time_minutes] - MeanW) * (Fact_Feedback[satisfaction_score] - MeanS))
VAR VarSum = SUMX(Fact_Feedback, (Fact_Feedback[waiting_time_minutes] - MeanW) * (Fact_Feedback[waiting_time_minutes] - MeanW))
RETURN
DIVIDE(CovSum, VarSum, 0.0000)
```

### 90. `DQ Encounter Row Count Audit`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Domain Covered Facilities, DQ Encounter Coverage Status, DQ Record Integrity Status, DQ Total Records Audited, DQ Warehouse Integrity Score %
```dax
COALESCE(COUNTROWS(Fact_Encounter), 0)
```

### 91. `DQ Claim Row Count Audit`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Record Integrity Status, DQ Total Records Audited, DQ Warehouse Integrity Score %
```dax
CALCULATE(COALESCE(COUNTROWS(Fact_Claim), 0), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
```

### 92. `DQ Bed Daily Row Count Audit`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Bed Coverage Status, DQ Domain Covered Facilities, DQ Missing Bed Data Indicator, DQ Record Integrity Status, DQ Total Records Audited, DQ Warehouse Integrity Score %
```dax
COALESCE(COUNTROWS(Fact_Bed_Daily), 0)
```

### 93. `DQ Feedback Row Count Audit`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Domain Covered Facilities, DQ Missing Survey Data Indicator, DQ Record Integrity Status, DQ Survey Coverage Status, DQ Total Records Audited, DQ Warehouse Integrity Score %
```dax
COALESCE(COUNTROWS(Fact_Feedback), 0)
```

### 94. `DQ Orphan Patient Encounters`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Check Violation Count, DQ Record Integrity Status, DQ Total Orphan Records, DQ Warehouse Integrity Score %
```dax
VAR Orphans = EXCEPT(VALUES(Fact_Encounter[patient_id]), VALUES(Dim_Patient[patient_id]))
RETURN
COALESCE(COUNTROWS(Orphans), 0)
```

### 95. `DQ Negative Claim Cost Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Check Violation Count, DQ Record Integrity Status, DQ Total Violation Count, DQ Warehouse Integrity Score %
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(Fact_Encounter[total_claim_cost] < 0 || Fact_Encounter[base_encounter_cost] < 0 || Fact_Encounter[payer_coverage] < 0)), 0)
```

### 96. `DQ Out-of-Bounds Occupancy Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Check Violation Count, DQ Record Integrity Status, DQ Total Violation Count, DQ Warehouse Integrity Score %
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Bed_Daily), KEEPFILTERS(Fact_Bed_Daily[occupancy_rate] < 0 || Fact_Bed_Daily[occupancy_rate] > 1.0 || Fact_Bed_Daily[occupied_beds] > Fact_Bed_Daily[available_beds] || Fact_Bed_Daily[available_beds] <= 0)), 0)
```

### 97. `DQ Invalid Satisfaction Score Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Check Violation Count, DQ Record Integrity Status, DQ Total Violation Count, DQ Warehouse Integrity Score %
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Feedback), KEEPFILTERS(Fact_Feedback[satisfaction_score] < 1 || Fact_Feedback[satisfaction_score] > 5 || Fact_Feedback[waiting_time_minutes] < 0)), 0)
```

### 98. `DQ Missing Required Date Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Check Violation Count, DQ Record Integrity Status, DQ Total Violation Count, DQ Warehouse Integrity Score %
```dax
VAR EncNulls = CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(ISBLANK(Fact_Encounter[start_date])))
VAR ClmNulls = CALCULATE(COUNTROWS(Fact_Claim), KEEPFILTERS(ISBLANK(Fact_Claim[service_date])), USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id]))
VAR BedNulls = CALCULATE(COUNTROWS(Fact_Bed_Daily), KEEPFILTERS(ISBLANK(Fact_Bed_Daily[date_id])))
VAR FbNulls = CALCULATE(COUNTROWS(Fact_Feedback), KEEPFILTERS(ISBLANK(Fact_Feedback[feedback_date])))
RETURN
COALESCE(EncNulls, 0) + COALESCE(ClmNulls, 0) + COALESCE(BedNulls, 0) + COALESCE(FbNulls, 0)
```

### 99. `DQ Invalid Encounter Chronology Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Check Violation Count, DQ Record Integrity Status, DQ Total Violation Count, DQ Warehouse Integrity Score %
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Encounter), KEEPFILTERS(NOT(ISBLANK(Fact_Encounter[stop_datetime])) && Fact_Encounter[stop_datetime] < Fact_Encounter[start_datetime])), 0)
```

### 100. `DQ Facility Coverage Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `0`
- **Referenced By:** DQ Coverage Bucket Facilities
```dax
VAR HasEnc = COUNTROWS(Fact_Encounter) > 0
VAR HasBed = COUNTROWS(Fact_Bed_Daily) > 0
VAR HasFb = COUNTROWS(Fact_Feedback) > 0
RETURN
IF(
NOT(HasEnc),
"No Encounters",
IF(HasBed && HasFb, "Full Coverage", IF(HasBed, "Missing Surveys", IF(HasFb, "Missing Bed Data", "Missing Bed & Survey")))
)
```

### 101. `DQ Record Integrity Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Integrity Status, DQ Integrity Status Color, DQ Overall Test Status
```dax
VAR HasOrphans = [DQ Orphan Patient Encounters]
VAR HasNegativeCost = [DQ Negative Claim Cost Violations]
VAR HasBadOccupancy = [DQ Out-of-Bounds Occupancy Violations]
VAR HasBadScores = [DQ Invalid Satisfaction Score Violations]
VAR HasMissingDates = [DQ Missing Required Date Violations]
VAR HasBadChrono = [DQ Invalid Encounter Chronology Violations]
VAR EncRows = [DQ Encounter Row Count Audit]
VAR ClaimRows = [DQ Claim Row Count Audit]
VAR BedRows = [DQ Bed Daily Row Count Audit]
VAR FeedbackRows = [DQ Feedback Row Count Audit]
VAR GlobalLoadFailed = COALESCE(CALCULATE(COUNTROWS(Fact_Encounter), ALL(Fact_Encounter)), 0) = 0 || COALESCE(CALCULATE(COUNTROWS(Fact_Claim), ALL(Fact_Claim)), 0) = 0
VAR ClinicalViolations = [DQ Clinical Orphan Violations] + [DQ Condition Classification Violations] + [DQ Clinical Cost Violations]
VAR CriticalViolations = HasOrphans + HasNegativeCost + HasBadOccupancy + HasBadScores + HasMissingDates + HasBadChrono + ClinicalViolations
VAR HasActivity = EncRows > 0 || ClaimRows > 0 || BedRows > 0 || FeedbackRows > 0
RETURN
IF(GlobalLoadFailed || CriticalViolations > 0, "FAIL", IF(HasActivity, "PASS", "NOT ASSESSED"))
```

### 102. `DQ Integrity Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `0`
```dax
[DQ Record Integrity Status]
```

### 103. `DQ Encounter Coverage Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Coverage Status
```dax
IF([DQ Encounter Row Count Audit] > 0, "PRESENT", "REVIEW REQUIRED")
```

### 104. `DQ Bed Coverage Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Coverage Status
```dax
VAR BedRows = [DQ Bed Daily Row Count Audit]
VAR ActiveInpFacs = CALCULATE(DISTINCTCOUNT(Fact_Encounter[facility_id]), KEEPFILTERS(Fact_Encounter[encounter_class] = "inpatient"))
VAR MonitoredBedFacs = DISTINCTCOUNT(Fact_Bed_Daily[facility_id])
VAR HasBedsDepts = CALCULATE(COUNTROWS(Dim_Department), KEEPFILTERS(Dim_Department[has_beds] = TRUE()))
VAR MonitoredBedDepts = DISTINCTCOUNT(Fact_Bed_Daily[department_id])
RETURN
IF(
ISINSCOPE(Dim_Facility[facility_id]) || ISINSCOPE(Dim_Facility[facility_name]),
IF(BedRows > 0, "PRESENT", "REVIEW REQUIRED"),
IF(BedRows > 0 && MonitoredBedFacs >= ActiveInpFacs && MonitoredBedDepts >= HasBedsDepts, "PRESENT", "REVIEW REQUIRED")
)
```

### 105. `DQ Survey Coverage Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v4_facility_audit
- **Referenced By:** DQ Coverage Status
```dax
VAR FeedbackRows = [DQ Feedback Row Count Audit]
VAR EncFacs = DISTINCTCOUNT(Fact_Encounter[facility_id])
VAR SurveyFacs = DISTINCTCOUNT(Fact_Feedback[facility_id])
RETURN
IF(
ISINSCOPE(Dim_Facility[facility_id]) || ISINSCOPE(Dim_Facility[facility_name]),
IF(FeedbackRows > 0, "PRESENT", "REVIEW REQUIRED"),
IF(FeedbackRows > 0 && SurveyFacs >= EncFacs, "PRESENT", "REVIEW REQUIRED")
)
```

### 106. `DQ Coverage Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_kpi_coverage
- **Referenced By:** DQ Coverage Status Color, DQ Overall Test Status
```dax
VAR EncCov = [DQ Encounter Coverage Status]
VAR BedCov = [DQ Bed Coverage Status]
VAR SurvCov = [DQ Survey Coverage Status]
RETURN
IF(EncCov = "PRESENT" && BedCov = "PRESENT" && SurvCov = "PRESENT", "COMPLETE", "REVIEW REQUIRED")
```

### 107. `DQ Overall Test Status`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `0`
- **Referenced By:** DQ Overall Status Color
```dax
VAR Integ = [DQ Record Integrity Status]
VAR Cov = [DQ Coverage Status]
RETURN
IF(Integ = "FAIL", "FAIL", IF(Cov = "REVIEW REQUIRED", "REVIEW REQUIRED", "PASS"))
```

### 108. `DQ Warehouse Integrity Score %`
- **Display Folder:** `05_Data_Quality` | **Format:** `0.0%` | **Direct Visuals:** `0`
```dax
VAR C1 = IF([DQ Orphan Patient Encounters] = 0 && [DQ Encounter Row Count Audit] > 0, 1, 0)
VAR C2 = IF([DQ Negative Claim Cost Violations] = 0 && [DQ Claim Row Count Audit] > 0, 1, 0)
VAR C3 = IF([DQ Out-of-Bounds Occupancy Violations] = 0 && [DQ Bed Daily Row Count Audit] > 0, 1, 0)
VAR C4 = IF([DQ Invalid Satisfaction Score Violations] = 0 && [DQ Feedback Row Count Audit] > 0, 1, 0)
VAR C5 = IF([DQ Missing Required Date Violations] = 0 && [DQ Invalid Encounter Chronology Violations] = 0, 1, 0)
RETURN
DIVIDE(C1 + C2 + C3 + C4 + C5, 5.0, 0.0)
```

### 109. `DQ Overall Status Color`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR StatusText = [DQ Overall Test Status]
RETURN
IF(StatusText = "PASS", "#0F9D91", IF(StatusText = "REVIEW REQUIRED", "#E5A000", "#DC4444"))
```

### 110. `Average Patient Age`
- **Display Folder:** `01_Executive` | **Format:** `0.0` | **Direct Visuals:** `0`
- **Referenced By:** Card Average Patient Age
```dax
VAR ActivePatients = VALUES(Fact_Encounter[patient_id])
RETURN
IF(COUNTROWS(ActivePatients) > 0, AVERAGEX(ActivePatients, CALCULATE(AVERAGE(Dim_Patient[age]))), AVERAGE(Dim_Patient[age]))
```

### 111. `Card Average Patient Age`
- **Display Folder:** `01_Executive` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Executive Overview: p1_kpi_age
```dax
VAR Val = [Average Patient Age]
RETURN
IF(ISBLANK(Val), "N/A", FORMAT(Val, "0.0") & " yrs")
```

### 112. `Card Total Encounters`
- **Display Folder:** `01_Executive` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Executive Overview: p1_kpi_encounters
```dax
FORMAT(COALESCE([Total Encounters], 0), "#,##0")
```

### 113. `Total Bed Capacity`
- **Display Folder:** `02_Operations` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Hospital Operations: p2_v6_fac_summary
- **Referenced By:** Card Total Bed Capacity
```dax
VAR DailyTotals = SUMMARIZE(Fact_Bed_Daily, Fact_Bed_Daily[date_id], "Cap", SUM(Fact_Bed_Daily[available_beds]))
RETURN
IF(COUNTROWS(DailyTotals) > 0, AVERAGEX(DailyTotals, [Cap]), BLANK())
```

### 114. `Card Total Bed Capacity`
- **Display Folder:** `02_Operations` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Hospital Operations: p2_kpi_capacity
```dax
VAR Val = [Total Bed Capacity]
RETURN
IF(ISBLANK(Val), "N/A", FORMAT(Val, "#,##0"))
```

### 115. `Average Daily Free Beds`
- **Display Folder:** `02_Operations` | **Format:** `#,##0.0` | **Direct Visuals:** `0`
- **Referenced By:** Card Available Free Beds
```dax
VAR DailyFree = SUMMARIZE(Fact_Bed_Daily, Fact_Bed_Daily[date_id], "Free", SUM(Fact_Bed_Daily[available_beds]) - SUM(Fact_Bed_Daily[occupied_beds]))
RETURN
IF(COUNTROWS(DailyFree) > 0, AVERAGEX(DailyFree, [Free]), BLANK())
```

### 116. `Card Available Free Beds`
- **Display Folder:** `02_Operations` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Hospital Operations: p2_kpi_free_beds
```dax
VAR Val = [Average Daily Free Beds]
RETURN
IF(ISBLANK(Val), "N/A", FORMAT(Val, "#,##0"))
```

### 117. `Total Daily Occupied Beds`
- **Display Folder:** `02_Operations` | **Format:** `#,##0.0` | **Direct Visuals:** `0`
```dax
VAR DailyOcc = SUMMARIZE(Fact_Bed_Daily, Fact_Bed_Daily[date_id], "Occ", SUM(Fact_Bed_Daily[occupied_beds]))
RETURN
IF(COUNTROWS(DailyOcc) > 0, AVERAGEX(DailyOcc, [Occ]), BLANK())
```

### 118. `Card Total Claims`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_kpi_claims
```dax
FORMAT(COALESCE([Total Claims Incurred], 0), "#,##0")
```

### 119. `Card Outstanding Balance`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_kpi_outstanding
```dax
FORMAT(COALESCE([Total Outstanding Balance], 0), "$#,##0")
```

### 120. `Facilities with Feedback`
- **Display Folder:** `04_Patient_Experience` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** Card Facilities with Feedback
```dax
COALESCE(DISTINCTCOUNT(Fact_Feedback[facility_id]), 0)
```

### 121. `Card Facilities with Feedback`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `0`
```dax
FORMAT([Facilities with Feedback], "#,##0")
```

### 122. `Feedback Coverage %`
- **Display Folder:** `04_Patient_Experience` | **Format:** `0.0%` | **Direct Visuals:** `0`
- **Referenced By:** Card Feedback Coverage
```dax
DIVIDE(DISTINCTCOUNT(Fact_Feedback[facility_id]), CALCULATE(COUNTROWS(Dim_Facility), ALL(Dim_Facility)), 0)
```

### 123. `Card Feedback Coverage`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `0`
```dax
FORMAT([Feedback Coverage %], "0.0%")
```

### 124. `Highest-Rated Facility`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Patient Experience: p4_kpi_highest
```dax
VAR FacStats =
FILTER(
ADDCOLUMNS(
VALUES(Dim_Facility[facility_id]),
"FacName", CALCULATE(MAX(Dim_Facility[facility_name])),
"AvgScore", [Average Satisfaction Rating],
"RespCnt", [Completed Surveys]
),
[RespCnt] >= 10 && NOT(ISBLANK([AvgScore]))
)
VAR TopFac = TOPN(1, FacStats, [AvgScore], DESC, [RespCnt], DESC, [FacName], ASC)
RETURN
IF(COUNTROWS(TopFac) > 0, FORMAT(MAXX(TopFac, [AvgScore]), "0.00") & " / 5", "N/A")
```

### 125. `Highest-Rated Facility Name`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR FacStats =
FILTER(
ADDCOLUMNS(
VALUES(Dim_Facility[facility_id]),
"FacName", CALCULATE(MAX(Dim_Facility[facility_name])),
"AvgScore", [Average Satisfaction Rating],
"RespCnt", [Completed Surveys]
),
[RespCnt] >= 10 && NOT(ISBLANK([AvgScore]))
)
VAR TopFac = TOPN(1, FacStats, [AvgScore], DESC, [RespCnt], DESC, [FacName], ASC)
RETURN
IF(COUNTROWS(TopFac) > 0, MAXX(TopFac, [FacName]) & " (n=" & FORMAT(MAXX(TopFac, [RespCnt]), "#,##0") & ")", "Min. 10 responses")
```

### 126. `Lowest-Rated Facility`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Patient Experience: p4_kpi_lowest
```dax
VAR FacStats =
FILTER(
ADDCOLUMNS(
VALUES(Dim_Facility[facility_id]),
"FacName", CALCULATE(MAX(Dim_Facility[facility_name])),
"AvgScore", [Average Satisfaction Rating],
"RespCnt", [Completed Surveys]
),
[RespCnt] >= 10 && NOT(ISBLANK([AvgScore]))
)
VAR BotFac = TOPN(1, FacStats, [AvgScore], ASC, [RespCnt], DESC, [FacName], ASC)
RETURN
IF(COUNTROWS(BotFac) > 0, FORMAT(MINX(BotFac, [AvgScore]), "0.00") & " / 5", "N/A")
```

### 127. `Lowest-Rated Facility Name`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR FacStats =
FILTER(
ADDCOLUMNS(
VALUES(Dim_Facility[facility_id]),
"FacName", CALCULATE(MAX(Dim_Facility[facility_name])),
"AvgScore", [Average Satisfaction Rating],
"RespCnt", [Completed Surveys]
),
[RespCnt] >= 10 && NOT(ISBLANK([AvgScore]))
)
VAR BotFac = TOPN(1, FacStats, [AvgScore], ASC, [RespCnt], DESC, [FacName], ASC)
RETURN
IF(COUNTROWS(BotFac) > 0, MAXX(BotFac, [FacName]) & " (n=" & FORMAT(MAXX(BotFac, [RespCnt]), "#,##0") & ")", "Min. 10 responses")
```

### 128. `Satisfaction Tier`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Patient Experience: p4_v6_fac_table
```dax
VAR Score = [Average Satisfaction Rating]
RETURN
IF(ISBLANK(Score), "N/A", IF(Score >= 3.8, "Good", IF(Score >= 3.0, "Average", "Needs Attention")))
```

### 129. `Satisfaction Tier Color`
- **Display Folder:** `04_Patient_Experience` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR Score = [Average Satisfaction Rating]
RETURN
IF(ISBLANK(Score), "#94A3B8", IF(Score >= 3.8, "#0F9D91", IF(Score >= 3.0, "#E5A000", "#DC4444")))
```

### 130. `DQ Orphan Facility Encounters`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Check Violation Count, DQ Total Orphan Records
```dax
VAR Orphans = EXCEPT(VALUES(Fact_Encounter[facility_id]), VALUES(Dim_Facility[facility_id]))
RETURN
COALESCE(COUNTROWS(Orphans), 0)
```

### 131. `DQ Orphan Provider Encounters`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Check Violation Count, DQ Total Orphan Records
```dax
VAR Orphans = EXCEPT(VALUES(Fact_Encounter[provider_id]), VALUES(Dim_Provider[provider_id]))
RETURN
COALESCE(COUNTROWS(Orphans), 0)
```

### 132. `DQ Total Orphan Records`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_kpi_orphans
- **Referenced By:** DQ Total Violation Count
```dax
[DQ Orphan Patient Encounters] + [DQ Orphan Facility Encounters] + [DQ Orphan Provider Encounters]
```

### 133. `DQ Total Violation Count`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Check Violation Count
```dax
[DQ Total Orphan Records] + [DQ Negative Claim Cost Violations] + [DQ Out-of-Bounds Occupancy Violations] + [DQ Invalid Satisfaction Score Violations] + [DQ Missing Required Date Violations] + [DQ Invalid Encounter Chronology Violations] + [DQ Clinical Orphan Violations] + [DQ Condition Classification Violations] + [DQ Clinical Cost Violations]
```

### 134. `DQ Total Records Audited`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** Card DQ Total Records Audited
```dax
[DQ Encounter Row Count Audit] + [DQ Claim Row Count Audit] + [DQ Bed Daily Row Count Audit] + [DQ Feedback Row Count Audit]
```

### 135. `Card DQ Total Records Audited`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_kpi_records
```dax
FORMAT([DQ Total Records Audited], "#,##0")
```

### 136. `DQ Check Violation Count`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v1_check_summary
- **Referenced By:** DQ Check Status Color, DQ Check Status Label
```dax
VAR CheckLabel = SELECTEDVALUE(DQ_Check_Catalog[CheckName])
RETURN
SWITCH(
CheckLabel,
"Orphan Patient Records", [DQ Orphan Patient Encounters],
"Orphan Facility Records", [DQ Orphan Facility Encounters],
"Orphan Provider Records", [DQ Orphan Provider Encounters],
"Negative Claim Costs", [DQ Negative Claim Cost Violations],
"Invalid Bed Occupancy", [DQ Out-of-Bounds Occupancy Violations],
"Invalid Satisfaction Ratings", [DQ Invalid Satisfaction Score Violations],
"Missing Required Dates", [DQ Missing Required Date Violations],
"Invalid Encounter Chronology", [DQ Invalid Encounter Chronology Violations],
[DQ Total Violation Count]
)
```

### 137. `DQ Check Status Label`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v1_check_summary
- **Referenced By:** Failed DQ Checks, Passed DQ Checks
```dax
VAR Viol = [DQ Check Violation Count]
RETURN
IF(Viol > 0, "FAIL", "PASS")
```

### 138. `Total DQ Checks`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_kpi_overall
```dax
COUNTROWS(ALL(DQ_Check_Catalog[CheckName]))
```

### 139. `Passed DQ Checks`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_kpi_integrity
```dax
COUNTROWS(
FILTER(
ALL(DQ_Check_Catalog[CheckName]),
[DQ Check Status Label] = "PASS"
)
) + 0
```

### 140. `Failed DQ Checks`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_kpi_violations
```dax
COUNTROWS(
FILTER(
ALL(DQ_Check_Catalog[CheckName]),
[DQ Check Status Label] = "FAIL"
)
) + 0
```

### 141. `DQ Check Status Color`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `0`
```dax
IF([DQ Check Violation Count] > 0, "#DC4444", "#0F9D91")
```

### 142. `DQ Coverage Bucket Facilities`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v2_coverage_donut
```dax
VAR Bucket = SELECTEDVALUE(DQ_Coverage_Bucket[CoverageCategory])
VAR AllFacs = VALUES(Dim_Facility[facility_id])
VAR Cnt =
COUNTROWS(
FILTER(
AllFacs,
[DQ Facility Coverage Status] = Bucket
)
)
RETURN
IF(Cnt > 0, Cnt, BLANK())
```

### 143. `DQ Domain Covered Facilities`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v5_missing_cov
- **Referenced By:** DQ Domain Coverage %, DQ Domain Missing Facilities
```dax
VAR Dom = SELECTEDVALUE(DQ_Domain_Catalog[DomainName])
VAR AllFacs = VALUES(Dim_Facility[facility_id])
RETURN
SWITCH(
Dom,
"Encounter Coverage", COUNTROWS(FILTER(AllFacs, [DQ Encounter Row Count Audit] > 0)),
"Bed Data Coverage", COUNTROWS(FILTER(AllFacs, [DQ Bed Daily Row Count Audit] > 0)),
"Survey Coverage", COUNTROWS(FILTER(AllFacs, [DQ Feedback Row Count Audit] > 0)),
BLANK()
)
```

### 144. `DQ Domain Missing Facilities`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `1`
- **Used In:** Data Quality Audit: p5_v5_missing_cov
```dax
VAR TotalFacs = COUNTROWS(VALUES(Dim_Facility[facility_id]))
VAR Covered = COALESCE([DQ Domain Covered Facilities], 0)
RETURN
TotalFacs - Covered
```

### 145. `DQ Domain Coverage %`
- **Display Folder:** `05_Data_Quality` | **Format:** `0.0%` | **Direct Visuals:** `2`
- **Used In:** Data Quality Audit: p5_v3_domain_cov, Data Quality Audit: p5_v5_missing_cov
```dax
VAR TotalFacs = COUNTROWS(VALUES(Dim_Facility[facility_id]))
RETURN
DIVIDE(COALESCE([DQ Domain Covered Facilities], 0), TotalFacs, 0)
```

### 146. `DQ Missing Bed Data Indicator`
- **Display Folder:** `05_Data_Quality` | **Format:** `0` | **Direct Visuals:** `0`
```dax
VAR BedRows = [DQ Bed Daily Row Count Audit]
RETURN
IF(BedRows > 0, 0, 1)
```

### 147. `DQ Missing Survey Data Indicator`
- **Display Folder:** `05_Data_Quality` | **Format:** `0` | **Direct Visuals:** `0`
```dax
VAR FbRows = [DQ Feedback Row Count Audit]
RETURN
IF(FbRows > 0, 0, 1)
```

### 148. `DQ Integrity Status Color`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR S = [DQ Record Integrity Status]
RETURN
IF(S = "PASS", "#0F9D91", IF(S = "NOT ASSESSED" || S = "N/A", "#64748B", "#DC4444"))
```

### 149. `DQ Coverage Status Color`
- **Display Folder:** `05_Data_Quality` | **Format:** `` | **Direct Visuals:** `0`
```dax
VAR S = [DQ Coverage Status]
RETURN
IF(S = "COMPLETE", "#0F9D91", "#E5A000")
```

### 150. `Average Claim Value`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `$#,##0.00` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_v3_payer_scatter
- **Referenced By:** Average Claim Value (USD)
```dax
VAR ClaimsCnt = [Total Claims Incurred]
RETURN
IF(ClaimsCnt > 0, DIVIDE([Total Billed Amount], ClaimsCnt), BLANK())
```

### 151. `Total Billed Amount (USD)`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `` | **Direct Visuals:** `4`
- **Used In:** Revenue Cycle: p3_v2_trend, Revenue Cycle: p3_v3_payer_scatter, Revenue Cycle: p3_v5_claims_fac, Revenue Cycle: p3_v6_claims_table
```dax
VAR Val = [Total Billed Amount]
VAR IsNeg = Val < 0
VAR AbsVal = ABS(Val)
VAR Rounded = ROUND(AbsVal, 2)
VAR Whole = INT(Rounded)
VAR Cents = RIGHT("0" & INT(ROUND((Rounded - Whole) * 100, 0)), 2)
VAR Billions = INT(Whole / 1000000000)
VAR Millions = INT(MOD(Whole, 1000000000) / 1000000)
VAR Thousands = INT(MOD(Whole, 1000000) / 1000)
VAR Ones = MOD(Whole, 1000)
VAR FormattedWhole =
IF(
Billions > 0, Billions & "," & RIGHT("00" & Millions, 3) & "," & RIGHT("00" & Thousands, 3) & "," & RIGHT("00" & Ones, 3),
IF(
Millions > 0, Millions & "," & RIGHT("00" & Thousands, 3) & "," & RIGHT("00" & Ones, 3),
IF(Thousands > 0, Thousands & "," & RIGHT("00" & Ones, 3), "" & Ones)
)
)
RETURN
IF(ISBLANK(Val), BLANK(), IF(IsNeg, "-$", "$") & FormattedWhole & "." & Cents)
```

### 152. `Total Paid Amount (USD)`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `` | **Direct Visuals:** `2`
- **Used In:** Revenue Cycle: p3_v3_payer_scatter, Revenue Cycle: p3_v6_claims_table
```dax
VAR Val = [Total Paid Amount]
VAR IsNeg = Val < 0
VAR AbsVal = ABS(Val)
VAR Rounded = ROUND(AbsVal, 2)
VAR Whole = INT(Rounded)
VAR Cents = RIGHT("0" & INT(ROUND((Rounded - Whole) * 100, 0)), 2)
VAR Billions = INT(Whole / 1000000000)
VAR Millions = INT(MOD(Whole, 1000000000) / 1000000)
VAR Thousands = INT(MOD(Whole, 1000000) / 1000)
VAR Ones = MOD(Whole, 1000)
VAR FormattedWhole =
IF(
Billions > 0, Billions & "," & RIGHT("00" & Millions, 3) & "," & RIGHT("00" & Thousands, 3) & "," & RIGHT("00" & Ones, 3),
IF(
Millions > 0, Millions & "," & RIGHT("00" & Thousands, 3) & "," & RIGHT("00" & Ones, 3),
IF(Thousands > 0, Thousands & "," & RIGHT("00" & Ones, 3), "" & Ones)
)
)
RETURN
IF(ISBLANK(Val), BLANK(), IF(IsNeg, "-$", "$") & FormattedWhole & "." & Cents)
```

### 153. `Total Condition Records`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** Clinical Disorder Share %
```dax
COALESCE(COUNTROWS(Fact_Condition), 0)
```

### 154. `Total Clinical Disorder Records`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** Clinical Disorder Share %
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Condition), KEEPFILTERS(Fact_Condition[is_clinical_disorder] = TRUE())), 0)
```

### 155. `Distinct Clinical Conditions`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(CALCULATE(DISTINCTCOUNT(Fact_Condition[condition_code]), KEEPFILTERS(Fact_Condition[is_clinical_disorder] = TRUE())), 0)
```

### 156. `Patients with Clinical Conditions`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(CALCULATE(DISTINCTCOUNT(Fact_Condition[patient_id]), KEEPFILTERS(Fact_Condition[is_clinical_disorder] = TRUE())), 0)
```

### 157. `Ongoing Condition Records`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Condition), KEEPFILTERS(Fact_Condition[is_ongoing] = TRUE())), 0)
```

### 158. `Clinical Disorder Share %`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `0.0%` | **Direct Visuals:** `0`
```dax
DIVIDE([Total Clinical Disorder Records], [Total Condition Records], 0)
```

### 159. `Clinical Conditions per Encounter`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `0.00` | **Direct Visuals:** `0`
```dax
VAR EncCnt = [Total Encounters]
VAR CndCnt = CALCULATE(COUNTROWS(Fact_Condition), KEEPFILTERS(Fact_Condition[is_clinical_disorder] = TRUE()), USERELATIONSHIP(Fact_Condition[encounter_id], Fact_Encounter[encounter_id]))
RETURN
IF(EncCnt > 0, DIVIDE(COALESCE(CndCnt, 0), EncCnt), BLANK())
```

### 160. `Total Procedure Volume`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(COUNTROWS(Fact_Procedure), 0)
```

### 161. `Total Procedure Base Cost`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
COALESCE(SUM(Fact_Procedure[base_cost]), 0.0)
```

### 162. `Average Procedure Cost`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
IF(COUNTROWS(Fact_Procedure) > 0, AVERAGE(Fact_Procedure[base_cost]), BLANK())
```

### 163. `Median Procedure Cost`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
IF(COUNTROWS(Fact_Procedure) > 0, MEDIAN(Fact_Procedure[base_cost]), BLANK())
```

### 164. `Distinct Procedures`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(DISTINCTCOUNT(Fact_Procedure[procedure_code]), 0)
```

### 165. `Patients with Procedures`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(DISTINCTCOUNT(Fact_Procedure[patient_id]), 0)
```

### 166. `Procedures per Encounter`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `0.00` | **Direct Visuals:** `0`
```dax
VAR EncCnt = [Total Encounters]
VAR ProcCnt = CALCULATE(COUNTROWS(Fact_Procedure), USERELATIONSHIP(Fact_Procedure[encounter_id], Fact_Encounter[encounter_id]))
RETURN
IF(EncCnt > 0, DIVIDE(COALESCE(ProcCnt, 0), EncCnt), BLANK())
```

### 167. `Total Medication Records`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(COUNTROWS(Fact_Medication), 0)
```

### 168. `Medication Dispenses`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(SUM(Fact_Medication[dispenses]), 0)
```

### 169. `Total Medication Cost`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** High-Cost Medication Cost %
```dax
COALESCE(SUM(Fact_Medication[total_cost]), 0.0)
```

### 170. `Average Medication Cost`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
IF(COUNTROWS(Fact_Medication) > 0, AVERAGE(Fact_Medication[total_cost]), BLANK())
```

### 171. `Median Medication Cost`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
```dax
IF(COUNTROWS(Fact_Medication) > 0, MEDIAN(Fact_Medication[total_cost]), BLANK())
```

### 172. `Distinct Medications`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(DISTINCTCOUNT(Fact_Medication[medication_code]), 0)
```

### 173. `Patients with Medication Records`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(DISTINCTCOUNT(Fact_Medication[patient_id]), 0)
```

### 174. `Medication Cost Outlier Records`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Medication), KEEPFILTERS(Fact_Medication[is_cost_outlier] = TRUE())), 0)
```

### 175. `Medication Cost Outlier Spend`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `$#,##0.00` | **Direct Visuals:** `0`
- **Referenced By:** High-Cost Medication Cost %
```dax
COALESCE(CALCULATE(SUM(Fact_Medication[total_cost]), KEEPFILTERS(Fact_Medication[is_cost_outlier] = TRUE())), 0.0)
```

### 176. `DQ Condition Row Count Audit`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Clinical Records Audited
```dax
COALESCE(COUNTROWS(Fact_Condition), 0)
```

### 177. `DQ Procedure Row Count Audit`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Clinical Records Audited
```dax
COALESCE(COUNTROWS(Fact_Procedure), 0)
```

### 178. `DQ Medication Row Count Audit`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Clinical Records Audited
```dax
COALESCE(COUNTROWS(Fact_Medication), 0)
```

### 179. `DQ Clinical Patient Orphan Keys`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Clinical Orphan Violations
```dax
VAR RefPats = CALCULATETABLE(VALUES(Dim_Patient[patient_id]), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department))
VAR CndPat = COUNTROWS(EXCEPT(VALUES(Fact_Condition[patient_id]), RefPats))
VAR PrcPat = COUNTROWS(EXCEPT(VALUES(Fact_Procedure[patient_id]), RefPats))
VAR MedPat = COUNTROWS(EXCEPT(VALUES(Fact_Medication[patient_id]), RefPats))
RETURN
COALESCE(CndPat, 0) + COALESCE(PrcPat, 0) + COALESCE(MedPat, 0)
```

### 180. `DQ Clinical Encounter Orphan Keys`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Clinical Orphan Violations
```dax
VAR RefEncs = CALCULATETABLE(VALUES(Fact_Encounter[encounter_id]), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department), REMOVEFILTERS(Dim_Date))
VAR CndEnc = COUNTROWS(EXCEPT(FILTER(VALUES(Fact_Condition[encounter_id]), NOT(ISBLANK(Fact_Condition[encounter_id]))), RefEncs))
VAR PrcEnc = COUNTROWS(EXCEPT(FILTER(VALUES(Fact_Procedure[encounter_id]), NOT(ISBLANK(Fact_Procedure[encounter_id]))), RefEncs))
VAR MedEnc = COUNTROWS(EXCEPT(FILTER(VALUES(Fact_Medication[encounter_id]), NOT(ISBLANK(Fact_Medication[encounter_id]))), RefEncs))
RETURN
COALESCE(CndEnc, 0) + COALESCE(PrcEnc, 0) + COALESCE(MedEnc, 0)
```

### 181. `DQ Clinical Payer & Date Orphan Keys`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Clinical Orphan Violations
```dax
VAR RefPayers = CALCULATETABLE(VALUES(Dim_Payer[payer_id]), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department))
VAR RefDates = CALCULATETABLE(VALUES(Dim_Date[Date]), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department))
VAR MedPay = COUNTROWS(EXCEPT(FILTER(VALUES(Fact_Medication[payer_id]), NOT(ISBLANK(Fact_Medication[payer_id]))), RefPayers))
VAR CndDt = COUNTROWS(EXCEPT(VALUES(Fact_Condition[start_date]), RefDates))
VAR PrcDt = COUNTROWS(EXCEPT(VALUES(Fact_Procedure[start_date]), RefDates))
VAR MedDt = COUNTROWS(EXCEPT(VALUES(Fact_Medication[start_date]), RefDates))
RETURN
COALESCE(MedPay, 0) + COALESCE(CndDt, 0) + COALESCE(PrcDt, 0) + COALESCE(MedDt, 0)
```

### 182. `DQ Clinical Orphan Row Count`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
VAR RefPats = CALCULATETABLE(VALUES(Dim_Patient[patient_id]), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department))
VAR RefEncs = CALCULATETABLE(VALUES(Fact_Encounter[encounter_id]), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department), REMOVEFILTERS(Dim_Date))
VAR RefPayers = CALCULATETABLE(VALUES(Dim_Payer[payer_id]), REMOVEFILTERS(Dim_Facility), REMOVEFILTERS(Dim_Department))
VAR CndBadPat = EXCEPT(VALUES(Fact_Condition[patient_id]), RefPats)
VAR CndBadEnc = EXCEPT(FILTER(VALUES(Fact_Condition[encounter_id]), NOT(ISBLANK(Fact_Condition[encounter_id]))), RefEncs)
VAR PrcBadPat = EXCEPT(VALUES(Fact_Procedure[patient_id]), RefPats)
VAR PrcBadEnc = EXCEPT(FILTER(VALUES(Fact_Procedure[encounter_id]), NOT(ISBLANK(Fact_Procedure[encounter_id]))), RefEncs)
VAR MedBadPat = EXCEPT(VALUES(Fact_Medication[patient_id]), RefPats)
VAR MedBadEnc = EXCEPT(FILTER(VALUES(Fact_Medication[encounter_id]), NOT(ISBLANK(Fact_Medication[encounter_id]))), RefEncs)
VAR MedBadPay = EXCEPT(VALUES(Fact_Medication[payer_id]), RefPayers)
RETURN
COALESCE(CALCULATE(COUNTROWS(Fact_Condition), KEEPFILTERS(Fact_Condition[patient_id] IN CndBadPat || Fact_Condition[encounter_id] IN CndBadEnc)), 0)
+ COALESCE(CALCULATE(COUNTROWS(Fact_Procedure), KEEPFILTERS(Fact_Procedure[patient_id] IN PrcBadPat || Fact_Procedure[encounter_id] IN PrcBadEnc)), 0)
+ COALESCE(CALCULATE(COUNTROWS(Fact_Medication), KEEPFILTERS(Fact_Medication[patient_id] IN MedBadPat || Fact_Medication[encounter_id] IN MedBadEnc || Fact_Medication[payer_id] IN MedBadPay)), 0)
```

### 183. `DQ Clinical Orphan Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Record Integrity Status, DQ Total Violation Count
```dax
[DQ Clinical Patient Orphan Keys] + [DQ Clinical Encounter Orphan Keys] + [DQ Clinical Payer & Date Orphan Keys]
```

### 184. `DQ Condition Classification Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Record Integrity Status, DQ Total Violation Count
```dax
COALESCE(
CALCULATE(
COUNTROWS(Fact_Condition),
KEEPFILTERS(
ISBLANK(Fact_Condition[condition_category]) ||
ISBLANK(Fact_Condition[is_clinical_disorder]) ||
(Fact_Condition[condition_category] = "Clinical Disorder" && Fact_Condition[is_clinical_disorder] = FALSE()) ||
(Fact_Condition[condition_category] <> "Clinical Disorder" && Fact_Condition[is_clinical_disorder] = TRUE())
)
),
0
)
```

### 185. `DQ Clinical Cost Violations`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
- **Referenced By:** DQ Record Integrity Status, DQ Total Violation Count
```dax
VAR PrcNeg = COALESCE(CALCULATE(COUNTROWS(Fact_Procedure), KEEPFILTERS(Fact_Procedure[base_cost] < 0)), 0)
VAR MedNeg = COALESCE(CALCULATE(COUNTROWS(Fact_Medication), KEEPFILTERS(Fact_Medication[total_cost] < 0 || Fact_Medication[base_cost] < 0)), 0)
RETURN
PrcNeg + MedNeg
```

### 186. `Social Finding Count`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Condition), KEEPFILTERS(Fact_Condition[condition_category] = "Social Finding")), 0)
```

### 187. `Administrative/Preventive Count`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Condition), KEEPFILTERS(Fact_Condition[condition_category] = "Administrative/Preventive")), 0)
```

### 188. `Other Condition Count`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
COALESCE(CALCULATE(COUNTROWS(Fact_Condition), KEEPFILTERS(Fact_Condition[condition_category] = "Other")), 0)
```

### 189. `High-Cost Medication Cost %`
- **Display Folder:** `06_Clinical_Insights` | **Format:** `0.00%` | **Direct Visuals:** `0`
```dax
DIVIDE([Medication Cost Outlier Spend], [Total Medication Cost], 0)
```

### 190. `DQ Clinical Records Audited`
- **Display Folder:** `05_Data_Quality` | **Format:** `#,##0` | **Direct Visuals:** `0`
```dax
[DQ Condition Row Count Audit] + [DQ Procedure Row Count Audit] + [DQ Medication Row Count Audit]
```

### 191. `Average Claim Value (USD)`
- **Display Folder:** `03_Revenue_Cycle` | **Format:** `` | **Direct Visuals:** `1`
- **Used In:** Revenue Cycle: p3_v3_payer_scatter
```dax
VAR Val = [Average Claim Value]
VAR Rounded = ROUND(ABS(Val), 2)
VAR Whole = INT(Rounded)
VAR Cents = RIGHT("0" & INT(ROUND((Rounded - Whole) * 100, 0)), 2)
VAR Thousands = INT(MOD(Whole, 1000000) / 1000)
VAR Ones = MOD(Whole, 1000)
VAR FormattedWhole = IF(Thousands > 0, Thousands & "," & RIGHT("00" & Ones, 3), "" & Ones)
RETURN
IF(ISBLANK(Val), BLANK(), IF(Val < 0, "-$", "$") & FormattedWhole & "." & Cents)
```

