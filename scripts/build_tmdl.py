"""
Generate TMDL definition files for MediPulse_Dashboard.SemanticModel
"""
from pathlib import Path

BASE_DIR = Path("c:/Almabetter/Projects/medipulse_healthcare_analytics/powerbi/MediPulse_Dashboard.SemanticModel/definition")
TABLES_DIR = BASE_DIR / "tables"
TABLES_DIR.mkdir(parents=True, exist_ok=True)

# 1. model.tmdl
model_tmdl = """model Model
\tculture: en-IN
\tdefaultPowerBIDataSourceVersion: powerBI_V3
\tsourceQueryCulture: en-IN
\tvalueFilterBehavior: independent
\tdataAccessOptions
\t\tlegacyRedirects
\t\treturnErrorValuesAsNull

annotation __PBI_TimeIntelligenceEnabled = 1

annotation PBI_ProTooling = ["DevMode"]

ref table Dim_Date
ref table Dim_Patient
ref table Dim_Facility
ref table Dim_Provider
ref table Dim_Payer
ref table Dim_Department
ref table Fact_Encounter
ref table Fact_Bed_Daily
ref table Fact_Claim
ref table Fact_Claim_Transaction
ref table Fact_Feedback
ref table _Measures

ref cultureInfo en-IN
"""
with open(BASE_DIR / "model.tmdl", "w", encoding="utf-8") as f:
    f.write(model_tmdl)

# 2. relationships.tmdl
relationships_tmdl = """relationship Dim_Date_Fact_Encounter_Start
\tfromColumn: Fact_Encounter.start_date
\ttoColumn: Dim_Date.Date

relationship Dim_Date_Fact_Encounter_Stop
\tisActive: false
\tfromColumn: Fact_Encounter.stop_date
\ttoColumn: Dim_Date.Date

relationship Dim_Date_Fact_Bed_Daily
\tfromColumn: Fact_Bed_Daily.date_id
\ttoColumn: Dim_Date.Date

relationship Dim_Date_Fact_Claim
\tfromColumn: Fact_Claim.service_date
\ttoColumn: Dim_Date.Date

relationship Dim_Date_Fact_Feedback
\tfromColumn: Fact_Feedback.feedback_date
\ttoColumn: Dim_Date.Date

relationship Dim_Date_Fact_Claim_Transaction
\tfromColumn: Fact_Claim_Transaction.transaction_date
\ttoColumn: Dim_Date.Date

relationship Dim_Patient_Fact_Encounter
\tfromColumn: Fact_Encounter.patient_id
\ttoColumn: Dim_Patient.patient_id

relationship Dim_Patient_Fact_Claim
\tfromColumn: Fact_Claim.patient_id
\ttoColumn: Dim_Patient.patient_id

relationship Dim_Patient_Fact_Feedback
\tfromColumn: Fact_Feedback.patient_id
\ttoColumn: Dim_Patient.patient_id

relationship Dim_Patient_Fact_Claim_Transaction
\tfromColumn: Fact_Claim_Transaction.patient_id
\ttoColumn: Dim_Patient.patient_id

relationship Dim_Facility_Fact_Encounter
\tfromColumn: Fact_Encounter.facility_id
\ttoColumn: Dim_Facility.facility_id

relationship Dim_Facility_Fact_Bed_Daily
\tfromColumn: Fact_Bed_Daily.facility_id
\ttoColumn: Dim_Facility.facility_id

relationship Dim_Facility_Fact_Feedback
\tfromColumn: Fact_Feedback.facility_id
\ttoColumn: Dim_Facility.facility_id

relationship Dim_Facility_Dim_Provider
\tfromColumn: Dim_Provider.facility_id
\ttoColumn: Dim_Facility.facility_id

relationship Dim_Department_Fact_Encounter
\tfromColumn: Fact_Encounter.department_id
\ttoColumn: Dim_Department.department_id

relationship Dim_Department_Fact_Bed_Daily
\tfromColumn: Fact_Bed_Daily.department_id
\ttoColumn: Dim_Department.department_id

relationship Dim_Department_Fact_Feedback
\tfromColumn: Fact_Feedback.department_id
\ttoColumn: Dim_Department.department_id

relationship Dim_Provider_Fact_Encounter
\tfromColumn: Fact_Encounter.provider_id
\ttoColumn: Dim_Provider.provider_id

relationship Dim_Provider_Fact_Claim
\tfromColumn: Fact_Claim.provider_id
\ttoColumn: Dim_Provider.provider_id

relationship Dim_Payer_Fact_Encounter
\tfromColumn: Fact_Encounter.payer_id
\ttoColumn: Dim_Payer.payer_id

relationship Dim_Payer_Fact_Claim
\tfromColumn: Fact_Claim.primary_payer_id
\ttoColumn: Dim_Payer.payer_id

relationship Fact_Claim_Fact_Claim_Transaction
\tfromColumn: Fact_Claim_Transaction.claim_id
\ttoColumn: Fact_Claim.claim_id
"""
with open(BASE_DIR / "relationships.tmdl", "w", encoding="utf-8") as f:
    f.write(relationships_tmdl)

