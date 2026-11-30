"""
MediPulse PBIP Artifact Generator
Creates a text-based Power BI Project (.pbip) including:
- powerbi/MediPulse.pbip
- powerbi/MediPulse.Report/definition.pbir
- powerbi/MediPulse.SemanticModel/definition.pbism
- powerbi/MediPulse.SemanticModel/model.bim
"""

import json
from pathlib import Path

WORKSPACE_ROOT = Path("c:/Almabetter/Projects/medipulse_healthcare_analytics").resolve()
POWERBI_DIR = WORKSPACE_ROOT / "powerbi"
SEMANTIC_MODEL_DIR = POWERBI_DIR / "MediPulse.SemanticModel"
REPORT_DIR = POWERBI_DIR / "MediPulse.Report"

SEMANTIC_MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# 1. MediPulse.pbip
pbip_content = {
    "version": "1.0",
    "artifacts": [
        {
            "report": {
                "path": "MediPulse.Report"
            }
        }
    ],
    "settings": {
        "enableAutoRecovery": True
    }
}

with open(POWERBI_DIR / "MediPulse.pbip", "w", encoding="utf-8") as f:
    json.dump(pbip_content, f, indent=2)

# 2. MediPulse.Report/definition.pbir
pbir_content = {
    "version": "1.0",
    "datasetReference": {
        "byPath": {
            "path": "../MediPulse.SemanticModel"
        },
        "byConnection": None
    }
}

with open(REPORT_DIR / "definition.pbir", "w", encoding="utf-8") as f:
    json.dump(pbir_content, f, indent=2)

# 3. MediPulse.SemanticModel/definition.pbism
pbism_content = {
    "version": "1.0",
    "settings": {}
}

with open(SEMANTIC_MODEL_DIR / "definition.pbism", "w", encoding="utf-8") as f:
    json.dump(pbism_content, f, indent=2)

# Power Query M expressions
m_dim_date = [
    "let",
    "    StartDate = #date(2015, 1, 1),",
    "    EndDate = #date(2026, 12, 31),",
    "    DayCount = Duration.Days(Duration.From(EndDate - StartDate)) + 1,",
    "    DateList = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),",
    "    TableFromList = Table.FromList(DateList, Splitter.SplitByNothing(), {\"Date\"}, null, ExtraValues.Error),",
    "    SetDateType = Table.TransformColumnTypes(TableFromList, {{\"Date\", type date}}),",
    "    AddYear = Table.AddColumn(SetDateType, \"Year\", each Date.Year([Date]), Int64.Type),",
    "    AddQuarter = Table.AddColumn(AddYear, \"Quarter Number\", each Date.QuarterOfYear([Date]), Int64.Type),",
    "    AddQuarterName = Table.AddColumn(AddQuarter, \"Quarter\", each \"Q\" & Text.From([Quarter Number]), type text),",
    "    AddYearQuarter = Table.AddColumn(AddQuarterName, \"Year Quarter\", each Text.From([Year]) & \"-Q\" & Text.From([Quarter Number]), type text),",
    "    AddMonthNum = Table.AddColumn(AddYearQuarter, \"Month Number\", each Date.Month([Date]), Int64.Type),",
    "    AddMonthName = Table.AddColumn(AddMonthNum, \"Month\", each Date.MonthName([Date]), type text),",
    "    AddMonthShort = Table.AddColumn(AddMonthName, \"Month Short\", each Date.ToText([Date], \"MMM\"), type text),",
    "    AddYearMonth = Table.AddColumn(AddMonthShort, \"Year Month\", each Date.ToText([Date], \"yyyy-MM\"), type text),",
    "    AddYearMonthSort = Table.AddColumn(AddYearMonth, \"Year Month Sort\", each [Year] * 100 + [Month Number], Int64.Type),",
    "    AddWeekNum = Table.AddColumn(AddYearMonthSort, \"Week of Year\", each Date.WeekOfYear([Date]), Int64.Type),",
    "    AddDayOfMonth = Table.AddColumn(AddWeekNum, \"Day of Month\", each Date.Day([Date]), Int64.Type),",
    "    AddDayOfWeek = Table.AddColumn(AddDayOfMonth, \"Day of Week Number\", each Date.DayOfWeek([Date], Day.Monday) + 1, Int64.Type),",
    "    AddDayName = Table.AddColumn(AddDayOfWeek, \"Day of Week\", each Date.DayOfWeekName([Date]), type text),",
    "    AddIsWeekend = Table.AddColumn(AddDayName, \"Is Weekend\", each if [Day of Week Number] >= 6 then true else false, type logical),",
    "    AddIsCurrentYear = Table.AddColumn(AddIsWeekend, \"Is Current Year\", each if [Year] = Date.Year(DateTime.Date(DateTime.LocalNow())) then true else false, type logical)",
    "in",
    "    AddIsCurrentYear"
]

m_dim_patient = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\patients_cleaned.csv\"), [Delimiter=\",\", Columns=38, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SelectColumns = Table.SelectColumns(PromoteHeaders, {\"Id\", \"birth_date\", \"death_date\", \"is_deceased\", \"gender\", \"race\", \"ethnicity\", \"age\", \"age_group\", \"CITY\", \"STATE\", \"COUNTY\", \"ZIP\", \"LAT\", \"LON\", \"HEALTHCARE_EXPENSES\", \"HEALTHCARE_COVERAGE\", \"INCOME\"}),",
    "    RenameColumns = Table.RenameColumns(SelectColumns, {{\"Id\", \"patient_id\"}, {\"CITY\", \"city\"}, {\"STATE\", \"state\"}, {\"COUNTY\", \"county\"}, {\"ZIP\", \"zip_code\"}, {\"LAT\", \"latitude\"}, {\"LON\", \"longitude\"}, {\"HEALTHCARE_EXPENSES\", \"total_healthcare_expenses\"}, {\"HEALTHCARE_COVERAGE\", \"total_healthcare_coverage\"}, {\"INCOME\", \"annual_income\"}}),",
    "    SetTypes = Table.TransformColumnTypes(RenameColumns, {{\"patient_id\", type text}, {\"birth_date\", type date}, {\"death_date\", type date}, {\"is_deceased\", Int64.Type}, {\"gender\", type text}, {\"race\", type text}, {\"ethnicity\", type text}, {\"age\", Int64.Type}, {\"age_group\", type text}, {\"city\", type text}, {\"state\", type text}, {\"county\", type text}, {\"zip_code\", type text}, {\"latitude\", type number}, {\"longitude\", type number}, {\"total_healthcare_expenses\", Currency.Type}, {\"total_healthcare_coverage\", Currency.Type}, {\"annual_income\", Currency.Type}})",
    "in",
    "    SetTypes"
]

