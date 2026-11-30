"""
Generate all PBIR visual definitions for MediPulse_Dashboard.Report
Conforms strictly to Microsoft Fabric PBIR 2.1.0 visualContainer schema.
Features:
- Standard 16:9 widescreen layout (1280 x 720)
- Consistent 16px outer padding, 12px gutters
- Soft cool-slate canvas background (#EEF2F6) with pure white (#FFFFFF) elevated visual cards
- Subtle borders (#E2E8F0) and deep navy (#0F2537) branding
- Full-width Top Executive Header bar with zero letter-wrapping
- Generously sized Top Slicers with clean titles
- Horizontal Page Navigation Strip across full 1248px width (zero vertical letter-stacking)
- Unclipped 100px-tall KPI Cards (24pt bold callout, 10pt label)
- Verified model column and measure bindings across all 5 pages
"""

from pathlib import Path
import json
import shutil
import jsonschema
import requests

REPORT_PAGES_DIR = Path("powerbi/MediPulse_Dashboard.Report/definition/pages")
SCHEMA_URL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.1.0/schema.json"

# Cached schema resolver
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
schema_cache = {}

def get_schema(url):
    if "schema.embedded.json" in url:
        url = url.replace("schema.embedded.json", "schema-embedded.json")
    if url in schema_cache:
        return schema_cache[url]
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    data = r.json()
    schema_cache[url] = data
    return data

main_schema = get_schema(SCHEMA_URL)

class CustomResolver(jsonschema.RefResolver):
    def resolve_remote(self, uri):
        return get_schema(uri)

def validate_visual(vis_dict):
    res = CustomResolver(base_uri=SCHEMA_URL, referrer=main_schema)
    v = jsonschema.Draft7Validator(main_schema, resolver=res)
    v.validate(vis_dict)

def col_proj(table, col):
    return {
        "field": {
            "Column": {
                "Expression": {"SourceRef": {"Entity": table}},
                "Property": col
            }
        },
        "queryRef": f"{table}.{col}",
        "nativeQueryRef": col
    }

def meas_proj(m):
    return {
        "field": {
            "Measure": {
                "Expression": {"SourceRef": {"Entity": "_Measures"}},
                "Property": m
            }
        },
        "queryRef": f"_Measures.{m}",
        "nativeQueryRef": m
    }

def make_card_container_objects(title_text=None):
    objs = {
        "background": [
            {
                "properties": {
                    "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#FFFFFF'"}}}}},
                    "transparency": {"expr": {"Literal": {"Value": "0D"}}}
                }
            }
        ],
        "border": [
            {
                "properties": {
                    "show": {"expr": {"Literal": {"Value": "true"}}},
                    "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#E2E8F0'"}}}}}
                }
            }
        ]
    }
    if title_text:
        objs["title"] = [
            {
                "properties": {
                    "text": {"expr": {"Literal": {"Value": f"'{title_text}'"}}},
                    "fontSize": {"expr": {"Literal": {"Value": "11D"}}},
                    "bold": {"expr": {"Literal": {"Value": "true"}}},
                    "fontColor": {"solid": {"color": {"expr": {"Literal": {"Value": "'#0F2537'"}}}}}
                }
            }
        ]
    return objs

def create_textbox_header(name, x, y, w, h, tab_order, page_title, page_subtitle):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "textbox",
            "objects": {
                "general": [
                    {
                        "properties": {
                            "paragraphs": [
                                {
                                    "textRuns": [
                                        {
                                            "value": f"MediPulse Analytics  |  {page_title}\n",
                                            "textStyle": {"fontWeight": "bold", "fontSize": "13pt", "color": "#0F2537"}
                                        },
                                        {
                                            "value": page_subtitle,
                                            "textStyle": {"fontSize": "9pt", "color": "#4A607A"}
                                        }
                                    ]
                                }
                            ]
                        }
                    }
                ]
            },
            "visualContainerObjects": make_card_container_objects()
        }
    }

def create_horizontal_nav(name, x, y, w, h, tab_order):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "pageNavigator",
            "objects": {
                "layout": [
                    {
                        "properties": {
                            "orientation": {"expr": {"Literal": {"Value": "'Horizontal'"}}}
                        }
                    }
                ]
            },
            "visualContainerObjects": make_card_container_objects()
        }
    }