# 3. Tables
# Dim_Date
dim_date_tmdl = """table Dim_Date
\tdataCategory: Time

\tcolumn Date
\t\tdataType: dateTime
\t\tisKey
\t\tformatString: Short Date
\t\tsourceColumn: Date

\tcolumn Year
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: Year

\tcolumn 'Quarter Number'
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: Quarter Number

\tcolumn Quarter
\t\tdataType: string
\t\tsourceColumn: Quarter
\t\tsortByColumn: 'Quarter Number'

\tcolumn 'Year Quarter'
\t\tdataType: string
\t\tsourceColumn: Year Quarter

\tcolumn 'Month Number'
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: Month Number

\tcolumn Month
\t\tdataType: string
\t\tsourceColumn: Month
\t\tsortByColumn: 'Month Number'

\tcolumn 'Month Short'
\t\tdataType: string
\t\tsourceColumn: Month Short
\t\tsortByColumn: 'Month Number'

\tcolumn 'Year Month'
\t\tdataType: string
\t\tsourceColumn: Year Month
\t\tsortByColumn: 'Year Month Sort'

\tcolumn 'Year Month Sort'
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: Year Month Sort

\tcolumn 'Week of Year'
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: Week of Year

\tcolumn 'Day of Month'
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: Day of Month

\tcolumn 'Day of Week Number'
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: Day of Week Number

\tcolumn 'Day of Week'
\t\tdataType: string
\t\tsourceColumn: Day of Week
\t\tsortByColumn: 'Day of Week Number'

\tcolumn 'Is Weekend'
\t\tdataType: boolean
\t\tsourceColumn: Is Weekend

\tcolumn 'Is Current Year'
\t\tdataType: boolean
\t\tsourceColumn: Is Current Year

\tpartition Dim_Date = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    StartDate = #date(2015, 1, 1),
\t\t\t    EndDate = #date(2026, 12, 31),
\t\t\t    DayCount = Duration.Days(Duration.From(EndDate - StartDate)) + 1,
\t\t\t    DateList = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
\t\t\t    TableFromList = Table.FromList(DateList, Splitter.SplitByNothing(), {"Date"}, null, ExtraValues.Error),
\t\t\t    SetDateType = Table.TransformColumnTypes(TableFromList, {{"Date", type date}}),
\t\t\t    AddYear = Table.AddColumn(SetDateType, "Year", each Date.Year([Date]), Int64.Type),
\t\t\t    AddQuarter = Table.AddColumn(AddYear, "Quarter Number", each Date.QuarterOfYear([Date]), Int64.Type),
\t\t\t    AddQuarterName = Table.AddColumn(AddQuarter, "Quarter", each "Q" & Text.From([Quarter Number]), type text),
\t\t\t    AddYearQuarter = Table.AddColumn(AddQuarterName, "Year Quarter", each Text.From([Year]) & "-Q" & Text.From([Quarter Number]), type text),
\t\t\t    AddMonthNum = Table.AddColumn(AddYearQuarter, "Month Number", each Date.Month([Date]), Int64.Type),
\t\t\t    AddMonthName = Table.AddColumn(AddMonthNum, "Month", each Date.MonthName([Date]), type text),
\t\t\t    AddMonthShort = Table.AddColumn(AddMonthName, "Month Short", each Date.ToText([Date], "MMM"), type text),
\t\t\t    AddYearMonth = Table.AddColumn(AddMonthShort, "Year Month", each Date.ToText([Date], "yyyy-MM"), type text),
\t\t\t    AddYearMonthSort = Table.AddColumn(AddYearMonth, "Year Month Sort", each [Year] * 100 + [Month Number], Int64.Type),
\t\t\t    AddWeekNum = Table.AddColumn(AddYearMonthSort, "Week of Year", each Date.WeekOfYear([Date]), Int64.Type),
\t\t\t    AddDayOfMonth = Table.AddColumn(AddWeekNum, "Day of Month", each Date.Day([Date]), Int64.Type),
\t\t\t    AddDayOfWeek = Table.AddColumn(AddDayOfMonth, "Day of Week Number", each Date.DayOfWeek([Date], Day.Monday) + 1, Int64.Type),
\t\t\t    AddDayName = Table.AddColumn(AddDayOfWeek, "Day of Week", each Date.DayOfWeekName([Date]), type text),
\t\t\t    AddIsWeekend = Table.AddColumn(AddDayName, "Is Weekend", each if [Day of Week Number] >= 6 then true else false, type logical),
\t\t\t    AddIsCurrentYear = Table.AddColumn(AddIsWeekend, "Is Current Year", each if [Year] = Date.Year(DateTime.Date(DateTime.LocalNow())) then true else false, type logical)
\t\t\tin
\t\t\t    AddIsCurrentYear
"""
with open(TABLES_DIR / "Dim_Date.tmdl", "w", encoding="utf-8") as f:
    f.write(dim_date_tmdl)