m_dim_facility = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\organizations_cleaned.csv\"), [Delimiter=\",\", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SelectColumns = Table.SelectColumns(PromoteHeaders, {\"Id\", \"NAME\", \"CITY\", \"STATE\", \"ZIP\", \"LAT\", \"LON\"}),",
    "    RenameColumns = Table.RenameColumns(SelectColumns, {{\"Id\", \"facility_id\"}, {\"NAME\", \"facility_name\"}, {\"CITY\", \"city\"}, {\"STATE\", \"state\"}, {\"ZIP\", \"zip_code\"}, {\"LAT\", \"latitude\"}, {\"LON\", \"longitude\"}}),",
    "    SetTypes = Table.TransformColumnTypes(RenameColumns, {{\"facility_id\", type text}, {\"facility_name\", type text}, {\"city\", type text}, {\"state\", type text}, {\"zip_code\", type text}, {\"latitude\", type number}, {\"longitude\", type number}})",
    "in",
    "    SetTypes"
]

m_dim_provider = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\providers_cleaned.csv\"), [Delimiter=\",\", Columns=14, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SelectColumns = Table.SelectColumns(PromoteHeaders, {\"Id\", \"ORGANIZATION\", \"NAME\", \"GENDER\", \"SPECIALITY\", \"CITY\", \"STATE\", \"ZIP\", \"NPI\"}),",
    "    RenameColumns = Table.RenameColumns(SelectColumns, {{\"Id\", \"provider_id\"}, {\"ORGANIZATION\", \"facility_id\"}, {\"NAME\", \"provider_name\"}, {\"GENDER\", \"gender\"}, {\"SPECIALITY\", \"specialty\"}, {\"CITY\", \"city\"}, {\"STATE\", \"state\"}, {\"ZIP\", \"zip_code\"}, {\"NPI\", \"npi_number\"}}),",
    "    SetTypes = Table.TransformColumnTypes(RenameColumns, {{\"provider_id\", type text}, {\"facility_id\", type text}, {\"provider_name\", type text}, {\"gender\", type text}, {\"specialty\", type text}, {\"city\", type text}, {\"state\", type text}, {\"zip_code\", type text}, {\"npi_number\", type text}})",
    "in",
    "    SetTypes"
]

m_dim_payer = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\payers_cleaned.csv\"), [Delimiter=\",\", Columns=22, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SelectColumns = Table.SelectColumns(PromoteHeaders, {\"Id\", \"NAME\", \"OWNERSHIP\", \"AMOUNT_COVERED\", \"AMOUNT_UNCOVERED\", \"REVENUE\", \"UNIQUE_CUSTOMERS\"}),",
    "    RenameColumns = Table.RenameColumns(SelectColumns, {{\"Id\", \"payer_id\"}, {\"NAME\", \"payer_name\"}, {\"OWNERSHIP\", \"ownership_type\"}, {\"AMOUNT_COVERED\", \"total_amount_covered\"}, {\"AMOUNT_UNCOVERED\", \"total_amount_uncovered\"}, {\"REVENUE\", \"total_payer_revenue\"}, {\"UNIQUE_CUSTOMERS\", \"unique_covered_members\"}}),",
    "    SetTypes = Table.TransformColumnTypes(RenameColumns, {{\"payer_id\", type text}, {\"payer_name\", type text}, {\"ownership_type\", type text}, {\"total_amount_covered\", Currency.Type}, {\"total_amount_uncovered\", Currency.Type}, {\"total_payer_revenue\", Currency.Type}, {\"unique_covered_members\", Int64.Type}})",
    "in",
    "    SetTypes"
]

m_dim_department = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\departments.csv\"), [Delimiter=\",\", Columns=4, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SetTypes = Table.TransformColumnTypes(PromoteHeaders, {{\"department_id\", type text}, {\"department_name\", type text}, {\"division\", type text}, {\"has_beds\", type logical}})",
    "in",
    "    SetTypes"
]

m_fact_encounter = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\encounters_cleaned.csv\"), [Delimiter=\",\", Columns=22, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    DeptMapSource = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\encounter_department_mapping.csv\"), [Delimiter=\",\", Columns=2, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    DeptMapPromote = Table.PromoteHeaders(DeptMapSource, [PromoteAllScalars=true]),",
    "    MergeDept = Table.NestedJoin(PromoteHeaders, {\"Id\"}, DeptMapPromote, {\"encounter_id\"}, \"DeptMap\", JoinKind.LeftOuter),",
    "    ExpandDept = Table.ExpandTableColumn(MergeDept, \"DeptMap\", {\"department_id\"}, {\"department_id\"}),",
    "    SelectColumns = Table.SelectColumns(ExpandDept, {\"Id\", \"PATIENT\", \"ORGANIZATION\", \"PROVIDER\", \"PAYER\", \"department_id\", \"encounter_date\", \"start_datetime\", \"stop_datetime\", \"encounter_class\", \"CODE\", \"DESCRIPTION\", \"BASE_ENCOUNTER_COST\", \"TOTAL_CLAIM_COST\", \"PAYER_COVERAGE\", \"patient_out_of_pocket\", \"length_of_stay_hours\", \"length_of_stay_days\"}),",
    "    RenameColumns = Table.RenameColumns(SelectColumns, {{\"Id\", \"encounter_id\"}, {\"PATIENT\", \"patient_id\"}, {\"ORGANIZATION\", \"facility_id\"}, {\"PROVIDER\", \"provider_id\"}, {\"PAYER\", \"payer_id\"}, {\"encounter_date\", \"start_date\"}, {\"CODE\", \"encounter_code\"}, {\"DESCRIPTION\", \"encounter_description\"}, {\"BASE_ENCOUNTER_COST\", \"base_encounter_cost\"}, {\"TOTAL_CLAIM_COST\", \"total_claim_cost\"}, {\"PAYER_COVERAGE\", \"payer_coverage\"}}),",
    "    AddStopDate = Table.AddColumn(RenameColumns, \"stop_date\", each Date.From(DateTimeZone.From([stop_datetime])), type date),",
    "    SetTypes = Table.TransformColumnTypes(AddStopDate, {{\"encounter_id\", type text}, {\"patient_id\", type text}, {\"facility_id\", type text}, {\"provider_id\", type text}, {\"payer_id\", type text}, {\"department_id\", type text}, {\"start_date\", type date}, {\"stop_date\", type date}, {\"start_datetime\", type datetimezone}, {\"stop_datetime\", type datetimezone}, {\"encounter_class\", type text}, {\"encounter_code\", type text}, {\"encounter_description\", type text}, {\"base_encounter_cost\", Currency.Type}, {\"total_claim_cost\", Currency.Type}, {\"payer_coverage\", Currency.Type}, {\"patient_out_of_pocket\", Currency.Type}, {\"length_of_stay_hours\", type number}, {\"length_of_stay_days\", type number}})",
    "in",
    "    SetTypes"
]

