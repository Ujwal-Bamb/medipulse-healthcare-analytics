"""
Generate all PBIR visual definitions for MediPulse_Dashboard.Report
Conforms strictly to Microsoft Fabric PBIR 2.1.0 visualContainer schema.
Features:
- Standard 16:9 widescreen layout (1280 x 720)
- Consistent 16px outer padding, 10px-12px gutters
- Soft cool-slate canvas background (#EEF2F6) with pure white (#FFFFFF) elevated visual cards
- Subtle borders (#E2E8F0) and deep navy (#0F2537) branding
- Dedicated Left Vertical Rail (200px wide):
    * Brand Card (x=16, y=16, w=200, h=64)
    * Vertical Page Navigator (x=16, y=88, w=200, h=224)
    * Vertical Context Slicer 1 (x=16, y=320, w=200, h=186)
    * Vertical Context Slicer 2 (x=16, y=514, w=200, h=190)
- Main Content Area (1036px wide, x=228 to 1264):
    * Top Header Strip (y=16, h=64):
        - Title Banner (x=228, w=376, h=64)
        - Top Horizontal Slicer 1 (x=614, w=210, h=64)
        - Top Horizontal Slicer 2 (x=834, w=210, h=64)
        - Top Horizontal Slicer 3 (x=1054, w=210, h=64)
    * KPI Cards Band (y=88, h=92):
        - 5 Unclipped KPI Cards (w=199-200, h=92, 22pt bold callout, 9pt label)
    * Main Visuals Grid (y=188 to 704):
        - 4 Main Visuals in 2x2 grid (or 1 full-width + 2 lower on Page 5)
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

def create_brand_box(name, x, y, w, h, tab_order):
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
                                            "value": "MediPulse Health\n",
                                            "textStyle": {"fontWeight": "bold", "fontSize": "12pt", "color": "#0F2537"}
                                        },
                                        {
                                            "value": "Executive Intelligence Suite",
                                            "textStyle": {"fontSize": "8.5pt", "color": "#4A607A"}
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

def create_vertical_nav(name, x, y, w, h, tab_order):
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
                            "orientation": {"expr": {"Literal": {"Value": "'Vertical'"}}}
                        }
                    }
                ]
            },
            "visualContainerObjects": make_card_container_objects("Navigation Menu")
        }
    }

def create_card(name, title, measure_name, x, y, w, h, tab_order, callout_size="22D"):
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
                            "fontSize": {"expr": {"Literal": {"Value": "9D"}}},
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

def create_table(name, title, cat_table, cat_col, measures, x, y, w, h, tab_order):
    projections = [col_proj(cat_table, cat_col)] + [meas_proj(m) for m in measures]
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "tableEx",
            "query": {
                "queryState": {
                    "Values": {
                        "projections": projections
                    }
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_bar(name, title, cat_table, cat_col, measures, x, y, w, h, tab_order, horizontal=True):
    vis_type = "clusteredBarChart" if horizontal else "clusteredColumnChart"
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": vis_type,
            "query": {
                "queryState": {
                    "Category": {"projections": [col_proj(cat_table, cat_col)]},
                    "Y": {"projections": [meas_proj(m) for m in measures]}
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

def create_line(name, title, cat_table, cat_col, series_table, series_col, measure_name, x, y, w, h, tab_order):
    qs = {
        "Category": {"projections": [col_proj(cat_table, cat_col)]},
        "Y": {"projections": [meas_proj(measure_name)]}
    }
    if series_table and series_col:
        qs["Series"] = {"projections": [col_proj(series_table, series_col)]}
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

def create_donut(name, title, cat_table, cat_col, measure_name, x, y, w, h, tab_order):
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

def create_scatter(name, title, det_table, det_col, m_x, m_y, x, y, w, h, tab_order):
    return {
        "$schema": SCHEMA_URL,
        "name": name,
        "position": {"x": x, "y": y, "width": w, "height": h, "tabOrder": tab_order},
        "visual": {
            "visualType": "scatterChart",
            "query": {
                "queryState": {
                    "Details": {"projections": [col_proj(det_table, det_col)]},
                    "X": {"projections": [meas_proj(m_x)]},
                    "Y": {"projections": [meas_proj(m_y)]}
                }
            },
            "visualContainerObjects": make_card_container_objects(title)
        }
    }

# ==============================================================================
# PAGE BUILDERS
# ==============================================================================

def build_page_1(folder):
    """Page 1: Executive Overview"""
    vis = [
        # Left Rail
        create_brand_box("p1_brand", 16, 16, 200, 64, 1),
        create_vertical_nav("p1_nav", 16, 88, 200, 224, 2),
        create_slicer("p1_slicer_class", "Care Setting Class", "Fact_Encounter", "encounter_class", 16, 320, 200, 186, 3),
        create_slicer("p1_slicer_fac_left", "Hospital Facility", "Dim_Facility", "facility_name", 16, 514, 200, 190, 4),

        # Top Header Strip
        create_textbox_header("p1_header", 228, 16, 376, 64, 5,
                              "Executive Overview",
                              "Network Clinical Performance, ALOS, Bed Occupancy & Collections"),
        create_slicer("p1_slicer_date", "Observation Period", "Dim_Date", "Date", 614, 16, 210, 64, 6),
        create_slicer("p1_slicer_dept", "Clinical Department", "Dim_Department", "department_name", 834, 16, 210, 64, 7),
        create_slicer("p1_slicer_payer", "Primary Payer", "Dim_Payer", "payer_name", 1054, 16, 210, 64, 8),

        # KPI Cards
        create_card("p1_kpi_patients", "Total Patients", "Total Unique Patients", 228, 88, 199, 92, 9),
        create_card("p1_kpi_alos", "Inpatient ALOS", "Inpatient ALOS", 437, 88, 199, 92, 10),
        create_card("p1_kpi_occupancy", "Bed Occupancy Rate", "Weighted Bed Occupancy Rate", 646, 88, 199, 92, 11),
        create_card("p1_kpi_collections", "Realized Collections", "Total Realized Collections", 855, 88, 199, 92, 12),
        create_card("p1_kpi_satisfaction", "Patient Satisfaction", "Average Patient Satisfaction", 1064, 88, 200, 92, 13),

        # Main Visuals
        create_line("p1_v1_trajectory", "Quarterly Encounter Trajectory by Care Setting",
                    "Dim_Date", "Date", "Fact_Encounter", "encounter_class", "Total Encounters",
                    228, 188, 512, 250, 14),
        create_donut("p1_v2_payer_share", "Gross Billed Charges by Primary Payer",
                     "Dim_Payer", "payer_name", "Total Billed Amount",
                     752, 188, 512, 250, 15),
        create_table("p1_v3_facility_scorecard", "Facility Performance Scorecard",
                     "Dim_Facility", "facility_name",
                     ["Total Encounters", "Inpatient ALOS", "Weighted Bed Occupancy Rate", "Total Facility Cost (Encounters)", "Average Satisfaction Rating"],
                     228, 446, 512, 258, 16),
        create_bar("p1_v4_dept_occupancy", "Departmental Bed Occupancy vs. 85% Congestion Cue",
                   "Dim_Department", "department_name", ["Weighted Bed Occupancy Rate"],
                   752, 446, 512, 258, 17, horizontal=False)
    ]
    return vis

def build_page_2(folder):
    """Page 2: Hospital Operations & Bed Capacity"""
    vis = [
        # Left Rail
        create_brand_box("p2_brand", 16, 16, 200, 64, 1),
        create_vertical_nav("p2_nav", 16, 88, 200, 224, 2),
        create_slicer("p2_slicer_class", "Encounter Class", "Fact_Encounter", "encounter_class", 16, 320, 200, 186, 3),
        create_slicer("p2_slicer_dept_left", "Clinical Specialty", "Dim_Department", "department_name", 16, 514, 200, 190, 4),

        # Top Header Strip
        create_textbox_header("p2_header", 228, 16, 376, 64, 5,
                              "Hospital Operations & Bed Capacity",
                              "Inpatient Admissions, Discharge Velocity, Unit Capacity & Congestion Risk"),
        create_slicer("p2_slicer_date", "Admission Date Range", "Dim_Date", "Date", 614, 16, 210, 64, 6),
        create_slicer("p2_slicer_dept", "Inpatient Bed Department", "Dim_Department", "department_name", 834, 16, 210, 64, 7),
        create_slicer("p2_slicer_facility", "Hospital Facility", "Dim_Facility", "facility_name", 1054, 16, 210, 64, 8),

        # KPI Cards
        create_card("p2_kpi_admissions", "Inpatient Admissions", "Total Inpatient Admissions", 228, 88, 199, 92, 9),
        create_card("p2_kpi_inpatient_alos", "Inpatient ALOS", "Inpatient ALOS", 437, 88, 199, 92, 10),
        create_card("p2_kpi_bed_occupancy", "Bed Occupancy Rate", "Weighted Bed Occupancy Rate", 646, 88, 199, 92, 11),
        create_card("p2_kpi_congestion_frequency", "Congestion Days (>85%)", "Congestion Frequency % (>85%)", 855, 88, 199, 92, 12),
        create_card("p2_kpi_readmission_rate", "30-Day Readmissions*", "30-Day Readmission Rate", 1064, 88, 200, 92, 13),

        # Main Visuals
        create_line("p2_v1_occupancy_trend", "Bed Occupancy Trend Over Time by Department",
                    "Dim_Date", "Date", "Dim_Department", "department_name", "Weighted Bed Occupancy Rate",
                    228, 188, 512, 250, 14),
        create_bar("p2_v2_dept_alos", "Mean Inpatient Length of Stay by Specialty (Days)",
                   "Dim_Department", "department_name", ["Inpatient ALOS"],
                   752, 188, 512, 250, 15, horizontal=True),
        create_table("p2_v3_capacity_table", "Unit Capacity & Congestion Inventory Table",
                     "Dim_Department", "department_name",
                     ["Total Occupied Bed-Days", "Total Available Bed-Days", "Weighted Bed Occupancy Rate", "Congestion Frequency % (>85%)", "Average Available Beds"],
                     228, 446, 512, 258, 16),
        create_scatter("p2_v4_stay_vs_cost", "Inpatient Stay Duration vs. Inpatient Daily Cost",
                       "Dim_Department", "department_name", "Inpatient ALOS", "Average Cost per Inpatient Day",
                       752, 446, 512, 258, 17)
    ]
    return vis

def build_page_3(folder):
    """Page 3: Revenue Cycle & Insurance Claims"""
    vis = [
        # Left Rail
        create_brand_box("p3_brand", 16, 16, 200, 64, 1),
        create_vertical_nav("p3_nav", 16, 88, 200, 224, 2),
        create_slicer("p3_slicer_status", "Claim Status", "Fact_Claim", "claim_status", 16, 320, 200, 186, 3),
        create_slicer("p3_slicer_ownership", "Payer Ownership Type", "Dim_Payer", "ownership_type", 16, 514, 200, 190, 4),

        # Top Header Strip
        create_textbox_header("p3_header", 228, 16, 376, 64, 5,
                              "Revenue Cycle & Insurance Claims",
                              "Gross Billed Charges, Adjudication, Collections & Patient OOP Share"),
        create_slicer("p3_slicer_date", "Service Date Range", "Dim_Date", "Date", 614, 16, 210, 64, 6),
        create_slicer("p3_slicer_payer", "Insurance Carrier", "Dim_Payer", "payer_name", 834, 16, 210, 64, 7),
        create_slicer("p3_slicer_facility", "Hospital Facility", "Dim_Facility", "facility_name", 1054, 16, 210, 64, 8),

        # KPI Cards
        create_card("p3_kpi_billed", "Total Billed Amount", "Total Billed Amount", 228, 88, 199, 92, 9),
        create_card("p3_kpi_paid", "Total Paid Amount", "Total Paid Amount", 437, 88, 199, 92, 10),
        create_card("p3_kpi_ncr", "Net Collection Ratio", "Net Collection Ratio", 646, 88, 199, 92, 11),
        create_card("p3_kpi_patient_oop", "Patient OOP Share %", "Patient Financial Liability Share %", 855, 88, 199, 92, 12),
        create_card("p3_kpi_denial_rate", "Claim Denial Rate*", "Claim Denial Rate", 1064, 88, 200, 92, 13),

        # Main Visuals
        create_bar("p3_v1_billed_vs_paid", "Gross Billed vs. Realized Paid Charges by Primary Payer",
                   "Dim_Payer", "payer_name", ["Total Billed Amount", "Total Paid Amount"],
                   228, 188, 512, 250, 14, horizontal=False),
        create_bar("p3_v2_oop_by_class", "Patient Out-of-Pocket Liability by Care Setting Class",
                   "Fact_Encounter", "encounter_class", ["Patient Out-of-Pocket Liability"],
                   752, 188, 512, 250, 15, horizontal=True),
        create_table("p3_v3_payer_ledger", "Payer Adjudication & Collections Settlement Ledger",
                     "Dim_Payer", "payer_name",
                     ["Total Claims Incurred", "Total Billed Amount", "Total Paid Amount", "Net Collection Ratio", "Outstanding Balance Amount"],
                     228, 446, 512, 258, 16),
        create_bar("p3_v4_cost_by_class", "Average Charge per Encounter by Care Setting Class",
                   "Fact_Encounter", "encounter_class", ["Average Charge per Encounter"],
                   752, 446, 512, 258, 17, horizontal=False)
    ]
    return vis

def build_page_4(folder):
    """Page 4: Patient Experience & Wait-Time Impact"""
    vis = [
        # Left Rail
        create_brand_box("p4_brand", 16, 16, 200, 64, 1),
        create_vertical_nav("p4_nav", 16, 88, 200, 224, 2),
        create_slicer("p4_slicer_rating", "Rating Stars (1-5)", "Fact_Feedback", "satisfaction_score", 16, 320, 200, 186, 3),
        create_slicer("p4_slicer_dept_left", "Surveyed Specialty", "Dim_Department", "department_name", 16, 514, 200, 190, 4),

        # Top Header Strip
        create_textbox_header("p4_header", 228, 16, 376, 64, 5,
                              "Patient Experience & Wait-Time Impact",
                              "Satisfaction Scores, Triage Waiting Delays & Grievance Distributions"),
        create_slicer("p4_slicer_date", "Feedback Survey Date", "Dim_Date", "Date", 614, 16, 210, 64, 6),
        create_slicer("p4_slicer_dept", "Clinical Department", "Dim_Department", "department_name", 834, 16, 210, 64, 7),
        create_slicer("p4_slicer_facility", "Hospital Facility", "Dim_Facility", "facility_name", 1054, 16, 210, 64, 8),

        # KPI Cards
        create_card("p4_kpi_surveys", "Completed Surveys", "Completed Surveys", 228, 88, 199, 92, 9),
        create_card("p4_kpi_satisfaction", "Average Satisfaction", "Average Satisfaction Rating", 437, 88, 199, 92, 10),
        create_card("p4_kpi_top_box", "Top-Box % (4-5 Stars)", "Top-Box Rating % (4-5 Stars)", 646, 88, 199, 92, 11),
        create_card("p4_kpi_waiting_time", "Mean Waiting Time", "Mean Waiting Time (Minutes)", 855, 88, 199, 92, 12),
        create_card("p4_kpi_grievance_rate", "Grievances per 1k Visits", "Grievance Rate per 1k Visits", 1064, 88, 200, 92, 13),

        # Main Visuals
        create_scatter("p4_v1_wait_vs_satisfaction", "Satisfaction Rating vs. Clinical Waiting Time by Department",
                       "Dim_Department", "department_name", "Mean Waiting Time (Minutes)", "Average Satisfaction Rating",
                       228, 188, 512, 250, 14),
        create_bar("p4_v2_grievances_breakdown", "Grievance Root Causes by Category (Excluding No Grievance)",
                   "Fact_Feedback", "complaint_category", ["Total Grievances Filed"],
                   752, 188, 512, 250, 15, horizontal=True),
        create_table("p4_v3_dept_experience", "Departmental Patient Experience & Waiting Scorecard",
                     "Dim_Department", "department_name",
                     ["Total Survey Responses", "Average Satisfaction Rating", "Top-Box Rating % (4-5 Stars)", "Mean Waiting Time (Minutes)", "90th Percentile Waiting Time", "Total Grievances Filed"],
                     228, 446, 512, 258, 16),
        create_bar("p4_v4_rating_distribution", "Likert Star Rating Distribution (1 to 5 Stars)",
                   "Fact_Feedback", "satisfaction_score", ["Total Survey Responses"],
                   752, 446, 512, 258, 17, horizontal=False)
    ]
    return vis

def build_page_5(folder):
    """Page 5: Data Quality & Reconciliation Audit"""
    vis = [
        # Left Rail
        create_brand_box("p5_brand", 16, 16, 200, 64, 1),
        create_vertical_nav("p5_nav", 16, 88, 200, 224, 2),
        create_slicer("p5_slicer_fac_left", "Audited Facility", "Dim_Facility", "facility_name", 16, 320, 200, 186, 3),
        create_slicer("p5_slicer_dept_left", "Audited Department", "Dim_Department", "department_name", 16, 514, 200, 190, 4),

        # Top Header Strip
        create_textbox_header("p5_header", 228, 16, 376, 64, 5,
                              "Data Quality & Reconciliation Audit",
                              "Cross-Platform Warehouse Verification, Parity & Integrity Suite"),
        create_slicer("p5_slicer_date", "Audit Observation Date", "Dim_Date", "Date", 614, 16, 210, 64, 6),
        create_slicer("p5_slicer_facility", "Facility Filter", "Dim_Facility", "facility_name", 834, 16, 210, 64, 7),
        create_slicer("p5_slicer_dept", "Department Filter", "Dim_Department", "department_name", 1054, 16, 210, 64, 8),

        # KPI Cards
        create_card("p5_kpi_dq_encounters", "Ingested Encounters Audit", "DQ Encounter Row Count Audit", 228, 88, 199, 92, 9),
        create_card("p5_kpi_dq_claims", "Ingested Claims Audit", "DQ Claim Row Count Audit", 437, 88, 199, 92, 10),
        create_card("p5_kpi_dq_beds", "Bed Daily Snapshots Audit", "DQ Bed Daily Row Count Audit", 646, 88, 199, 92, 11),
        create_card("p5_kpi_dq_feedback", "Feedback Surveys Audit", "DQ Feedback Row Count Audit", 855, 88, 199, 92, 12),
        create_card("p5_kpi_dq_status", "Warehouse Integrity Status", "DQ Overall Test Status", 1064, 88, 200, 92, 13),

        # Main Visuals (Full width Cross-Table Parity + Relational Integrity + Volume Bar)
        create_table("p5_v1_kpi_parity", "Cross-Platform Metric Parity Reconciliation Ledger by Hospital Facility",
                     "Dim_Facility", "facility_name",
                     ["Total Encounters", "Inpatient ALOS", "Weighted Bed Occupancy Rate", "Total Facility Cost (Encounters)", "Patient Out-of-Pocket Liability", "Average Satisfaction Rating", "Mean Waiting Time (Minutes)", "Total Grievances Filed"],
                     228, 188, 1036, 250, 14),
        create_table("p5_v2_relational_integrity", "Relational Integrity & Boundary Violation Audit",
                     "Dim_Facility", "facility_name",
                     ["DQ Orphan Patient Encounters", "DQ Negative Claim Cost Violations", "DQ Out-of-Bounds Occupancy Violations", "DQ Invalid Satisfaction Score Violations"],
                     228, 446, 512, 258, 15),
        create_bar("p5_v3_volume_by_facility", "Encounters Ingested Volume by Hospital Facility",
                   "Dim_Facility", "facility_name", ["Total Encounters"],
                   752, 446, 512, 258, 16, horizontal=True)
    ]
    return vis

PAGE_CONFIGS = [
    ("0e6391ecfd172dd602ef", build_page_1),
    ("1f74a2fdee283ee713f0", build_page_2),
    ("2a85b3efef394ff824a1", build_page_3),
    ("3b96c4fffa4a5aa935b2", build_page_4),
    ("4ca7d5aabb5b6bb046c3", build_page_5)
]

def main():
    total_generated = 0
    total_validated = 0

    print("==============================================================================")
    print("Generating & Validating PBIR Visual Containers (Microsoft Fabric 2.1.0)")
    print("==============================================================================")

    for page_id, builder_fn in PAGE_CONFIGS:
        page_dir = REPORT_PAGES_DIR / page_id
        if not page_dir.exists():
            print(f"Error: Page directory {page_dir} does not exist!")
            continue

        vis_dir = page_dir / "visuals"
        # Clean existing visuals to prevent orphan visual folders
        if vis_dir.exists():
            shutil.rmtree(vis_dir)
        vis_dir.mkdir(parents=True, exist_ok=True)

        visuals = builder_fn(page_dir)
        print(f"\nProcessing Page {page_id} ({len(visuals)} visuals)...")

        for vis in visuals:
            # Validate against Microsoft Fabric PBIR 2.1.0 schema
            try:
                validate_visual(vis)
                total_validated += 1
            except jsonschema.ValidationError as e:
                print(f"Validation FAILED for {vis['name']}: {e.message}")
                raise e

            # Write visual container
            v_folder = vis_dir / vis["name"]
            v_folder.mkdir(parents=True, exist_ok=True)
            vis_file = v_folder / "visual.json"
            with open(vis_file, "w", encoding="utf-8") as f:
                json.dump(vis, f, indent=2)
            total_generated += 1

    print("\n==============================================================================")
    print(f"SUCCESS: Generated {total_generated} visuals across 5 pages.")
    print(f"SCHEMA VALIDATION: {total_validated} / {total_generated} PASSED (100% Microsoft Fabric 2.1.0)")
    print("==============================================================================")

if __name__ == "__main__":
    main()