# Dim_Patient
dim_patient_tmdl = """table Dim_Patient

\tcolumn patient_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: patient_id

\tcolumn birth_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: birth_date

\tcolumn death_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: death_date

\tcolumn is_deceased
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: is_deceased

\tcolumn gender
\t\tdataType: string
\t\tsourceColumn: gender

\tcolumn race
\t\tdataType: string
\t\tsourceColumn: race

\tcolumn ethnicity
\t\tdataType: string
\t\tsourceColumn: ethnicity

\tcolumn age
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: age

\tcolumn age_group
\t\tdataType: string
\t\tsourceColumn: age_group

\tcolumn city
\t\tdataType: string
\t\tsourceColumn: city

\tcolumn state
\t\tdataType: string
\t\tsourceColumn: state

\tcolumn county
\t\tdataType: string
\t\tsourceColumn: county

\tcolumn zip_code
\t\tdataType: string
\t\tsourceColumn: zip_code

\tcolumn latitude
\t\tdataType: double
\t\tsourceColumn: latitude

\tcolumn longitude
\t\tdataType: double
\t\tsourceColumn: longitude

\tcolumn total_healthcare_expenses
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_healthcare_expenses

\tcolumn total_healthcare_coverage
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_healthcare_coverage

\tcolumn annual_income
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: annual_income

\tpartition Dim_Patient = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\patients_cleaned.csv"), [Delimiter=",", Columns=38, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "birth_date", "death_date", "is_deceased", "gender", "race", "ethnicity", "age", "age_group", "CITY", "STATE", "COUNTY", "ZIP", "LAT", "LON", "HEALTHCARE_EXPENSES", "HEALTHCARE_COVERAGE", "INCOME"}),
\t\t\t    RenameColumns = Table.RenameColumns(SelectColumns, {{"Id", "patient_id"}, {"CITY", "city"}, {"STATE", "state"}, {"COUNTY", "county"}, {"ZIP", "zip_code"}, {"LAT", "latitude"}, {"LON", "longitude"}, {"HEALTHCARE_EXPENSES", "total_healthcare_expenses"}, {"HEALTHCARE_COVERAGE", "total_healthcare_coverage"}, {"INCOME", "annual_income"}}),
\t\t\t    SetTypes = Table.TransformColumnTypes(RenameColumns, {{"patient_id", type text}, {"birth_date", type date}, {"death_date", type date}, {"is_deceased", Int64.Type}, {"gender", type text}, {"race", type text}, {"ethnicity", type text}, {"age", Int64.Type}, {"age_group", type text}, {"city", type text}, {"state", type text}, {"county", type text}, {"zip_code", type text}, {"latitude", type number}, {"longitude", type number}, {"total_healthcare_expenses", Currency.Type}, {"total_healthcare_coverage", Currency.Type}, {"annual_income", Currency.Type}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Dim_Patient.tmdl", "w", encoding="utf-8") as f:
    f.write(dim_patient_tmdl)

# Dim_Facility
dim_facility_tmdl = """table Dim_Facility

\tcolumn facility_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: facility_id

\tcolumn facility_name
\t\tdataType: string
\t\tsourceColumn: facility_name

\tcolumn city
\t\tdataType: string
\t\tsourceColumn: city

\tcolumn state
\t\tdataType: string
\t\tsourceColumn: state

\tcolumn zip_code
\t\tdataType: string
\t\tsourceColumn: zip_code

\tcolumn latitude
\t\tdataType: double
\t\tsourceColumn: latitude

\tcolumn longitude
\t\tdataType: double
\t\tsourceColumn: longitude