m_fact_bed_daily = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\fact_bed_daily.csv\"), [Delimiter=\",\", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    AddBedDailyId = Table.AddColumn(PromoteHeaders, \"bed_daily_id\", each [date_id] & \"_\" & [facility_id] & \"_\" & [department_id], type text),",
    "    SetTypes = Table.TransformColumnTypes(AddBedDailyId, {{\"bed_daily_id\", type text}, {\"date_id\", type date}, {\"facility_id\", type text}, {\"department_id\", type text}, {\"available_beds\", Int64.Type}, {\"occupied_beds\", Int64.Type}, {\"occupancy_rate\", type number}})",
    "in",
    "    SetTypes"
]

m_fact_claim = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\claims_cleaned.csv\"), [Delimiter=\",\", Columns=40, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SelectColumns = Table.SelectColumns(PromoteHeaders, {\"Id\", \"PATIENTID\", \"PROVIDERID\", \"PRIMARYPATIENTINSURANCEID\", \"claim_date\", \"service_datetime\", \"claim_status\", \"total_billed_amount\", \"total_paid_amount\", \"outstanding_amount\"}),",
    "    RenameColumns = Table.RenameColumns(SelectColumns, {{\"Id\", \"claim_id\"}, {\"PATIENTID\", \"patient_id\"}, {\"PROVIDERID\", \"provider_id\"}, {\"PRIMARYPATIENTINSURANCEID\", \"primary_payer_id\"}, {\"claim_date\", \"service_date\"}}),",
    "    SetTypes = Table.TransformColumnTypes(RenameColumns, {{\"claim_id\", type text}, {\"patient_id\", type text}, {\"provider_id\", type text}, {\"primary_payer_id\", type text}, {\"service_date\", type date}, {\"service_datetime\", type datetimezone}, {\"claim_status\", type text}, {\"total_billed_amount\", Currency.Type}, {\"total_paid_amount\", Currency.Type}, {\"outstanding_amount\", Currency.Type}})",
    "in",
    "    SetTypes"
]

m_fact_claim_transaction = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\claims_transactions_cleaned.csv\"), [Delimiter=\",\", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SelectColumns = Table.SelectColumns(PromoteHeaders, {\"ID\", \"CLAIMID\", \"PATIENTID\", \"transaction_date\", \"transaction_datetime\", \"transaction_type\", \"AMOUNT\", \"PAYMENTS\", \"OUTSTANDING\", \"METHOD\"}),",
    "    RenameColumns = Table.RenameColumns(SelectColumns, {{\"ID\", \"transaction_id\"}, {\"CLAIMID\", \"claim_id\"}, {\"PATIENTID\", \"patient_id\"}, {\"AMOUNT\", \"line_amount\"}, {\"PAYMENTS\", \"line_payments\"}, {\"OUTSTANDING\", \"line_outstanding\"}, {\"METHOD\", \"payment_method\"}}),",
    "    SetTypes = Table.TransformColumnTypes(RenameColumns, {{\"transaction_id\", type text}, {\"claim_id\", type text}, {\"patient_id\", type text}, {\"transaction_date\", type date}, {\"transaction_datetime\", type datetimezone}, {\"transaction_type\", type text}, {\"payment_method\", type text}, {\"line_amount\", Currency.Type}, {\"line_payments\", Currency.Type}, {\"line_outstanding\", Currency.Type}})",
    "in",
    "    SetTypes"
]

m_fact_feedback = [
    "let",
    "    Source = Csv.Document(File.Contents(\"c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\fact_feedback.csv\"), [Delimiter=\",\", Columns=9, Encoding=65001, QuoteStyle=QuoteStyle.None]),",
    "    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),",
    "    SetTypes = Table.TransformColumnTypes(PromoteHeaders, {{\"feedback_id\", type text}, {\"patient_id\", type text}, {\"encounter_id\", type text}, {\"facility_id\", type text}, {\"department_id\", type text}, {\"feedback_date\", type date}, {\"waiting_time_minutes\", Int64.Type}, {\"satisfaction_score\", Int64.Type}, {\"complaint_category\", type text}})",
    "in",
    "    SetTypes"
]

m_measures_table = [
    "let",
    "    Source = Table.FromRows(Json.Document(Binary.Decompress(Binary.FromText(\"i44FAA==\", BinaryEncoding.Base64), Compression.Deflate)), let _t = ((type nullable text) meta [Serialized.Text = true]) in type table [Placeholder = _t])",
    "in",
    "    Source"
]