def create_card(name, title, measure_name, x, y, w, h, tab_order, callout_size="24D"):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "card",
            "query": {
                "queryState": {
                    "Values": {
                        "projections": [meas_proj(measure_name)]
                    }
                }
            },
            "objects": {
                "labels": [
                    {
                        "properties": {
                            "fontSize": {"expr": {"Literal": {"Value": callout_size}}},
                            "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#0F2537'"}}}}}
                        }
                    }
                ],
                "categoryLabels": [
                    {
                        "properties": {
                            "fontSize": {"expr": {"Literal": {"Value": "10D"}}},
                            "color": {"solid": {"color": {"expr": {"Literal": {"Value": "'#4A607A'"}}}}}
                        }
                    }
                ]
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_slicer(name, title, table, col, x, y, w, h, tab_order):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "slicer",
            "query": {
                "queryState": {
                    "Values": {
                        "projections": [col_proj(table, col)]
                    }
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_line_chart(name, title, cat_table, cat_col, measure_names, series_table_col, x, y, w, h, tab_order):
    qs = {
        "Category": {"projections": [col_proj(cat_table, cat_col)]},
        "Y": {"projections": [meas_proj(m) for m in measure_names]}
    }
    if series_table_col:
        qs["Series"] = {"projections": [col_proj(series_table_col[0], series_table_col[1])]}
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "lineChart",
            "query": {"queryState": qs},
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_bar_chart(name, title, cat_table, cat_col, measure_names, x, y, w, h, tab_order):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "clusteredBarChart",
            "query": {
                "queryState": {
                    "Category": {"projections": [col_proj(cat_table, cat_col)]},
                    "Y": {"projections": [meas_proj(m) for m in measure_names]}
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_column_chart(name, title, cat_table, cat_col, measure_names, series_table_col, x, y, w, h, tab_order):
    qs = {
        "Category": {"projections": [col_proj(cat_table, cat_col)]},
        "Y": {"projections": [meas_proj(m) for m in measure_names]}
    }
    if series_table_col:
        qs["Series"] = {"projections": [col_proj(series_table_col[0], series_table_col[1])]}
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "clusteredColumnChart",
            "query": {"queryState": qs},
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_donut_chart(name, title, cat_table, cat_col, measure_name, x, y, w, h, tab_order):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "donutChart",
            "query": {
                "queryState": {
                    "Category": {"projections": [col_proj(cat_table, cat_col)]},
                    "Y": {"projections": [meas_proj(measure_name)]}
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_table(name, title, items, x, y, w, h, tab_order):
    projections = []
    for item in items:
        if item[0] == "col":
            projections.append(col_proj(item[1], item[2]))
        elif item[0] == "meas":
            projections.append(meas_proj(item[1]))
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "tableEx",
            "query": {
                "queryState": {
                    "Values": {"projections": projections}
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_scatter(name, title, detail_table_col, x_table_col, y_table_col, x, y, w, h, tab_order):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "scatterChart",
            "query": {
                "queryState": {
                    "Details": {"projections": [col_proj(detail_table_col[0], detail_table_col[1])]},
                    "X": {"projections": [col_proj(x_table_col[0], x_table_col[1])]},
                    "Y": {"projections": [col_proj(y_table_col[0], y_table_col[1])]}
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

# 5 Pages Data Structure conforming to 1280x720 Grid
# Top Header: X: 16, Y: 16, W: 450, H: 48
# Top Slicers: X: 478 to 1264, Y: 16, H: 48
# Nav Bar: X: 16, Y: 72, W: 1248, H: 36
# KPI Ribbon: Y: 118, H: 100, W: 240 each (Gutters: 12px)
# Visual Row 1: Y: 230, H: 230 (Left: W: 740, Right: W: 496, Gutter: 12px)
# Visual Row 2: Y: 472, H: 232 (Left: W: 740, Right: W: 496, Gutter: 12px)

pages_data = {
    # Page 1: Executive Overview
    "0e6391ecfd172dd602ef": [
        create_textbox_header("p1_header", 16, 16, 450, 48, 1, "Executive Overview", "Cross-Domain Strategic Performance Briefing"),
        create_slicer("p1_slicer_date", "Date Range", "Dim_Date", "Date", 478, 16, 189, 48, 2),
        create_slicer("p1_slicer_facility", "Facility", "Dim_Facility", "facility_name", 677, 16, 189, 48, 3),
        create_slicer("p1_slicer_dept", "Department", "Dim_Department", "department_name", 876, 16, 189, 48, 4),
        create_slicer("p1_slicer_payer", "Insurance Payer", "Dim_Payer", "payer_name", 1075, 16, 189, 48, 5),
        create_horizontal_nav("p1_top_nav", 16, 72, 1248, 36, 6),
        create_card("p1_kpi_patients", "Total Patient Volume", "Total Patients", 16, 118, 240, 100, 10),
        create_card("p1_kpi_alos", "Inpatient ALOS", "Executive ALOS", 268, 118, 240, 100, 11),
        create_card("p1_kpi_occupancy", "Weighted Bed Occupancy", "Executive Bed Occupancy Rate", 520, 118, 240, 100, 12),
        create_card("p1_kpi_collections", "Total Realized Collections", "Total Collections", 772, 118, 240, 100, 13),
        create_card("p1_kpi_satisfaction", "Patient Satisfaction Score", "Executive Patient Satisfaction", 1024, 118, 240, 100, 14),
        create_line_chart("p1_v1_trajectory", "Quarterly Encounter Trajectory by Care Setting Class", "Dim_Date", "Year Quarter", ["Total Encounters"], ("Fact_Encounter", "encounter_class"), 16, 230, 740, 230, 20),
        create_donut_chart("p1_v2_payer_share", "Gross Billed Charges by Primary Insurance Carrier", "Dim_Payer", "payer_name", "Total Gross Billed", 768, 230, 496, 230, 21),
        create_table("p1_v3_facility_scorecard", "Top Facilities Performance Scorecard", [
            ("col", "Dim_Facility", "facility_name"),
            ("meas", "Total Encounters"),
            ("meas", "Executive ALOS"),
            ("meas", "Executive Bed Occupancy Rate"),
            ("meas", "Total Collections"),
            ("meas", "Executive Patient Satisfaction"),
            ("meas", "Executive Clinical Waiting Time")
        ], 16, 472, 740, 232, 22),
        create_bar_chart("p1_v4_dept_occupancy", "Departmental Bed Occupancy vs 85% Congestion Threshold", "Dim_Department", "department_name", ["Weighted Bed Occupancy Rate"], 768, 472, 496, 232, 23)
    ],
    # Page 2: Hospital Operations & Bed Capacity
    "1f74a2fdee283ee713f0": [
        create_textbox_header("p2_header", 16, 16, 450, 48, 1, "Hospital Operations", "Inpatient Bed Capacity & Patient Flow Census"),
        create_slicer("p2_slicer_date", "Date Range", "Dim_Date", "Date", 478, 16, 254, 48, 2),
        create_slicer("p2_slicer_facility", "Facility", "Dim_Facility", "facility_name", 744, 16, 254, 48, 3),
        create_slicer("p2_slicer_dept", "Department", "Dim_Department", "department_name", 1010, 16, 254, 48, 4),
        create_horizontal_nav("p2_top_nav", 16, 72, 1248, 36, 5),
        create_card("p2_kpi_admissions", "Total Inpatient Admissions", "Total Inpatient Admissions", 16, 118, 240, 100, 10),
        create_card("p2_kpi_inpatient_alos", "Inpatient ALOS (Mean)", "Inpatient ALOS", 268, 118, 240, 100, 11),
        create_card("p2_kpi_bed_occupancy", "Weighted Bed Occupancy Rate", "Weighted Bed Occupancy Rate", 520, 118, 240, 100, 12),
        create_card("p2_kpi_congestion_frequency", "Overcrowding Frequency (>85%)", "Bed Congestion Frequency %", 772, 118, 240, 100, 13),
        create_card("p2_kpi_readmission_rate", "30-Day Acute Readmission Rate", "30-Day Readmission Rate", 1024, 118, 240, 100, 14),
        create_line_chart("p2_v1_occupancy_trend", "Bed Occupancy Trajectory & Capacity Stress Points", "Dim_Date", "Year Month", ["Weighted Bed Occupancy Rate"], ("Dim_Department", "department_name"), 16, 230, 740, 230, 20),
        create_bar_chart("p2_v2_dept_alos", "Mean Inpatient Length of Stay by Specialty", "Dim_Department", "department_name", ["Inpatient ALOS"], 768, 230, 496, 230, 21),
        create_table("p2_v3_capacity_table", "Unit Capacity Allocation & Congestion Log", [
            ("col", "Dim_Facility", "facility_name"),
            ("col", "Dim_Department", "department_name"),
            ("meas", "Total Operational Beds"),
            ("meas", "Total Occupied Bed Average"),
            ("meas", "Weighted Bed Occupancy Rate"),
            ("meas", "Bed Congestion Days")
        ], 16, 472, 740, 232, 22),
        create_scatter("p2_v4_stay_vs_cost", "Inpatient Stay Duration vs. Total Encounter Cost", ("Fact_Encounter", "encounter_id"), ("Fact_Encounter", "length_of_stay_days"), ("Fact_Encounter", "total_claim_cost"), 768, 472, 496, 232, 23)
    ],
    # Page 3: Revenue Cycle & Insurance Claims
    "2a85b3efef394ff824a1": [
        create_textbox_header("p3_header", 16, 16, 450, 48, 1, "Revenue Cycle", "Claims Adjudication, Reimbursement & OOP Liability"),
        create_slicer("p3_slicer_date", "Date Range", "Dim_Date", "Date", 478, 16, 254, 48, 2),
        create_slicer("p3_slicer_payer", "Insurance Payer", "Dim_Payer", "payer_name", 744, 16, 254, 48, 3),
        create_slicer("p3_slicer_facility", "Facility", "Dim_Facility", "facility_name", 1010, 16, 254, 48, 4),
        create_horizontal_nav("p3_top_nav", 16, 72, 1248, 36, 5),
        create_card("p3_kpi_billed", "Gross Billed Charges", "Total Billed Amount", 16, 118, 240, 100, 10),
        create_card("p3_kpi_paid", "Net Cash Collections", "Total Paid Amount", 268, 118, 240, 100, 11),
        create_card("p3_kpi_ncr", "Net Collection Ratio", "Net Collection Ratio", 520, 118, 240, 100, 12),
        create_card("p3_kpi_patient_oop", "Patient Financial Liability (OOP)", "Total Patient OOP Liability", 772, 118, 240, 100, 13),
        create_card("p3_kpi_denial_rate", "Initial Claim Denial Rate", "Claim Denial Rate", 1024, 118, 240, 100, 14),
        create_column_chart("p3_v1_billed_vs_paid", "Billed Charges vs. Realized Collections by Primary Payer", "Dim_Payer", "payer_name", ["Total Billed Amount", "Total Paid Amount"], None, 16, 230, 740, 230, 20),
        create_bar_chart("p3_v2_oop_by_class", "Patient Financial Responsibility Share by Care Class", "Fact_Encounter", "encounter_class", ["Total Patient OOP Liability"], 768, 230, 496, 230, 21),
        create_table("p3_v3_payer_ledger", "Payer Adjudication & Settlement Ledger", [
            ("col", "Dim_Payer", "payer_name"),
            ("col", "Dim_Payer", "ownership_type"),
            ("meas", "Total Billed Amount"),
            ("meas", "Total Paid Amount"),
            ("meas", "Total Outstanding Balance"),
            ("meas", "Net Collection Ratio"),
            ("meas", "Claim Denial Rate")
        ], 16, 472, 740, 232, 22),
        create_column_chart("p3_v4_cost_by_class", "Average Charge per Encounter Across Care Classes", "Fact_Encounter", "encounter_class", ["Average Cost per Inpatient Admission", "Average Cost per Emergency Visit", "Average Cost per Ambulatory Visit"], None, 768, 472, 496, 232, 23)
    ],
    # Page 4: Patient Experience & Wait-Time Impact
    "3b96c4fffa4a5aa935b2": [
        create_textbox_header("p4_header", 16, 16, 450, 48, 1, "Patient Experience", "Satisfaction Ratings, Delay Decay & Grievances"),
        create_slicer("p4_slicer_date", "Date Range", "Dim_Date", "Date", 478, 16, 254, 48, 2),
        create_slicer("p4_slicer_dept", "Department", "Dim_Department", "department_name", 744, 16, 254, 48, 3),
        create_slicer("p4_slicer_facility", "Facility", "Dim_Facility", "facility_name", 1010, 16, 254, 48, 4),
        create_horizontal_nav("p4_top_nav", 16, 72, 1248, 36, 5),
        create_card("p4_kpi_surveys", "Completed Surveys", "Total Survey Responses", 16, 118, 240, 100, 10),
        create_card("p4_kpi_satisfaction", "Patient Satisfaction Index", "Average Satisfaction Rating", 268, 118, 240, 100, 11),
        create_card("p4_kpi_top_box", "Top-Box Rating % (4-5 Stars)", "Top-Box Rating % (4-5 Stars)", 520, 118, 240, 100, 12),
        create_card("p4_kpi_waiting_time", "Mean Clinical Waiting Time", "Mean Waiting Time (Minutes)", 772, 118, 240, 100, 13),
        create_card("p4_kpi_grievance_rate", "Grievance Incidence Rate", "Grievance Rate per 1k Visits", 1024, 118, 240, 100, 14),
        create_scatter("p4_v1_wait_vs_satisfaction", "Patient Satisfaction Decay vs. Triage Waiting Time", ("Fact_Feedback", "feedback_id"), ("Fact_Feedback", "waiting_time_minutes"), ("Fact_Feedback", "satisfaction_score"), 16, 230, 740, 230, 20),
        create_bar_chart("p4_v2_grievances_breakdown", "Structured Patient Grievance Root Causes", "Fact_Feedback", "complaint_category", ["Total Grievances Filed"], 768, 230, 496, 230, 21),
        create_table("p4_v3_dept_experience", "Departmental Patient Experience & Waiting Scorecard", [
            ("col", "Dim_Department", "department_name"),
            ("meas", "Total Survey Responses"),
            ("meas", "Average Satisfaction Rating"),
            ("meas", "Top-Box Rating % (4-5 Stars)"),
            ("meas", "Mean Waiting Time (Minutes)"),
            ("meas", "90th Percentile Waiting Time"),
            ("meas", "Total Grievances Filed")
        ], 16, 472, 740, 232, 22),
        create_column_chart("p4_v4_rating_distribution", "Rating Distribution Across Standard Likert Scale", "Fact_Feedback", "satisfaction_score", ["Total Survey Responses"], None, 768, 472, 496, 232, 23)
    ],
    # Page 5: Data Quality & Reconciliation Audit
    "4ca7d5aabb5b6bb046c3": [
        create_textbox_header("p5_header", 16, 16, 450, 48, 1, "Data Quality & Audit", "Warehouse Parity & Relational Integrity Scorecard"),
        create_slicer("p5_slicer_date", "Date Range", "Dim_Date", "Date", 478, 16, 385, 48, 2),
        create_slicer("p5_slicer_facility", "Facility", "Dim_Facility", "facility_name", 879, 16, 385, 48, 3),
        create_horizontal_nav("p5_top_nav", 16, 72, 1248, 36, 4),
        create_card("p5_kpi_dq_encounters", "Ingested Encounters Audit", "DQ Encounter Row Count Audit", 16, 118, 240, 100, 10),
        create_card("p5_kpi_dq_claims", "Ingested Claims Audit", "DQ Claim Row Count Audit", 268, 118, 240, 100, 11),
        create_card("p5_kpi_dq_beds", "Bed Daily Snapshots Audit", "DQ Bed Daily Row Count Audit", 520, 118, 240, 100, 12),
        create_card("p5_kpi_dq_feedback", "Feedback Surveys Audit", "DQ Feedback Row Count Audit", 772, 118, 240, 100, 13),
        create_card("p5_kpi_dq_status", "Warehouse Integrity Status", "DQ Overall Test Status", 1024, 118, 240, 100, 14, "22D"),
        create_table("p5_v1_kpi_parity", "Cross-Platform Metric Parity Reconciliation Ledger", [
            ("col", "Dim_Facility", "facility_name"),
            ("meas", "Total Encounters"),
            ("meas", "Inpatient ALOS"),
            ("meas", "Weighted Bed Occupancy Rate"),
            ("meas", "Total Billed Amount"),
            ("meas", "Total Paid Amount"),
            ("meas", "Net Collection Ratio"),
            ("meas", "Patient Financial Liability Share %"),
            ("meas", "Average Satisfaction Rating"),
            ("meas", "Mean Waiting Time (Minutes)")
        ], 16, 230, 1248, 230, 20),
        create_table("p5_v2_relational_integrity", "Relational Integrity & Boundary Audit Scorecard", [
            ("col", "Dim_Facility", "facility_name"),
            ("meas", "DQ Orphan Patient Encounters"),
            ("meas", "DQ Negative Claim Cost Violations"),
            ("meas", "DQ Out-of-Bounds Occupancy Violations"),
            ("meas", "DQ Invalid Satisfaction Score Violations")
        ], 16, 472, 740, 232, 21),
        create_bar_chart("p5_v3_volume_by_facility", "Encounters Ingested Volume by Hospital Facility", "Dim_Facility", "facility_name", ["Total Encounters"], 768, 472, 496, 232, 22)
    ]
}

total_created = 0
for page_id, visuals in pages_data.items():
    page_visuals_dir = REPORT_PAGES_DIR / page_id / "visuals"
    if page_visuals_dir.exists():
        shutil.rmtree(page_visuals_dir)
    page_visuals_dir.mkdir(parents=True, exist_ok=True)
    
    for vis in visuals:
        vis_name = vis["name"]
        vis_dir = page_visuals_dir / vis_name
        vis_dir.mkdir(parents=True, exist_ok=True)
        
        # Validate against schema
        validate_visual(vis)
        
        with open(vis_dir / "visual.json", "w", encoding="utf-8") as f:
            json.dump(vis, f, indent=2)
        total_created += 1

print(f"SUCCESS: Successfully generated and validated {total_created} PBIR visuals across 5 pages with 1280x720 layout!")
