# MediPulse — Phase 6 (`Clinical Insights`) Audit & Documentation Addendum

- **Page Name:** `Clinical Insights` | **Page ID:** `5db8e6bbcc6c7cc157d4`
- **Visual Count:** `23` (`6` KPIs, `6` analytical visuals, `1` date slicer, `6` nav buttons, `4` chrome)
- **Six-Page Totals:** `6` pages, **`147` visuals**, **`36 / 36` valid `PageNavigation` links**, **`0` overlaps**, **`0` out-of-bounds**
- **Model Totals:** `27` TMDL tables (incl. auto-generated `LocalDateTable_*` & `DateTableTemplate_*`), `191` measures, `41` relationships (`35` active, `6` inactive)
- **Backup:** `backups/MediPulse_pre_phase6_clinical_20261230_2024/powerbi/` (`177` files)

## Page 6 Visual-to-Measure Mapping

| Visual ID | Title | Type | Geometry (`x,y,w×h`) | Bindings (`role: field`) |
| :--- | :--- | :--- | :--- | :--- |
| `p6_kpi_disorders` | Clinical Disorders | `card` | `200,108,194x86` | Values: _Measures.Total Clinical Disorder Records |
| `p6_kpi_med_cost` | Medication Cost ($M) | `card` | `1024,108,194x86` | Values: _Measures.Total Medication Cost |
| `p6_kpi_med_median` | Median Med Cost | `card` | `1230,108,194x86` | Values: _Measures.Median Medication Cost |
| `p6_kpi_medications` | Medication Records | `card` | `818,108,194x86` | Values: _Measures.Total Medication Records |
| `p6_kpi_patients` | Patients w/ Disorders | `card` | `406,108,194x86` | Values: _Measures.Patients with Clinical Conditions |
| `p6_kpi_procedures` | Procedure Volume | `card` | `612,108,194x86` | Values: _Measures.Total Procedure Volume |
| `p6_slicer_date` | Observation Date (Default 2016–2026) | `slicer` | `920,12,504x86` | Values: Dim_Date.Date |
| `p6_v1_condition_cat` | Condition Category Breakdown | `donutChart` | `200,204,396x290` | Category: Fact_Condition.condition_category; Y: _Measures.Total Condition Records |
| `p6_v2_top_disorders` | Top 10 Clinical Disorders | `clusteredBarChart` | `608,204,404x290` | Category: Fact_Condition.condition_description; Y: _Measures.Total Clinical Disorder Records |
| `p6_v3_top_procedures` | Top 10 Procedures | `clusteredBarChart` | `1024,204,400x290` | Category: Fact_Procedure.procedure_description; Y: _Measures.Total Procedure Volume; Tooltips: _Measures.Total Procedure Base Cost; Tooltips: _Measures.Median Procedure Cost |
| `p6_v4_top_medications` | Top 10 Medications | `clusteredBarChart` | `200,506,400x288` | Category: Fact_Medication.medication_description; Y: _Measures.Total Medication Records; Tooltips: _Measures.Total Medication Cost; Tooltips: _Measures.Median Medication Cost |
| `p6_v5_clinical_trend` | Annual Clinical Activity Trend | `lineChart` | `612,506,412x288` | Category: Dim_Date.Year; Y: _Measures.Total Clinical Disorder Records; Y: _Measures.Total Procedure Volume; Y: _Measures.Total Medication Records |
| `p6_v6_demographics` | Patients w/ Disorders by Age & Gender | `clusteredColumnChart` | `1036,506,388x288` | Category: Dim_Patient.age_group; Series: Dim_Patient.gender; Y: _Measures.Patients with Clinical Conditions |
| `pg_header` |  | `textbox` | `200,16,680x72` | — |
| `sb_brand` |  | `textbox` | `68,19,108x48` | — |
| `sb_footer` |  | `textbox` | `14,622,154x52` | — |
| `sb_logo` |  | `image` | `16,18,46x46` | — |
| `sb_nav_1` |  | `actionButton` | `12,104,158x36` | — |
| `sb_nav_2` |  | `actionButton` | `12,146,158x36` | — |
| `sb_nav_3` |  | `actionButton` | `12,188,158x36` | — |
| `sb_nav_4` |  | `actionButton` | `12,230,158x36` | — |
| `sb_nav_5` |  | `actionButton` | `12,272,158x36` | — |
| `sb_nav_6` |  | `actionButton` | `12,314,158x36` | — |

## Key Guardrails

- **Non-additive costs:** Procedure `base_cost` (`$167.55M`), medication `total_cost` (`$165.50M`), and claim `total_billed_amount` (`$163.17M`) are never summed together.
- **Outliers:** 77 medication records `>$100k` account for `$126.92M` (`76.7%`) of total medication spend; `Median Medication Cost` is displayed alongside total spend.
- **Conditions:** `Top 10 Clinical Disorders` filters strictly to `is_clinical_disorder = true` (`16,227` / `40,636` = `39.9%`).
- **Desktop Runtime Status:** `PENDING MANUAL VERIFICATION` (reopen & Refresh in Desktop, test `Ctrl+Click` across all 6 sidebar buttons, and save `Ctrl+S`).