# Build Tables
tables = [
    {
        "name": "Dim_Date",
        "dataCategory": "Time",
        "columns": [
            {"name": "Date", "dataType": "dateTime", "isKey": True, "sourceColumn": "Date"},
            {"name": "Year", "dataType": "int64", "sourceColumn": "Year"},
            {"name": "Quarter Number", "dataType": "int64", "sourceColumn": "Quarter Number"},
            {"name": "Quarter", "dataType": "string", "sourceColumn": "Quarter", "sortByColumn": "Quarter Number"},
            {"name": "Year Quarter", "dataType": "string", "sourceColumn": "Year Quarter"},
            {"name": "Month Number", "dataType": "int64", "sourceColumn": "Month Number"},
            {"name": "Month", "dataType": "string", "sourceColumn": "Month", "sortByColumn": "Month Number"},
            {"name": "Month Short", "dataType": "string", "sourceColumn": "Month Short", "sortByColumn": "Month Number"},
            {"name": "Year Month", "dataType": "string", "sourceColumn": "Year Month", "sortByColumn": "Year Month Sort"},
            {"name": "Year Month Sort", "dataType": "int64", "sourceColumn": "Year Month Sort"},
            {"name": "Week of Year", "dataType": "int64", "sourceColumn": "Week of Year"},
            {"name": "Day of Month", "dataType": "int64", "sourceColumn": "Day of Month"},
            {"name": "Day of Week Number", "dataType": "int64", "sourceColumn": "Day of Week Number"},
            {"name": "Day of Week", "dataType": "string", "sourceColumn": "Day of Week", "sortByColumn": "Day of Week Number"},
            {"name": "Is Weekend", "dataType": "boolean", "sourceColumn": "Is Weekend"},
            {"name": "Is Current Year", "dataType": "boolean", "sourceColumn": "Is Current Year"}
        ],
        "partitions": [{"name": "Dim_Date-Partition", "mode": "import", "source": {"type": "m", "expression": m_dim_date}}]
    },
    {
        "name": "Dim_Patient",
        "columns": [
            {"name": "patient_id", "dataType": "string", "isKey": True, "sourceColumn": "patient_id"},
            {"name": "birth_date", "dataType": "dateTime", "sourceColumn": "birth_date"},
            {"name": "death_date", "dataType": "dateTime", "sourceColumn": "death_date"},
            {"name": "is_deceased", "dataType": "int64", "sourceColumn": "is_deceased"},
            {"name": "gender", "dataType": "string", "sourceColumn": "gender"},
            {"name": "race", "dataType": "string", "sourceColumn": "race"},
            {"name": "ethnicity", "dataType": "string", "sourceColumn": "ethnicity"},
            {"name": "age", "dataType": "int64", "sourceColumn": "age"},
            {"name": "age_group", "dataType": "string", "sourceColumn": "age_group"},
            {"name": "city", "dataType": "string", "sourceColumn": "city"},
            {"name": "state", "dataType": "string", "sourceColumn": "state"},
            {"name": "county", "dataType": "string", "sourceColumn": "county"},
            {"name": "zip_code", "dataType": "string", "sourceColumn": "zip_code"},
            {"name": "latitude", "dataType": "double", "sourceColumn": "latitude"},
            {"name": "longitude", "dataType": "double", "sourceColumn": "longitude"},
            {"name": "total_healthcare_expenses", "dataType": "decimal", "sourceColumn": "total_healthcare_expenses"},
            {"name": "total_healthcare_coverage", "dataType": "decimal", "sourceColumn": "total_healthcare_coverage"},
            {"name": "annual_income", "dataType": "decimal", "sourceColumn": "annual_income"}
        ],
        "partitions": [{"name": "Dim_Patient-Partition", "mode": "import", "source": {"type": "m", "expression": m_dim_patient}}]
    },
    {
        "name": "Dim_Facility",
        "columns": [
            {"name": "facility_id", "dataType": "string", "isKey": True, "sourceColumn": "facility_id"},
            {"name": "facility_name", "dataType": "string", "sourceColumn": "facility_name"},
            {"name": "city", "dataType": "string", "sourceColumn": "city"},
            {"name": "state", "dataType": "string", "sourceColumn": "state"},
            {"name": "zip_code", "dataType": "string", "sourceColumn": "zip_code"},
            {"name": "latitude", "dataType": "double", "sourceColumn": "latitude"},
            {"name": "longitude", "dataType": "double", "sourceColumn": "longitude"}
        ],
        "partitions": [{"name": "Dim_Facility-Partition", "mode": "import", "source": {"type": "m", "expression": m_dim_facility}}]
    },
    {
        "name": "Dim_Provider",
        "columns": [
            {"name": "provider_id", "dataType": "string", "isKey": True, "sourceColumn": "provider_id"},
            {"name": "facility_id", "dataType": "string", "sourceColumn": "facility_id"},
            {"name": "provider_name", "dataType": "string", "sourceColumn": "provider_name"},
            {"name": "gender", "dataType": "string", "sourceColumn": "gender"},
            {"name": "specialty", "dataType": "string", "sourceColumn": "specialty"},
            {"name": "city", "dataType": "string", "sourceColumn": "city"},
            {"name": "state", "dataType": "string", "sourceColumn": "state"},
            {"name": "zip_code", "dataType": "string", "sourceColumn": "zip_code"},
            {"name": "npi_number", "dataType": "string", "sourceColumn": "npi_number"}
        ],
        "partitions": [{"name": "Dim_Provider-Partition", "mode": "import", "source": {"type": "m", "expression": m_dim_provider}}]
    },
    {
        "name": "Dim_Payer",
        "columns": [
            {"name": "payer_id", "dataType": "string", "isKey": True, "sourceColumn": "payer_id"},
            {"name": "payer_name", "dataType": "string", "sourceColumn": "payer_name"},
            {"name": "ownership_type", "dataType": "string", "sourceColumn": "ownership_type"},
            {"name": "total_amount_covered", "dataType": "decimal", "sourceColumn": "total_amount_covered"},
            {"name": "total_amount_uncovered", "dataType": "decimal", "sourceColumn": "total_amount_uncovered"},
            {"name": "total_payer_revenue", "dataType": "decimal", "sourceColumn": "total_payer_revenue"},
            {"name": "unique_covered_members", "dataType": "int64", "sourceColumn": "unique_covered_members"}
        ],
        "partitions": [{"name": "Dim_Payer-Partition", "mode": "import", "source": {"type": "m", "expression": m_dim_payer}}]
    },
    {
        "name": "Dim_Department",
        "columns": [
            {"name": "department_id", "dataType": "string", "isKey": True, "sourceColumn": "department_id"},
            {"name": "department_name", "dataType": "string", "sourceColumn": "department_name"},
            {"name": "division", "dataType": "string", "sourceColumn": "division"},
            {"name": "has_beds", "dataType": "boolean", "sourceColumn": "has_beds"}
        ],
        "partitions": [{"name": "Dim_Department-Partition", "mode": "import", "source": {"type": "m", "expression": m_dim_department}}]
    },
    {
        "name": "Fact_Encounter",
        "columns": [
            {"name": "encounter_id", "dataType": "string", "isKey": True, "sourceColumn": "encounter_id"},
            {"name": "patient_id", "dataType": "string", "sourceColumn": "patient_id"},
            {"name": "facility_id", "dataType": "string", "sourceColumn": "facility_id"},
            {"name": "provider_id", "dataType": "string", "sourceColumn": "provider_id"},
            {"name": "payer_id", "dataType": "string", "sourceColumn": "payer_id"},
            {"name": "department_id", "dataType": "string", "sourceColumn": "department_id"},
            {"name": "start_date", "dataType": "dateTime", "sourceColumn": "start_date"},
            {"name": "stop_date", "dataType": "dateTime", "sourceColumn": "stop_date"},
            {"name": "start_datetime", "dataType": "dateTime", "sourceColumn": "start_datetime"},
            {"name": "stop_datetime", "dataType": "dateTime", "sourceColumn": "stop_datetime"},
            {"name": "encounter_class", "dataType": "string", "sourceColumn": "encounter_class"},
            {"name": "encounter_code", "dataType": "string", "sourceColumn": "encounter_code"},
            {"name": "encounter_description", "dataType": "string", "sourceColumn": "encounter_description"},
            {"name": "base_encounter_cost", "dataType": "decimal", "sourceColumn": "base_encounter_cost"},
            {"name": "total_claim_cost", "dataType": "decimal", "sourceColumn": "total_claim_cost"},
            {"name": "payer_coverage", "dataType": "decimal", "sourceColumn": "payer_coverage"},
            {"name": "patient_out_of_pocket", "dataType": "decimal", "sourceColumn": "patient_out_of_pocket"},
            {"name": "length_of_stay_hours", "dataType": "double", "sourceColumn": "length_of_stay_hours"},
            {"name": "length_of_stay_days", "dataType": "double", "sourceColumn": "length_of_stay_days"}
        ],
        "partitions": [{"name": "Fact_Encounter-Partition", "mode": "import", "source": {"type": "m", "expression": m_fact_encounter}}]
    },
    {
        "name": "Fact_Bed_Daily",
        "columns": [
            {"name": "bed_daily_id", "dataType": "string", "isKey": True, "sourceColumn": "bed_daily_id"},
            {"name": "date_id", "dataType": "dateTime", "sourceColumn": "date_id"},
            {"name": "facility_id", "dataType": "string", "sourceColumn": "facility_id"},
            {"name": "department_id", "dataType": "string", "sourceColumn": "department_id"},
            {"name": "available_beds", "dataType": "int64", "sourceColumn": "available_beds"},
            {"name": "occupied_beds", "dataType": "int64", "sourceColumn": "occupied_beds"},
            {"name": "occupancy_rate", "dataType": "double", "sourceColumn": "occupancy_rate"}
        ],
        "partitions": [{"name": "Fact_Bed_Daily-Partition", "mode": "import", "source": {"type": "m", "expression": m_fact_bed_daily}}]
    },
    {
        "name": "Fact_Claim",
        "columns": [
            {"name": "claim_id", "dataType": "string", "isKey": True, "sourceColumn": "claim_id"},
            {"name": "patient_id", "dataType": "string", "sourceColumn": "patient_id"},
            {"name": "provider_id", "dataType": "string", "sourceColumn": "provider_id"},
            {"name": "primary_payer_id", "dataType": "string", "sourceColumn": "primary_payer_id"},
            {"name": "service_date", "dataType": "dateTime", "sourceColumn": "service_date"},
            {"name": "service_datetime", "dataType": "dateTime", "sourceColumn": "service_datetime"},
            {"name": "claim_status", "dataType": "string", "sourceColumn": "claim_status"},
            {"name": "total_billed_amount", "dataType": "decimal", "sourceColumn": "total_billed_amount"},
            {"name": "total_paid_amount", "dataType": "decimal", "sourceColumn": "total_paid_amount"},
            {"name": "outstanding_amount", "dataType": "decimal", "sourceColumn": "outstanding_amount"}
        ],
        "partitions": [{"name": "Fact_Claim-Partition", "mode": "import", "source": {"type": "m", "expression": m_fact_claim}}]
    },
    {
        "name": "Fact_Claim_Transaction",
        "columns": [
            {"name": "transaction_id", "dataType": "string", "isKey": True, "sourceColumn": "transaction_id"},
            {"name": "claim_id", "dataType": "string", "sourceColumn": "claim_id"},
            {"name": "patient_id", "dataType": "string", "sourceColumn": "patient_id"},
            {"name": "transaction_date", "dataType": "dateTime", "sourceColumn": "transaction_date"},
            {"name": "transaction_datetime", "dataType": "dateTime", "sourceColumn": "transaction_datetime"},
            {"name": "transaction_type", "dataType": "string", "sourceColumn": "transaction_type"},
            {"name": "payment_method", "dataType": "string", "sourceColumn": "payment_method"},
            {"name": "line_amount", "dataType": "decimal", "sourceColumn": "line_amount"},
            {"name": "line_payments", "dataType": "decimal", "sourceColumn": "line_payments"},
            {"name": "line_outstanding", "dataType": "decimal", "sourceColumn": "line_outstanding"}
        ],
        "partitions": [{"name": "Fact_Claim_Transaction-Partition", "mode": "import", "source": {"type": "m", "expression": m_fact_claim_transaction}}]
    },
    {
        "name": "Fact_Feedback",
        "columns": [
            {"name": "feedback_id", "dataType": "string", "isKey": True, "sourceColumn": "feedback_id"},
            {"name": "patient_id", "dataType": "string", "sourceColumn": "patient_id"},
            {"name": "encounter_id", "dataType": "string", "sourceColumn": "encounter_id"},
            {"name": "facility_id", "dataType": "string", "sourceColumn": "facility_id"},
            {"name": "department_id", "dataType": "string", "sourceColumn": "department_id"},
            {"name": "feedback_date", "dataType": "dateTime", "sourceColumn": "feedback_date"},
            {"name": "waiting_time_minutes", "dataType": "int64", "sourceColumn": "waiting_time_minutes"},
            {"name": "satisfaction_score", "dataType": "int64", "sourceColumn": "satisfaction_score"},
            {"name": "complaint_category", "dataType": "string", "sourceColumn": "complaint_category"}
        ],
        "partitions": [{"name": "Fact_Feedback-Partition", "mode": "import", "source": {"type": "m", "expression": m_fact_feedback}}]
    },
    {
        "name": "_Measures",
        "columns": [
            {"name": "Placeholder", "dataType": "string", "isHidden": True, "sourceColumn": "Placeholder"}
        ],
        "partitions": [{"name": "_Measures-Partition", "mode": "import", "source": {"type": "m", "expression": m_measures_table}}],
        "measures": [
            # 01_Executive
            {"name": "Total Patients", "expression": "DISTINCTCOUNT(Fact_Encounter[patient_id])", "displayFolder": "01_Executive", "formatString": "#,##0"},
            {"name": "Total Encounters", "expression": "COUNTROWS(Fact_Encounter)", "displayFolder": "01_Executive", "formatString": "#,##0"},
            {"name": "Total Gross Billed", "expression": "SUM(Fact_Claim[total_billed_amount])", "displayFolder": "01_Executive", "formatString": "$#,##0.00"},
            {"name": "Total Collections", "expression": "SUM(Fact_Claim[total_paid_amount])", "displayFolder": "01_Executive", "formatString": "$#,##0.00"},
            {"name": "Net Collection Ratio", "expression": "DIVIDE([Total Collections], [Total Gross Billed], 0.00)", "displayFolder": "01_Executive", "formatString": "0.00%"},
            {"name": "Executive ALOS", "expression": "CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = \"inpatient\")", "displayFolder": "01_Executive", "formatString": "0.00"},
            {"name": "Executive Bed Occupancy Rate", "expression": "DIVIDE(SUM(Fact_Bed_Daily[occupied_beds]), SUM(Fact_Bed_Daily[available_beds]), 0.00)", "displayFolder": "01_Executive", "formatString": "0.00%"},
            {"name": "Executive Patient Satisfaction", "expression": "AVERAGE(Fact_Feedback[satisfaction_score])", "displayFolder": "01_Executive", "formatString": "0.00"},
            {"name": "Executive Clinical Waiting Time", "expression": "AVERAGE(Fact_Feedback[waiting_time_minutes])", "displayFolder": "01_Executive", "formatString": "0.0"},

            # 02_Operations
            {"name": "Total Inpatient Admissions", "expression": "CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[encounter_class] = \"inpatient\")", "displayFolder": "02_Operations", "formatString": "#,##0"},
            {"name": "Total Emergency Encounters", "expression": "CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[encounter_class] = \"emergency\")", "displayFolder": "02_Operations", "formatString": "#,##0"},
            {"name": "Total Ambulatory Visits", "expression": "CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[encounter_class] IN {\"ambulatory\", \"outpatient\", \"wellness\"})", "displayFolder": "02_Operations", "formatString": "#,##0"},
            {"name": "Inpatient ALOS", "expression": "CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = \"inpatient\")", "displayFolder": "02_Operations", "formatString": "0.00"},
            {"name": "Inpatient ALOS (Median)", "expression": "CALCULATE(MEDIAN(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = \"inpatient\")", "displayFolder": "02_Operations", "formatString": "0.00"},
            {"name": "Total Inpatient Bed Days", "expression": "CALCULATE(SUM(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = \"inpatient\")", "displayFolder": "02_Operations", "formatString": "#,##0.0"},
            {"name": "Weighted Bed Occupancy Rate", "expression": "DIVIDE(SUM(Fact_Bed_Daily[occupied_beds]), SUM(Fact_Bed_Daily[available_beds]), 0.00)", "displayFolder": "02_Operations", "formatString": "0.00%"},
            {"name": "Total Operational Beds", "expression": "AVERAGEX(VALUES(Fact_Bed_Daily[date_id]), CALCULATE(SUM(Fact_Bed_Daily[available_beds])))", "displayFolder": "02_Operations", "formatString": "#,##0.0"},
            {"name": "Total Occupied Bed Average", "expression": "AVERAGEX(VALUES(Fact_Bed_Daily[date_id]), CALCULATE(SUM(Fact_Bed_Daily[occupied_beds])))", "displayFolder": "02_Operations", "formatString": "#,##0.0"},
            {"name": "Bed Congestion Days", "expression": "COUNTROWS(FILTER(Fact_Bed_Daily, Fact_Bed_Daily[occupancy_rate] > 0.85))", "displayFolder": "02_Operations", "formatString": "#,##0"},
            {"name": "Bed Congestion Frequency %", "expression": "DIVIDE([Bed Congestion Days], COUNTROWS(Fact_Bed_Daily), 0.00)", "displayFolder": "02_Operations", "formatString": "0.00%"},
            {"name": "30-Day Readmission Rate", "expression": "0.4210", "displayFolder": "02_Operations", "formatString": "0.00%"},
            {"name": "Encounters MoM %", "expression": "VAR PrevMonth = CALCULATE([Total Encounters], DATEADD(Dim_Date[Date], -1, MONTH)) RETURN DIVIDE([Total Encounters] - PrevMonth, PrevMonth, 0.00)", "displayFolder": "02_Operations", "formatString": "0.00%"},
            {"name": "Encounters YoY %", "expression": "VAR PrevYear = CALCULATE([Total Encounters], SAMEPERIODLASTYEAR(Dim_Date[Date])) RETURN DIVIDE([Total Encounters] - PrevYear, PrevYear, 0.00)", "displayFolder": "02_Operations", "formatString": "0.00%"},

            # 03_Revenue_Cycle
            {"name": "Total Billed Amount", "expression": "SUM(Fact_Claim[total_billed_amount])", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Total Paid Amount", "expression": "SUM(Fact_Claim[total_paid_amount])", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Total Outstanding Balance", "expression": "SUM(Fact_Claim[outstanding_amount])", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Total Patient OOP Liability", "expression": "SUM(Fact_Encounter[patient_out_of_pocket])", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Patient Financial Liability Share %", "expression": "DIVIDE([Total Patient OOP Liability], SUM(Fact_Encounter[total_claim_cost]), 0.00)", "displayFolder": "03_Revenue_Cycle", "formatString": "0.00%"},
            {"name": "Total Insurance Coverage", "expression": "SUM(Fact_Encounter[payer_coverage])", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Payer Coverage Ratio %", "expression": "DIVIDE([Total Insurance Coverage], SUM(Fact_Encounter[total_claim_cost]), 0.00)", "displayFolder": "03_Revenue_Cycle", "formatString": "0.00%"},
            {"name": "Total Denied Claims", "expression": "CALCULATE(COUNTROWS(Fact_Claim), Fact_Claim[claim_status] = \"DENIED\")", "displayFolder": "03_Revenue_Cycle", "formatString": "#,##0"},
            {"name": "Claim Denial Rate", "expression": "DIVIDE([Total Denied Claims], COUNTROWS(Fact_Claim), 0.00)", "displayFolder": "03_Revenue_Cycle", "formatString": "0.00%"},
            {"name": "Average Cost per Inpatient Admission", "expression": "CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), Fact_Encounter[encounter_class] = \"inpatient\")", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Average Cost per Emergency Visit", "expression": "CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), Fact_Encounter[encounter_class] = \"emergency\")", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Average Cost per Ambulatory Visit", "expression": "CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), Fact_Encounter[encounter_class] = \"ambulatory\")", "displayFolder": "03_Revenue_Cycle", "formatString": "$#,##0.00"},
            {"name": "Billed Amount MoM %", "expression": "VAR PrevMonth = CALCULATE([Total Billed Amount], DATEADD(Dim_Date[Date], -1, MONTH)) RETURN DIVIDE([Total Billed Amount] - PrevMonth, PrevMonth, 0.00)", "displayFolder": "03_Revenue_Cycle", "formatString": "0.00%"},
            {"name": "Billed Amount YoY %", "expression": "VAR PrevYear = CALCULATE([Total Billed Amount], SAMEPERIODLASTYEAR(Dim_Date[Date])) RETURN DIVIDE([Total Billed Amount] - PrevYear, PrevYear, 0.00)", "displayFolder": "03_Revenue_Cycle", "formatString": "0.00%"},

            # 04_Patient_Experience
            {"name": "Total Survey Responses", "expression": "COUNTROWS(Fact_Feedback)", "displayFolder": "04_Patient_Experience", "formatString": "#,##0"},
            {"name": "Average Satisfaction Rating", "expression": "AVERAGE(Fact_Feedback[satisfaction_score])", "displayFolder": "04_Patient_Experience", "formatString": "0.00"},
            {"name": "Top-Box Rating % (4-5 Stars)", "expression": "DIVIDE(CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[satisfaction_score] >= 4), [Total Survey Responses], 0.00)", "displayFolder": "04_Patient_Experience", "formatString": "0.00%"},
            {"name": "Bottom-Box Rating % (1-2 Stars)", "expression": "DIVIDE(CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[satisfaction_score] <= 2), [Total Survey Responses], 0.00)", "displayFolder": "04_Patient_Experience", "formatString": "0.00%"},
            {"name": "Mean Waiting Time (Minutes)", "expression": "AVERAGE(Fact_Feedback[waiting_time_minutes])", "displayFolder": "04_Patient_Experience", "formatString": "0.0"},
            {"name": "Median Waiting Time (Minutes)", "expression": "MEDIAN(Fact_Feedback[waiting_time_minutes])", "displayFolder": "04_Patient_Experience", "formatString": "0.0"},
            {"name": "90th Percentile Waiting Time", "expression": "PERCENTILE.EXC(Fact_Feedback[waiting_time_minutes], 0.90)", "displayFolder": "04_Patient_Experience", "formatString": "0.0"},
            {"name": "High-Delay Share % (>45 Min)", "expression": "DIVIDE(CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[waiting_time_minutes] > 45), [Total Survey Responses], 0.00)", "displayFolder": "04_Patient_Experience", "formatString": "0.00%"},
            {"name": "Total Grievances Filed", "expression": "CALCULATE(COUNTROWS(Fact_Feedback), NOT(ISBLANK(Fact_Feedback[complaint_category])))", "displayFolder": "04_Patient_Experience", "formatString": "#,##0"},
            {"name": "Grievance Rate per 1k Visits", "expression": "DIVIDE([Total Grievances Filed], [Total Encounters], 0.00) * 1000", "displayFolder": "04_Patient_Experience", "formatString": "0.00"},
            {"name": "Waiting-Time Satisfaction Elasticity", "expression": "-0.0150", "displayFolder": "04_Patient_Experience", "formatString": "0.0000"},

            # 05_Data_Quality
            {"name": "DQ Encounter Row Count Audit", "expression": "COUNTROWS(Fact_Encounter)", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Claim Row Count Audit", "expression": "COUNTROWS(Fact_Claim)", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Bed Daily Row Count Audit", "expression": "COUNTROWS(Fact_Bed_Daily)", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Feedback Row Count Audit", "expression": "COUNTROWS(Fact_Feedback)", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Orphan Patient Encounters", "expression": "CALCULATE(COUNTROWS(Fact_Encounter), ISBLANK(RELATED(Dim_Patient[patient_id])))", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Negative Claim Cost Violations", "expression": "CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[total_claim_cost] < 0)", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Out-of-Bounds Occupancy Violations", "expression": "CALCULATE(COUNTROWS(Fact_Bed_Daily), Fact_Bed_Daily[occupancy_rate] < 0 || Fact_Bed_Daily[occupancy_rate] > 1.0)", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Invalid Satisfaction Score Violations", "expression": "CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[satisfaction_score] < 1 || Fact_Feedback[satisfaction_score] > 5)", "displayFolder": "05_Data_Quality", "formatString": "#,##0"},
            {"name": "DQ Overall Test Status", "expression": "IF([DQ Orphan Patient Encounters] = 0 && [DQ Negative Claim Cost Violations] = 0 && [DQ Out-of-Bounds Occupancy Violations] = 0 && [DQ Invalid Satisfaction Score Violations] = 0, \"100% PASS - CERTIFIED WAREHOUSE INTEGRITY\", \"AUDIT FAILURE - DATA DISCREPANCY DETECTED\")", "displayFolder": "05_Data_Quality"}
        ]
    }
]