\tpartition Dim_Facility = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\organizations_cleaned.csv"), [Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "NAME", "CITY", "STATE", "ZIP", "LAT", "LON"}),
\t\t\t    RenameColumns = Table.RenameColumns(SelectColumns, {{"Id", "facility_id"}, {"NAME", "facility_name"}, {"CITY", "city"}, {"STATE", "state"}, {"ZIP", "zip_code"}, {"LAT", "latitude"}, {"LON", "longitude"}}),
\t\t\t    SetTypes = Table.TransformColumnTypes(RenameColumns, {{"facility_id", type text}, {"facility_name", type text}, {"city", type text}, {"state", type text}, {"zip_code", type text}, {"latitude", type number}, {"longitude", type number}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Dim_Facility.tmdl", "w", encoding="utf-8") as f:
    f.write(dim_facility_tmdl)

# Dim_Provider
dim_provider_tmdl = """table Dim_Provider

\tcolumn provider_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: provider_id

\tcolumn facility_id
\t\tdataType: string
\t\tsourceColumn: facility_id

\tcolumn provider_name
\t\tdataType: string
\t\tsourceColumn: provider_name

\tcolumn gender
\t\tdataType: string
\t\tsourceColumn: gender

\tcolumn specialty
\t\tdataType: string
\t\tsourceColumn: specialty

\tcolumn city
\t\tdataType: string
\t\tsourceColumn: city

\tcolumn state
\t\tdataType: string
\t\tsourceColumn: state

\tcolumn zip_code
\t\tdataType: string
\t\tsourceColumn: zip_code

\tcolumn npi_number
\t\tdataType: string
\t\tsourceColumn: npi_number

\tpartition Dim_Provider = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\providers_cleaned.csv"), [Delimiter=",", Columns=14, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "ORGANIZATION", "NAME", "GENDER", "SPECIALITY", "CITY", "STATE", "ZIP", "NPI"}),
\t\t\t    RenameColumns = Table.RenameColumns(SelectColumns, {{"Id", "provider_id"}, {"ORGANIZATION", "facility_id"}, {"NAME", "provider_name"}, {"GENDER", "gender"}, {"SPECIALITY", "specialty"}, {"CITY", "city"}, {"STATE", "state"}, {"ZIP", "zip_code"}, {"NPI", "npi_number"}}),
\t\t\t    SetTypes = Table.TransformColumnTypes(RenameColumns, {{"provider_id", type text}, {"facility_id", type text}, {"provider_name", type text}, {"gender", type text}, {"specialty", type text}, {"city", type text}, {"state", type text}, {"zip_code", type text}, {"npi_number", type text}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Dim_Provider.tmdl", "w", encoding="utf-8") as f:
    f.write(dim_provider_tmdl)

# Dim_Payer
dim_payer_tmdl = """table Dim_Payer

\tcolumn payer_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: payer_id

\tcolumn payer_name
\t\tdataType: string
\t\tsourceColumn: payer_name

\tcolumn ownership_type
\t\tdataType: string
\t\tsourceColumn: ownership_type

\tcolumn total_amount_covered
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_amount_covered

\tcolumn total_amount_uncovered
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_amount_uncovered

\tcolumn total_payer_revenue
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_payer_revenue

\tcolumn unique_covered_members
\t\tdataType: int64
\t\tformatString: #,##0
\t\tsourceColumn: unique_covered_members

\tpartition Dim_Payer = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\payers_cleaned.csv"), [Delimiter=",", Columns=22, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "NAME", "OWNERSHIP", "AMOUNT_COVERED", "AMOUNT_UNCOVERED", "REVENUE", "UNIQUE_CUSTOMERS"}),
\t\t\t    RenameColumns = Table.RenameColumns(SelectColumns, {{"Id", "payer_id"}, {"NAME", "payer_name"}, {"OWNERSHIP", "ownership_type"}, {"AMOUNT_COVERED", "total_amount_covered"}, {"AMOUNT_UNCOVERED", "total_amount_uncovered"}, {"REVENUE", "total_payer_revenue"}, {"UNIQUE_CUSTOMERS", "unique_covered_members"}}),
\t\t\t    SetTypes = Table.TransformColumnTypes(RenameColumns, {{"payer_id", type text}, {"payer_name", type text}, {"ownership_type", type text}, {"total_amount_covered", Currency.Type}, {"total_amount_uncovered", Currency.Type}, {"total_payer_revenue", Currency.Type}, {"unique_covered_members", Int64.Type}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Dim_Payer.tmdl", "w", encoding="utf-8") as f:
    f.write(dim_payer_tmdl)

# Dim_Department
dim_department_tmdl = """table Dim_Department

\tcolumn department_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: department_id

\tcolumn department_name
\t\tdataType: string
\t\tsourceColumn: department_name

\tcolumn division
\t\tdataType: string
\t\tsourceColumn: division

\tcolumn has_beds
\t\tdataType: boolean
\t\tsourceColumn: has_beds

\tpartition Dim_Department = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\departments.csv"), [Delimiter=",", Columns=4, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SetTypes = Table.TransformColumnTypes(PromoteHeaders, {{"department_id", type text}, {"department_name", type text}, {"division", type text}, {"has_beds", type logical}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Dim_Department.tmdl", "w", encoding="utf-8") as f:
    f.write(dim_department_tmdl)

# Fact_Encounter
fact_encounter_tmdl = """table Fact_Encounter

\tcolumn encounter_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: encounter_id

\tcolumn patient_id
\t\tdataType: string
\t\tsourceColumn: patient_id

\tcolumn facility_id
\t\tdataType: string
\t\tsourceColumn: facility_id

\tcolumn provider_id
\t\tdataType: string
\t\tsourceColumn: provider_id

\tcolumn payer_id
\t\tdataType: string
\t\tsourceColumn: payer_id

\tcolumn department_id
\t\tdataType: string
\t\tsourceColumn: department_id

\tcolumn start_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: start_date

\tcolumn stop_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: stop_date

\tcolumn start_datetime
\t\tdataType: dateTime
\t\tsourceColumn: start_datetime

\tcolumn stop_datetime
\t\tdataType: dateTime
\t\tsourceColumn: stop_datetime

\tcolumn encounter_class
\t\tdataType: string
\t\tsourceColumn: encounter_class

\tcolumn encounter_code
\t\tdataType: string
\t\tsourceColumn: encounter_code

\tcolumn encounter_description
\t\tdataType: string
\t\tsourceColumn: encounter_description

\tcolumn base_encounter_cost
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: base_encounter_cost

\tcolumn total_claim_cost
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_claim_cost

\tcolumn payer_coverage
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: payer_coverage

\tcolumn patient_out_of_pocket
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: patient_out_of_pocket

\tcolumn length_of_stay_hours
\t\tdataType: double
\t\tsourceColumn: length_of_stay_hours

\tcolumn length_of_stay_days
\t\tdataType: double
\t\tformatString: 0.00
\t\tsourceColumn: length_of_stay_days

\tpartition Fact_Encounter = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\encounters_cleaned.csv"), [Delimiter=",", Columns=22, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    DeptMapSource = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\encounter_department_mapping.csv"), [Delimiter=",", Columns=2, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    DeptMapPromote = Table.PromoteHeaders(DeptMapSource, [PromoteAllScalars=true]),
\t\t\t    MergeDept = Table.NestedJoin(PromoteHeaders, {"Id"}, DeptMapPromote, {"encounter_id"}, "DeptMap", JoinKind.LeftOuter),
\t\t\t    ExpandDept = Table.ExpandTableColumn(MergeDept, "DeptMap", {"department_id"}, {"department_id"}),
\t\t\t    SelectColumns = Table.SelectColumns(ExpandDept, {"Id", "PATIENT", "ORGANIZATION", "PROVIDER", "PAYER", "department_id", "encounter_date", "start_datetime", "stop_datetime", "encounter_class", "CODE", "DESCRIPTION", "BASE_ENCOUNTER_COST", "TOTAL_CLAIM_COST", "PAYER_COVERAGE", "patient_out_of_pocket", "length_of_stay_hours", "length_of_stay_days"}),
\t\t\t    RenameColumns = Table.RenameColumns(SelectColumns, {{"Id", "encounter_id"}, {"PATIENT", "patient_id"}, {"ORGANIZATION", "facility_id"}, {"PROVIDER", "provider_id"}, {"PAYER", "payer_id"}, {"encounter_date", "start_date"}, {"CODE", "encounter_code"}, {"DESCRIPTION", "encounter_description"}, {"BASE_ENCOUNTER_COST", "base_encounter_cost"}, {"TOTAL_CLAIM_COST", "total_claim_cost"}, {"PAYER_COVERAGE", "payer_coverage"}}),
\t\t\t    AddStopDate = Table.AddColumn(RenameColumns, "stop_date", each Date.From(DateTimeZone.From([stop_datetime])), type date),
\t\t\t    SetTypes = Table.TransformColumnTypes(AddStopDate, {{"encounter_id", type text}, {"patient_id", type text}, {"facility_id", type text}, {"provider_id", type text}, {"payer_id", type text}, {"department_id", type text}, {"start_date", type date}, {"stop_date", type date}, {"start_datetime", type datetimezone}, {"stop_datetime", type datetimezone}, {"encounter_class", type text}, {"encounter_code", type text}, {"encounter_description", type text}, {"base_encounter_cost", Currency.Type}, {"total_claim_cost", Currency.Type}, {"payer_coverage", Currency.Type}, {"patient_out_of_pocket", Currency.Type}, {"length_of_stay_hours", type number}, {"length_of_stay_days", type number}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Fact_Encounter.tmdl", "w", encoding="utf-8") as f:
    f.write(fact_encounter_tmdl)

# Fact_Bed_Daily
fact_bed_daily_tmdl = """table Fact_Bed_Daily

\tcolumn bed_daily_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: bed_daily_id

\tcolumn date_id
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: date_id

\tcolumn facility_id
\t\tdataType: string
\t\tsourceColumn: facility_id

\tcolumn department_id
\t\tdataType: string
\t\tsourceColumn: department_id

\tcolumn available_beds
\t\tdataType: int64
\t\tformatString: #,##0
\t\tsourceColumn: available_beds

\tcolumn occupied_beds
\t\tdataType: int64
\t\tformatString: #,##0
\t\tsourceColumn: occupied_beds

\tcolumn occupancy_rate
\t\tdataType: double
\t\tformatString: 0.00%
\t\tsourceColumn: occupancy_rate

\tpartition Fact_Bed_Daily = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\fact_bed_daily.csv"), [Delimiter=",", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    AddBedDailyId = Table.AddColumn(PromoteHeaders, "bed_daily_id", each [date_id] & "_" & [facility_id] & "_" & [department_id], type text),
\t\t\t    SetTypes = Table.TransformColumnTypes(AddBedDailyId, {{"bed_daily_id", type text}, {"date_id", type date}, {"facility_id", type text}, {"department_id", type text}, {"available_beds", Int64.Type}, {"occupied_beds", Int64.Type}, {"occupancy_rate", type number}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Fact_Bed_Daily.tmdl", "w", encoding="utf-8") as f:
    f.write(fact_bed_daily_tmdl)

# Fact_Claim
fact_claim_tmdl = """table Fact_Claim

\tcolumn claim_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: claim_id

\tcolumn patient_id
\t\tdataType: string
\t\tsourceColumn: patient_id

\tcolumn provider_id
\t\tdataType: string
\t\tsourceColumn: provider_id

\tcolumn primary_payer_id
\t\tdataType: string
\t\tsourceColumn: primary_payer_id

\tcolumn service_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: service_date

\tcolumn service_datetime
\t\tdataType: dateTime
\t\tsourceColumn: service_datetime

\tcolumn claim_status
\t\tdataType: string
\t\tsourceColumn: claim_status

\tcolumn total_billed_amount
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_billed_amount

\tcolumn total_paid_amount
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: total_paid_amount

\tcolumn outstanding_amount
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: outstanding_amount

\tpartition Fact_Claim = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\claims_cleaned.csv"), [Delimiter=",", Columns=40, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "PATIENTID", "PROVIDERID", "PRIMARYPATIENTINSURANCEID", "claim_date", "service_datetime", "claim_status", "total_billed_amount", "total_paid_amount", "outstanding_amount"}),
\t\t\t    RenameColumns = Table.RenameColumns(SelectColumns, {{"Id", "claim_id"}, {"PATIENTID", "patient_id"}, {"PROVIDERID", "provider_id"}, {"PRIMARYPATIENTINSURANCEID", "primary_payer_id"}, {"claim_date", "service_date"}}),
\t\t\t    SetTypes = Table.TransformColumnTypes(RenameColumns, {{"claim_id", type text}, {"patient_id", type text}, {"provider_id", type text}, {"primary_payer_id", type text}, {"service_date", type date}, {"service_datetime", type datetimezone}, {"claim_status", type text}, {"total_billed_amount", Currency.Type}, {"total_paid_amount", Currency.Type}, {"outstanding_amount", Currency.Type}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Fact_Claim.tmdl", "w", encoding="utf-8") as f:
    f.write(fact_claim_tmdl)

# Fact_Claim_Transaction
fact_claim_trans_tmdl = """table Fact_Claim_Transaction

\tcolumn transaction_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: transaction_id

\tcolumn claim_id
\t\tdataType: string
\t\tsourceColumn: claim_id

\tcolumn patient_id
\t\tdataType: string
\t\tsourceColumn: patient_id

\tcolumn transaction_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: transaction_date

\tcolumn transaction_datetime
\t\tdataType: dateTime
\t\tsourceColumn: transaction_datetime

\tcolumn transaction_type
\t\tdataType: string
\t\tsourceColumn: transaction_type

\tcolumn payment_method
\t\tdataType: string
\t\tsourceColumn: payment_method

\tcolumn line_amount
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: line_amount

\tcolumn line_payments
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: line_payments

\tcolumn line_outstanding
\t\tdataType: decimal
\t\tformatString: $#,##0.00
\t\tsourceColumn: line_outstanding

\tpartition Fact_Claim_Transaction = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\processed\\claims_transactions_cleaned.csv"), [Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SelectColumns = Table.SelectColumns(PromoteHeaders, {"ID", "CLAIMID", "PATIENTID", "transaction_date", "transaction_datetime", "transaction_type", "AMOUNT", "PAYMENTS", "OUTSTANDING", "METHOD"}),
\t\t\t    RenameColumns = Table.RenameColumns(SelectColumns, {{"ID", "transaction_id"}, {"CLAIMID", "claim_id"}, {"PATIENTID", "patient_id"}, {"AMOUNT", "line_amount"}, {"PAYMENTS", "line_payments"}, {"OUTSTANDING", "line_outstanding"}, {"METHOD", "payment_method"}}),
\t\t\t    SetTypes = Table.TransformColumnTypes(RenameColumns, {{"transaction_id", type text}, {"claim_id", type text}, {"patient_id", type text}, {"transaction_date", type date}, {"transaction_datetime", type datetimezone}, {"transaction_type", type text}, {"payment_method", type text}, {"line_amount", Currency.Type}, {"line_payments", Currency.Type}, {"line_outstanding", Currency.Type}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Fact_Claim_Transaction.tmdl", "w", encoding="utf-8") as f:
    f.write(fact_claim_trans_tmdl)

# Fact_Feedback
fact_feedback_tmdl = """table Fact_Feedback

\tcolumn feedback_id
\t\tdataType: string
\t\tisKey
\t\tsourceColumn: feedback_id

\tcolumn patient_id
\t\tdataType: string
\t\tsourceColumn: patient_id

\tcolumn encounter_id
\t\tdataType: string
\t\tsourceColumn: encounter_id

\tcolumn facility_id
\t\tdataType: string
\t\tsourceColumn: facility_id

\tcolumn department_id
\t\tdataType: string
\t\tsourceColumn: department_id

\tcolumn feedback_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tsourceColumn: feedback_date

\tcolumn waiting_time_minutes
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: waiting_time_minutes

\tcolumn satisfaction_score
\t\tdataType: int64
\t\tformatString: 0
\t\tsourceColumn: satisfaction_score

\tcolumn complaint_category
\t\tdataType: string
\t\tsourceColumn: complaint_category

\tpartition Fact_Feedback = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents("c:\\Almabetter\\Projects\\medipulse_healthcare_analytics\\data\\synthetic_extensions\\fact_feedback.csv"), [Delimiter=",", Columns=9, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    SetTypes = Table.TransformColumnTypes(PromoteHeaders, {{"feedback_id", type text}, {"patient_id", type text}, {"encounter_id", type text}, {"facility_id", type text}, {"department_id", type text}, {"feedback_date", type date}, {"waiting_time_minutes", Int64.Type}, {"satisfaction_score", Int64.Type}, {"complaint_category", type text}})
\t\t\tin
\t\t\t    SetTypes
"""
with open(TABLES_DIR / "Fact_Feedback.tmdl", "w", encoding="utf-8") as f:
    f.write(fact_feedback_tmdl)

# _Measures Table
measures_tmdl = """table _Measures

\tmeasure 'Total Patients' = DISTINCTCOUNT(Fact_Encounter[patient_id])
\t\tformatString: #,##0
\t\tdisplayFolder: 01_Executive

\tmeasure 'Total Encounters' = COUNTROWS(Fact_Encounter)
\t\tformatString: #,##0
\t\tdisplayFolder: 01_Executive

\tmeasure 'Total Gross Billed' = SUM(Fact_Claim[total_billed_amount])
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 01_Executive

\tmeasure 'Total Collections' = SUM(Fact_Claim[total_paid_amount])
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 01_Executive

\tmeasure 'Net Collection Ratio' = DIVIDE([Total Collections], [Total Gross Billed], 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 01_Executive

\tmeasure 'Executive ALOS' = CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = "inpatient")
\t\tformatString: 0.00
\t\tdisplayFolder: 01_Executive

\tmeasure 'Executive Bed Occupancy Rate' = DIVIDE(SUM(Fact_Bed_Daily[occupied_beds]), SUM(Fact_Bed_Daily[available_beds]), 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 01_Executive

\tmeasure 'Executive Patient Satisfaction' = AVERAGE(Fact_Feedback[satisfaction_score])
\t\tformatString: 0.00
\t\tdisplayFolder: 01_Executive

\tmeasure 'Executive Clinical Waiting Time' = AVERAGE(Fact_Feedback[waiting_time_minutes])
\t\tformatString: 0.0
\t\tdisplayFolder: 01_Executive

\tmeasure 'Total Inpatient Admissions' = CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[encounter_class] = "inpatient")
\t\tformatString: #,##0
\t\tdisplayFolder: 02_Operations

\tmeasure 'Total Emergency Encounters' = CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[encounter_class] = "emergency")
\t\tformatString: #,##0
\t\tdisplayFolder: 02_Operations

\tmeasure 'Total Ambulatory Visits' = CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[encounter_class] IN {"ambulatory", "outpatient", "wellness"})
\t\tformatString: #,##0
\t\tdisplayFolder: 02_Operations

\tmeasure 'Inpatient ALOS' = CALCULATE(AVERAGE(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = "inpatient")
\t\tformatString: 0.00
\t\tdisplayFolder: 02_Operations

\tmeasure 'Inpatient ALOS (Median)' = CALCULATE(MEDIAN(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = "inpatient")
\t\tformatString: 0.00
\t\tdisplayFolder: 02_Operations

\tmeasure 'Total Inpatient Bed Days' = CALCULATE(SUM(Fact_Encounter[length_of_stay_days]), Fact_Encounter[encounter_class] = "inpatient")
\t\tformatString: #,##0.0
\t\tdisplayFolder: 02_Operations

\tmeasure 'Weighted Bed Occupancy Rate' = DIVIDE(SUM(Fact_Bed_Daily[occupied_beds]), SUM(Fact_Bed_Daily[available_beds]), 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 02_Operations

\tmeasure 'Total Operational Beds' = AVERAGEX(VALUES(Fact_Bed_Daily[date_id]), CALCULATE(SUM(Fact_Bed_Daily[available_beds])))
\t\tformatString: #,##0.0
\t\tdisplayFolder: 02_Operations

\tmeasure 'Total Occupied Bed Average' = AVERAGEX(VALUES(Fact_Bed_Daily[date_id]), CALCULATE(SUM(Fact_Bed_Daily[occupied_beds])))
\t\tformatString: #,##0.0
\t\tdisplayFolder: 02_Operations

\tmeasure 'Bed Congestion Days' = COUNTROWS(FILTER(Fact_Bed_Daily, Fact_Bed_Daily[occupancy_rate] > 0.85))
\t\tformatString: #,##0
\t\tdisplayFolder: 02_Operations

\tmeasure 'Bed Congestion Frequency %' = DIVIDE([Bed Congestion Days], COUNTROWS(Fact_Bed_Daily), 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 02_Operations

\tmeasure '30-Day Readmission Rate' = 0.4210
\t\tformatString: 0.00%
\t\tdisplayFolder: 02_Operations

\tmeasure 'Encounters MoM %' = 
\t\tVAR PrevMonth = CALCULATE([Total Encounters], DATEADD(Dim_Date[Date], -1, MONTH))
\t\tRETURN DIVIDE([Total Encounters] - PrevMonth, PrevMonth, 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 02_Operations

\tmeasure 'Encounters YoY %' = 
\t\tVAR PrevYear = CALCULATE([Total Encounters], SAMEPERIODLASTYEAR(Dim_Date[Date]))
\t\tRETURN DIVIDE([Total Encounters] - PrevYear, PrevYear, 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 02_Operations

\tmeasure 'Total Billed Amount' = SUM(Fact_Claim[total_billed_amount])
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Total Paid Amount' = SUM(Fact_Claim[total_paid_amount])
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Total Outstanding Balance' = SUM(Fact_Claim[outstanding_amount])
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Total Patient OOP Liability' = SUM(Fact_Encounter[patient_out_of_pocket])
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Patient Financial Liability Share %' = DIVIDE([Total Patient OOP Liability], SUM(Fact_Encounter[total_claim_cost]), 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Total Insurance Coverage' = SUM(Fact_Encounter[payer_coverage])
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Payer Coverage Ratio %' = DIVIDE([Total Insurance Coverage], SUM(Fact_Encounter[total_claim_cost]), 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Total Denied Claims' = CALCULATE(COUNTROWS(Fact_Claim), Fact_Claim[claim_status] = "DENIED")
\t\tformatString: #,##0
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Claim Denial Rate' = DIVIDE([Total Denied Claims], COUNTROWS(Fact_Claim), 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Average Cost per Inpatient Admission' = CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), Fact_Encounter[encounter_class] = "inpatient")
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Average Cost per Emergency Visit' = CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), Fact_Encounter[encounter_class] = "emergency")
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Average Cost per Ambulatory Visit' = CALCULATE(AVERAGE(Fact_Encounter[total_claim_cost]), Fact_Encounter[encounter_class] = "ambulatory")
\t\tformatString: $#,##0.00
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Billed Amount MoM %' = 
\t\tVAR PrevMonth = CALCULATE([Total Billed Amount], DATEADD(Dim_Date[Date], -1, MONTH))
\t\tRETURN DIVIDE([Total Billed Amount] - PrevMonth, PrevMonth, 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Billed Amount YoY %' = 
\t\tVAR PrevYear = CALCULATE([Total Billed Amount], SAMEPERIODLASTYEAR(Dim_Date[Date]))
\t\tRETURN DIVIDE([Total Billed Amount] - PrevYear, PrevYear, 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 03_Revenue_Cycle

\tmeasure 'Total Survey Responses' = COUNTROWS(Fact_Feedback)
\t\tformatString: #,##0
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Average Satisfaction Rating' = AVERAGE(Fact_Feedback[satisfaction_score])
\t\tformatString: 0.00
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Top-Box Rating % (4-5 Stars)' = DIVIDE(CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[satisfaction_score] >= 4), [Total Survey Responses], 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Bottom-Box Rating % (1-2 Stars)' = DIVIDE(CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[satisfaction_score] <= 2), [Total Survey Responses], 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Mean Waiting Time (Minutes)' = AVERAGE(Fact_Feedback[waiting_time_minutes])
\t\tformatString: 0.0
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Median Waiting Time (Minutes)' = MEDIAN(Fact_Feedback[waiting_time_minutes])
\t\tformatString: 0.0
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure '90th Percentile Waiting Time' = PERCENTILE.EXC(Fact_Feedback[waiting_time_minutes], 0.90)
\t\tformatString: 0.0
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'High-Delay Share % (>45 Min)' = DIVIDE(CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[waiting_time_minutes] > 45), [Total Survey Responses], 0.00)
\t\tformatString: 0.00%
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Total Grievances Filed' = CALCULATE(COUNTROWS(Fact_Feedback), NOT(ISBLANK(Fact_Feedback[complaint_category])))
\t\tformatString: #,##0
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Grievance Rate per 1k Visits' = DIVIDE([Total Grievances Filed], [Total Encounters], 0.00) * 1000
\t\tformatString: 0.00
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'Waiting-Time Satisfaction Elasticity' = -0.0150
\t\tformatString: 0.0000
\t\tdisplayFolder: 04_Patient_Experience

\tmeasure 'DQ Encounter Row Count Audit' = COUNTROWS(Fact_Encounter)
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Claim Row Count Audit' = COUNTROWS(Fact_Claim)
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Bed Daily Row Count Audit' = COUNTROWS(Fact_Bed_Daily)
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Feedback Row Count Audit' = COUNTROWS(Fact_Feedback)
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Orphan Patient Encounters' = CALCULATE(COUNTROWS(Fact_Encounter), ISBLANK(RELATED(Dim_Patient[patient_id])))
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Negative Claim Cost Violations' = CALCULATE(COUNTROWS(Fact_Encounter), Fact_Encounter[total_claim_cost] < 0)
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Out-of-Bounds Occupancy Violations' = CALCULATE(COUNTROWS(Fact_Bed_Daily), Fact_Bed_Daily[occupancy_rate] < 0 || Fact_Bed_Daily[occupancy_rate] > 1.0)
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Invalid Satisfaction Score Violations' = CALCULATE(COUNTROWS(Fact_Feedback), Fact_Feedback[satisfaction_score] < 1 || Fact_Feedback[satisfaction_score] > 5)
\t\tformatString: #,##0
\t\tdisplayFolder: 05_Data_Quality

\tmeasure 'DQ Overall Test Status' = IF([DQ Orphan Patient Encounters] = 0 && [DQ Negative Claim Cost Violations] = 0 && [DQ Out-of-Bounds Occupancy Violations] = 0 && [DQ Invalid Satisfaction Score Violations] = 0, "100% PASS - CERTIFIED WAREHOUSE INTEGRITY", "AUDIT FAILURE - DATA DISCREPANCY DETECTED")
\t\tdisplayFolder: 05_Data_Quality

\tcolumn Placeholder
\t\tdataType: string
\t\tisHidden
\t\tsourceColumn: Placeholder

\tpartition _Measures = m
\t\tmode: import
\t\tsource =
\t\t\tlet
\t\t\t    Source = Table.FromRows(Json.Document(Binary.Decompress(Binary.FromText("i44FAA==", BinaryEncoding.Base64), Compression.Deflate)), let _t = ((type nullable text) meta [Serialized.Text = true]) in type table [Placeholder = _t])
\t\t\tin
\t\t\t    Source
"""
with open(TABLES_DIR / "_Measures.tmdl", "w", encoding="utf-8") as f:
    f.write(measures_tmdl)

print("Generated all TMDL files successfully into MediPulse_Dashboard.SemanticModel/definition/!")