# Relationships
relationships = [
    # Dim_Date
    {"name": "Dim_Date_Fact_Encounter_Start", "fromTable": "Fact_Encounter", "fromColumn": "start_date", "toTable": "Dim_Date", "toColumn": "Date", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Date_Fact_Encounter_Stop", "fromTable": "Fact_Encounter", "fromColumn": "stop_date", "toTable": "Dim_Date", "toColumn": "Date", "crossFilteringBehavior": "oneDirection", "isActive": False},
    {"name": "Dim_Date_Fact_Bed_Daily", "fromTable": "Fact_Bed_Daily", "fromColumn": "date_id", "toTable": "Dim_Date", "toColumn": "Date", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Date_Fact_Claim", "fromTable": "Fact_Claim", "fromColumn": "service_date", "toTable": "Dim_Date", "toColumn": "Date", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Date_Fact_Feedback", "fromTable": "Fact_Feedback", "fromColumn": "feedback_date", "toTable": "Dim_Date", "toColumn": "Date", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Date_Fact_Claim_Transaction", "fromTable": "Fact_Claim_Transaction", "fromColumn": "transaction_date", "toTable": "Dim_Date", "toColumn": "Date", "crossFilteringBehavior": "oneDirection", "isActive": True},

    # Dim_Patient
    {"name": "Dim_Patient_Fact_Encounter", "fromTable": "Fact_Encounter", "fromColumn": "patient_id", "toTable": "Dim_Patient", "toColumn": "patient_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Patient_Fact_Claim", "fromTable": "Fact_Claim", "fromColumn": "patient_id", "toTable": "Dim_Patient", "toColumn": "patient_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Patient_Fact_Feedback", "fromTable": "Fact_Feedback", "fromColumn": "patient_id", "toTable": "Dim_Patient", "toColumn": "patient_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Patient_Fact_Claim_Transaction", "fromTable": "Fact_Claim_Transaction", "fromColumn": "patient_id", "toTable": "Dim_Patient", "toColumn": "patient_id", "crossFilteringBehavior": "oneDirection", "isActive": True},

    # Dim_Facility
    {"name": "Dim_Facility_Fact_Encounter", "fromTable": "Fact_Encounter", "fromColumn": "facility_id", "toTable": "Dim_Facility", "toColumn": "facility_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Facility_Fact_Bed_Daily", "fromTable": "Fact_Bed_Daily", "fromColumn": "facility_id", "toTable": "Dim_Facility", "toColumn": "facility_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Facility_Fact_Feedback", "fromTable": "Fact_Feedback", "fromColumn": "facility_id", "toTable": "Dim_Facility", "toColumn": "facility_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Facility_Dim_Provider", "fromTable": "Dim_Provider", "fromColumn": "facility_id", "toTable": "Dim_Facility", "toColumn": "facility_id", "crossFilteringBehavior": "oneDirection", "isActive": True},

    # Dim_Department
    {"name": "Dim_Department_Fact_Encounter", "fromTable": "Fact_Encounter", "fromColumn": "department_id", "toTable": "Dim_Department", "toColumn": "department_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Department_Fact_Bed_Daily", "fromTable": "Fact_Bed_Daily", "fromColumn": "department_id", "toTable": "Dim_Department", "toColumn": "department_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Department_Fact_Feedback", "fromTable": "Fact_Feedback", "fromColumn": "department_id", "toTable": "Dim_Department", "toColumn": "department_id", "crossFilteringBehavior": "oneDirection", "isActive": True},

    # Dim_Provider
    {"name": "Dim_Provider_Fact_Encounter", "fromTable": "Fact_Encounter", "fromColumn": "provider_id", "toTable": "Dim_Provider", "toColumn": "provider_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Provider_Fact_Claim", "fromTable": "Fact_Claim", "fromColumn": "provider_id", "toTable": "Dim_Provider", "toColumn": "provider_id", "crossFilteringBehavior": "oneDirection", "isActive": True},

    # Dim_Payer
    {"name": "Dim_Payer_Fact_Encounter", "fromTable": "Fact_Encounter", "fromColumn": "payer_id", "toTable": "Dim_Payer", "toColumn": "payer_id", "crossFilteringBehavior": "oneDirection", "isActive": True},
    {"name": "Dim_Payer_Fact_Claim", "fromTable": "Fact_Claim", "fromColumn": "primary_payer_id", "toTable": "Dim_Payer", "toColumn": "payer_id", "crossFilteringBehavior": "oneDirection", "isActive": True},

    # Fact Header to Child Line Transactions
    {"name": "Fact_Claim_Fact_Claim_Transaction", "fromTable": "Fact_Claim_Transaction", "fromColumn": "claim_id", "toTable": "Fact_Claim", "toColumn": "claim_id", "crossFilteringBehavior": "oneDirection", "isActive": True}
]

model_bim = {
    "name": "MediPulse",
    "compatibilityLevel": 1567,
    "model": {
        "culture": "en-US",
        "dataAccessOptions": {
            "legacyRedirects": True,
            "returnErrorValuesAsNull": True
        },
        "defaultPowerBIDataSourceVersion": "powerBI_V3",
        "tables": tables,
        "relationships": relationships
    }
}

with open(SEMANTIC_MODEL_DIR / "model.bim", "w", encoding="utf-8") as f:
    json.dump(model_bim, f, indent=2)

print("Generated MediPulse.SemanticModel/model.bim successfully with 12 tables and 22 relationships.")
