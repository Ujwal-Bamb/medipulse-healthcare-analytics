# MediPulse Power BI Architecture: Data Model & Power Query Specifications

## 1. Enterprise Star Schema Architecture

The MediPulse analytical model is structured as a dimensional star schema designed to prevent Cartesian explosions, maintain referential integrity, and provide sub-second query performance across 1.4+ million records.

```mermaid
erDiagram
    Dim_Date ||--o{ Fact_Encounter : "start_date (Active)"
    Dim_Date ||--o{ Fact_Encounter : "stop_date (Inactive - USERELATIONSHIP)"
    Dim_Date ||--o{ Fact_Bed_Daily : "date_id (Active)"
    Dim_Date ||--o{ Fact_Claim : "service_date (Active)"
    Dim_Date ||--o{ Fact_Feedback : "feedback_date (Active)"
    Dim_Date ||--o{ Fact_Claim_Transaction : "transaction_date (Active)"

    Dim_Patient ||--o{ Fact_Encounter : "patient_id"
    Dim_Patient ||--o{ Fact_Claim : "patient_id"
    Dim_Patient ||--o{ Fact_Feedback : "patient_id"
    Dim_Patient ||--o{ Fact_Claim_Transaction : "patient_id"

    Dim_Facility ||--o{ Fact_Encounter : "facility_id (Active)"
    Dim_Facility ||--o{ Fact_Bed_Daily : "facility_id (Active)"
    Dim_Facility ||--o{ Fact_Feedback : "facility_id (Active)"
    Dim_Facility ||--o{ Dim_Provider : "facility_id (Inactive - USERELATIONSHIP)"

    Dim_Department ||--o{ Fact_Encounter : "department_id (Active)"
    Dim_Department ||--o{ Fact_Bed_Daily : "department_id (Active)"
    Dim_Department ||--o{ Fact_Feedback : "department_id (Active)"

    Dim_Provider ||--o{ Fact_Encounter : "provider_id (Active)"
    Dim_Provider ||--o{ Fact_Claim : "provider_id (Active)"

    Dim_Payer ||--o{ Fact_Encounter : "payer_id (Active)"
    Dim_Payer ||--o{ Fact_Claim : "primary_payer_id (Active)"

    Fact_Claim ||--o{ Fact_Claim_Transaction : "claim_id (Inactive - USERELATIONSHIP)"
```

---

## 2. Model Relationship Specifications

The production semantic model defines exactly 22 relationships across 6 dimensions and 5 fact tables. All dimension-to-fact relationships use `Single` cross-filter direction (`Dimension -> Fact`) to guarantee deterministic filter propagation without circular loops.

| Relationship Name | From Table (Child / Many `*`) | From Column (FK) | To Table (Parent / One `1`) | To Column (PK) | Cardinality | Cross Filter | State | Business & Analytical Purpose |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `Dim_Date_Fact_Encounter_Start` | `Fact_Encounter` | `start_date` | `Dim_Date` | `Date` | Many to 1 (`*:1`) | Single | **Active** | Primary chronological filter for clinical admissions and outpatient encounters. |
| `Dim_Date_Fact_Encounter_Stop` | `Fact_Encounter` | `stop_date` | `Dim_Date` | `Date` | Many to 1 (`*:1`) | Single | **Inactive** | Role-playing date activated via `USERELATIONSHIP` for discharge-date cohort analysis. |
| `Dim_Date_Fact_Bed_Daily` | `Fact_Bed_Daily` | `date_id` | `Dim_Date` | `Date` | Many to 1 (`*:1`) | Single | **Active** | Filters daily operational bed capacity and occupancy snapshots. |
| `Dim_Date_Fact_Claim` | `Fact_Claim` | `service_date` | `Dim_Date` | `Date` | Many to 1 (`*:1`) | Single | **Active** | Chronological filter for insurance claim service dates. |
| `Dim_Date_Fact_Feedback` | `Fact_Feedback` | `feedback_date` | `Dim_Date` | `Date` | Many to 1 (`*:1`) | Single | **Active** | Filters post-encounter patient satisfaction survey responses. |
| `Dim_Date_Fact_Claim_Transaction` | `Fact_Claim_Transaction` | `transaction_date` | `Dim_Date` | `Date` | Many to 1 (`*:1`) | Single | **Active** | Chronological filter for payment posting and transaction timestamps. |
| `Dim_Patient_Fact_Encounter` | `Fact_Encounter` | `patient_id` | `Dim_Patient` | `patient_id` | Many to 1 (`*:1`) | Single | **Active** | Slices clinical encounters by patient demographics, age group, and gender. |
| `Dim_Patient_Fact_Claim` | `Fact_Claim` | `patient_id` | `Dim_Patient` | `patient_id` | Many to 1 (`*:1`) | Single | **Active** | Slices insurance billing by patient attributes. |
| `Dim_Patient_Fact_Feedback` | `Fact_Feedback` | `patient_id` | `Dim_Patient` | `patient_id` | Many to 1 (`*:1`) | Single | **Active** | Connects patient experience ratings to demographic cohorts. |
| `Dim_Patient_Fact_Claim_Transaction` | `Fact_Claim_Transaction` | `patient_id` | `Dim_Patient` | `patient_id` | Many to 1 (`*:1`) | Single | **Active** | Allows patient-level drill-through into financial ledger transactions. |
| `Dim_Facility_Fact_Encounter` | `Fact_Encounter` | `facility_id` | `Dim_Facility` | `facility_id` | Many to 1 (`*:1`) | Single | **Active** | Slices patient volume across hospitals, health centers, and clinics (Primary active facility filter). |
| `Dim_Facility_Fact_Bed_Daily` | `Fact_Bed_Daily` | `facility_id` | `Dim_Facility` | `facility_id` | Many to 1 (`*:1`) | Single | **Active** | Filters staffed bed capacity and occupied census by hospital location. |
| `Dim_Facility_Fact_Feedback` | `Fact_Feedback` | `facility_id` | `Dim_Facility` | `facility_id` | Many to 1 (`*:1`) | Single | **Active** | Evaluates patient ratings and waiting times by healthcare facility. |
| `Dim_Facility_Dim_Provider` | `Dim_Provider` | `facility_id` | `Dim_Facility` | `facility_id` | Many to 1 (`*:1`) | Single | **Inactive** | Role-playing relationship (activated via `USERELATIONSHIP`). Kept inactive to eliminate ambiguous paths between `Dim_Facility` and `Fact_Encounter` (`Fact_Encounter`->`Dim_Facility` vs `Fact_Encounter`->`Dim_Provider`->`Dim_Facility`). |
| `Dim_Department_Fact_Encounter` | `Fact_Encounter` | `department_id` | `Dim_Department` | `department_id` | Many to 1 (`*:1`) | Single | **Active** | Slices encounters by clinical specialty (Cardiology, ICU, General Medicine). |
| `Dim_Department_Fact_Bed_Daily` | `Fact_Bed_Daily` | `department_id` | `Dim_Department` | `department_id` | Many to 1 (`*:1`) | Single | **Active** | Evaluates ward-level bed capacity and critical congestion events. |
| `Dim_Department_Fact_Feedback` | `Fact_Feedback` | `department_id` | `Dim_Department` | `department_id` | Many to 1 (`*:1`) | Single | **Active** | Slices satisfaction ratings and clinical delay by clinical unit. |
| `Dim_Provider_Fact_Encounter` | `Fact_Encounter` | `provider_id` | `Dim_Provider` | `provider_id` | Many to 1 (`*:1`) | Single | **Active** | Evaluates physician encounter workload and length of stay patterns. |
| `Dim_Provider_Fact_Claim` | `Fact_Claim` | `provider_id` | `Dim_Provider` | `provider_id` | Many to 1 (`*:1`) | Single | **Active** | Tracks gross billing and collections by rendering physician. |
| `Dim_Payer_Fact_Encounter` | `Fact_Encounter` | `payer_id` | `Dim_Payer` | `payer_id` | Many to 1 (`*:1`) | Single | **Active** | Tracks payer coverage proportions across clinical care settings. |
| `Dim_Payer_Fact_Claim` | `Fact_Claim` | `primary_payer_id` | `Dim_Payer` | `payer_id` | Many to 1 (`*:1`) | Single | **Active** | Evaluates billed charges, payments, and reimbursement yield by insurer. |
| `Fact_Claim_Fact_Claim_Transaction` | `Fact_Claim_Transaction` | `claim_id` | `Fact_Claim` | `claim_id` | Many to 1 (`*:1`) | Single | **Inactive** | Role-playing header-to-line relationship (activated via `USERELATIONSHIP`). Kept inactive to eliminate triangular multi-path ambiguity with conformed `Dim_Patient` and `Dim_Date` dimensions. |

### Architectural Guardrails & Grain Safety

1. **Fact-to-Fact Join Elimination (Encounter & Feedback):**
   In this star schema, `Fact_Feedback` links directly to conformed dimensions (`Dim_Patient`, `Dim_Facility`, `Dim_Department`, and `Dim_Date`). A direct relationship between `Fact_Encounter` and `Fact_Feedback` is intentionally omitted. Creating an active direct relationship between two fact tables that already share multiple conformed dimensions introduces cyclic ambiguity and multi-path filter propagation in the VertiPaq engine. Cross-domain analysis between encounters and feedback is performed cleanly through the conformed dimension attributes.

2. **Claim Transaction Fanout Guardrail:**
   `Fact_Claim_Transaction` contains 1,262,456 line events representing individual ledger postings (`CHARGE`, `PAYMENT`, `TRANSFERIN`, `TRANSFEROUT`).
   - Total un-filtered `AMOUNT` across transactions equals $198.19M because it sums both `CHARGE` ($163.17M) and `TRANSFERIN` balance transfers ($35.02M).
   - Evaluated at the `Fact_Claim` header grain, total gross billed charges equal **$163,173,915.20** and total claim payments (`TYPE = 'PAYMENT'`) equal **$163,173,915.20**.
   - Therefore, all executive and financial claim measures (`[Total Gross Billed]`, `[Total Claim Payments]`, `[Net Collection Ratio]`) are defined at the `Fact_Claim` grain. Note that `Total Claim Payments` reflects Synthea transaction-level payment postings matching gross charges rather than audited net cash collections after contractual write-offs. When reporting on `Fact_Claim_Transaction`, measures MUST filter explicitly by `transaction_type = "CHARGE"` or `transaction_type = "PAYMENT"` to prevent double-counting of ledger transfers.

3. **Role-Playing Date Architecture (`USERELATIONSHIP`):**
   `Fact_Encounter` possesses two temporal milestones: `start_date` (admission) and `stop_date` (discharge).
   - The primary relationship `Dim_Date[Date] -> Fact_Encounter[start_date]` is **Active**, filtering metrics by admission date.
   - The secondary relationship `Dim_Date[Date] -> Fact_Encounter[stop_date]` is **Inactive**.
   - Measures requiring discharge-date filtering (such as `[Total Inpatient Discharges]` or `[Inpatient ALOS (Discharge Date)]`) explicitly activate this path using DAX:
     ```dax
     CALCULATE(..., USERELATIONSHIP(Fact_Encounter[stop_date], Dim_Date[Date]))
     ```

4. **Single-Direction Filter Propagation:**
   All relationships enforce `Single` direction filtering (`Dimension -> Fact`). Bi-directional filtering is strictly disabled to prevent unintended filter context back-propagation across fact tables and eliminate ambiguous evaluation paths.

5. **Elimination of Ambiguous Filter Paths:**
   - **`Dim_Facility` to `Fact_Encounter`:** Because `Dim_Facility` directly filters `Fact_Encounter` (`facility_id`), keeping `Dim_Facility_Dim_Provider` active would create dual active filter paths (`Dim_Facility -> Fact_Encounter` and `Dim_Facility -> Dim_Provider -> Fact_Encounter`). Setting `Dim_Facility_Dim_Provider` to `isActive: false` ensures `Fact_Encounter` is filtered cleanly via the direct facility link, eliminating the ambiguous path error. Clinician-to-facility aggregations can be activated on-demand via `USERELATIONSHIP(Dim_Provider[facility_id], Dim_Facility[facility_id])`.
   - **`Fact_Claim_Transaction` to Conformed Dimensions:** `Fact_Claim_Transaction` links directly to `Dim_Date` (`transaction_date`) and `Dim_Patient` (`patient_id`). Setting `Fact_Claim_Fact_Claim_Transaction` (`claim_id`) to `isActive: false` eliminates triangular multi-path conflicts between claim headers, transaction posting dates, and patient dimensions.

---

## 3. Data Source Connection Options

### Option A: Local CSV Loading (Default & Verified)
Load directly from the project directory paths:
- Processed folder: `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\`
- Synthetic extensions folder: `c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\`

### Option B: PostgreSQL Relational Warehouse Loading
Once credentials are provided in the environment or `.env` (`PGPASSWORD`):
1. In Power BI Desktop: **Get Data** -> **PostgreSQL database**.
2. **Server:** `localhost:5432`
3. **Database:** `medipulse`
4. **Data Connectivity mode:** `Import`
5. **SQL Statement:** Select from schema `medipulse` (e.g., `SELECT * FROM medipulse.dim_patient;`).
6. Enter credentials: User `postgres`, Password `<your_password>`.

---

## 4. Power Query (`M`) Extraction & Transformation Scripts

### Script 1: `Dim_Date` (Master Calendar Table)
In Power BI Desktop, open Power Query Editor -> **New Source** -> **Blank Query** -> **Advanced Editor**, paste:

```powerquery
let
    // Define analytical date boundary (1917 to 2026 to cover 100% of historical encounters and claims without blank dates)
    StartDate = #date(1917, 1, 1),
    EndDate = #date(2026, 12, 31),
    DayCount = Duration.Days(Duration.From(EndDate - StartDate)) + 1,
    DateList = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
    TableFromList = Table.FromList(DateList, Splitter.SplitByNothing(), {"Date"}, null, ExtraValues.Error),
    SetDateType = Table.TransformColumnTypes(TableFromList, {{"Date", type date}}),
    
    // Calendar Attributes
    AddYear = Table.AddColumn(SetDateType, "Year", each Date.Year([Date]), Int64.Type),
    AddQuarter = Table.AddColumn(AddYear, "Quarter Number", each Date.QuarterOfYear([Date]), Int64.Type),
    AddQuarterName = Table.AddColumn(AddQuarter, "Quarter", each "Q" & Text.From([Quarter Number]), type text),
    AddYearQuarter = Table.AddColumn(AddQuarterName, "Year Quarter", each Text.From([Year]) & "-Q" & Text.From([Quarter Number]), type text),
    AddMonthNum = Table.AddColumn(AddYearQuarter, "Month Number", each Date.Month([Date]), Int64.Type),
    AddMonthName = Table.AddColumn(AddMonthNum, "Month", each Date.MonthName([Date]), type text),
    AddMonthShort = Table.AddColumn(AddMonthName, "Month Short", each Date.ToText([Date], "MMM"), type text),
    AddYearMonth = Table.AddColumn(AddMonthShort, "Year Month", each Date.ToText([Date], "yyyy-MM"), type text),
    AddYearMonthSort = Table.AddColumn(AddYearMonth, "Year Month Sort", each [Year] * 100 + [Month Number], Int64.Type),
    AddWeekNum = Table.AddColumn(AddYearMonthSort, "Week of Year", each Date.WeekOfYear([Date]), Int64.Type),
    AddDayOfMonth = Table.AddColumn(AddWeekNum, "Day of Month", each Date.Day([Date]), Int64.Type),
    AddDayOfWeek = Table.AddColumn(AddDayOfMonth, "Day of Week Number", each Date.DayOfWeek([Date], Day.Monday) + 1, Int64.Type),
    AddDayName = Table.AddColumn(AddDayOfWeek, "Day of Week", each Date.DayOfWeekName([Date]), type text),
    AddIsWeekend = Table.AddColumn(AddDayName, "Is Weekend", each if [Day of Week Number] >= 6 then true else false, type logical),
    AddIsCurrentYear = Table.AddColumn(AddIsWeekend, "Is Current Year", each if [Year] = Date.Year(DateTime.Date(DateTime.LocalNow())) then true else false, type logical)
in
    AddIsCurrentYear
```

*Note in Power BI Desktop:* Select column `Month` -> **Sort by column** -> `Month Number`. Select `Month Short` -> **Sort by column** -> `Month Number`. Select `Year Month` -> **Sort by column** -> `Year Month Sort`. Mark table as **Date Table** using `Date`.

---

### Script 2: `Dim_Patient`
In Power Query, connect to CSV: `data/processed/patients_cleaned.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\patients_cleaned.csv"), [Delimiter=",", Columns=38, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SelectColumns = Table.SelectColumns(PromoteHeaders, {
        "Id", "birth_date", "death_date", "is_deceased", "gender", 
        "race", "ethnicity", "age", "age_group", "CITY", "STATE", "COUNTY", "ZIP", "LAT", "LON",
        "HEALTHCARE_EXPENSES", "HEALTHCARE_COVERAGE", "INCOME"
    }),
    RenameColumns = Table.RenameColumns(SelectColumns, {
        {"Id", "patient_id"},
        {"CITY", "city"},
        {"STATE", "state"},
        {"COUNTY", "county"},
        {"ZIP", "zip_code"},
        {"LAT", "latitude"},
        {"LON", "longitude"},
        {"HEALTHCARE_EXPENSES", "total_healthcare_expenses"},
        {"HEALTHCARE_COVERAGE", "total_healthcare_coverage"},
        {"INCOME", "annual_income"}
    }),
    SetTypes = Table.TransformColumnTypes(RenameColumns, {
        {"patient_id", type text},
        {"birth_date", type date},
        {"death_date", type date},
        {"is_deceased", Int64.Type},
        {"gender", type text},
        {"race", type text},
        {"ethnicity", type text},
        {"age", Int64.Type},
        {"age_group", type text},
        {"city", type text},
        {"state", type text},
        {"county", type text},
        {"zip_code", type text},
        {"latitude", type number},
        {"longitude", type number},
        {"total_healthcare_expenses", Currency.Type},
        {"total_healthcare_coverage", Currency.Type},
        {"annual_income", Currency.Type}
    })
in
    SetTypes
```

---

### Script 3: `Dim_Facility`
In Power Query, connect to CSV: `data/processed/organizations_cleaned.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\organizations_cleaned.csv"), [Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "NAME", "CITY", "STATE", "ZIP", "LAT", "LON"}),
    RenameColumns = Table.RenameColumns(SelectColumns, {
        {"Id", "facility_id"},
        {"NAME", "facility_name"},
        {"CITY", "city"},
        {"STATE", "state"},
        {"ZIP", "zip_code"},
        {"LAT", "latitude"},
        {"LON", "longitude"}
    }),
    SetTypes = Table.TransformColumnTypes(RenameColumns, {
        {"facility_id", type text},
        {"facility_name", type text},
        {"city", type text},
        {"state", type text},
        {"zip_code", type text},
        {"latitude", type number},
        {"longitude", type number}
    })
in
    SetTypes
```

---

### Script 4: `Dim_Provider`
In Power Query, connect to CSV: `data/processed/providers_cleaned.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\providers_cleaned.csv"), [Delimiter=",", Columns=14, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "ORGANIZATION", "NAME", "GENDER", "SPECIALITY", "CITY", "STATE", "ZIP", "NPI"}),
    RenameColumns = Table.RenameColumns(SelectColumns, {
        {"Id", "provider_id"},
        {"ORGANIZATION", "facility_id"},
        {"NAME", "provider_name"},
        {"GENDER", "gender"},
        {"SPECIALITY", "specialty"},
        {"CITY", "city"},
        {"STATE", "state"},
        {"ZIP", "zip_code"},
        {"NPI", "npi_number"}
    }),
    SetTypes = Table.TransformColumnTypes(RenameColumns, {
        {"provider_id", type text},
        {"facility_id", type text},
        {"provider_name", type text},
        {"gender", type text},
        {"specialty", type text},
        {"city", type text},
        {"state", type text},
        {"zip_code", type text},
        {"npi_number", type text}
    })
in
    SetTypes
```

---

### Script 5: `Dim_Payer`
In Power Query, connect to CSV: `data/processed/payers_cleaned.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\payers_cleaned.csv"), [Delimiter=",", Columns=22, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SelectColumns = Table.SelectColumns(PromoteHeaders, {"Id", "NAME", "OWNERSHIP", "AMOUNT_COVERED", "AMOUNT_UNCOVERED", "REVENUE", "UNIQUE_CUSTOMERS"}),
    RenameColumns = Table.RenameColumns(SelectColumns, {
        {"Id", "payer_id"},
        {"NAME", "payer_name"},
        {"OWNERSHIP", "ownership_type"},
        {"AMOUNT_COVERED", "total_amount_covered"},
        {"AMOUNT_UNCOVERED", "total_amount_uncovered"},
        {"REVENUE", "total_payer_revenue"},
        {"UNIQUE_CUSTOMERS", "unique_covered_members"}
    }),
    ReplaceNoInsurance = Table.ReplaceValue(RenameColumns, "NO_INSURANCE", "Self-Pay / Uninsured", Replacer.ReplaceText, {"payer_name"}),
    ReplaceNoInsuranceOwn = Table.ReplaceValue(ReplaceNoInsurance, "NO_INSURANCE", "Self-Pay", Replacer.ReplaceText, {"ownership_type"}),
    AddTop6Group = Table.AddColumn(ReplaceNoInsuranceOwn, "payer_group_top6", each if List.Contains({"Medicare", "Humana", "Medicaid", "Blue Cross Blue Shield", "UnitedHealthcare", "Self-Pay / Uninsured"}, [payer_name]) then [payer_name] else "Other Commercial & Dual Plans", type text),
    AddTop6Sort = Table.AddColumn(AddTop6Group, "payer_group_top6_sort", each if [payer_group_top6] = "Medicare" then 1 else if [payer_group_top6] = "Humana" then 2 else if [payer_group_top6] = "Medicaid" then 3 else if [payer_group_top6] = "Blue Cross Blue Shield" then 4 else if [payer_group_top6] = "UnitedHealthcare" then 5 else if [payer_group_top6] = "Self-Pay / Uninsured" then 6 else 7, Int64.Type),
    SetTypes = Table.TransformColumnTypes(AddTop6Sort, {
        {"payer_id", type text},
        {"payer_name", type text},
        {"ownership_type", type text},
        {"total_amount_covered", Currency.Type},
        {"total_amount_uncovered", Currency.Type},
        {"total_payer_revenue", Currency.Type},
        {"unique_covered_members", Int64.Type},
        {"payer_group_top6", type text},
        {"payer_group_top6_sort", Int64.Type}
    })
in
    SetTypes
```

---

### Script 6: `Dim_Department`
In Power Query, connect to CSV: `data/synthetic_extensions/departments.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\departments.csv"), [Delimiter=",", Columns=4, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SetTypes = Table.TransformColumnTypes(PromoteHeaders, {
        {"department_id", type text},
        {"department_name", type text},
        {"division", type text},
        {"has_beds", type logical}
    })
in
    SetTypes
```

---

### Script 7: `Fact_Encounter`
In Power Query, connect to CSV: `data/processed/encounters_cleaned.csv`, merge with `encounter_department_mapping.csv` to inject `department_id`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\encounters_cleaned.csv"), [Delimiter=",", Columns=22, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    // Ingest and merge department mapping
    DeptMapSource = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\encounter_department_mapping.csv"), [Delimiter=",", Columns=2, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    DeptMapPromote = Table.PromoteHeaders(DeptMapSource, [PromoteAllScalars=true]),
    MergeDept = Table.NestedJoin(PromoteHeaders, {"Id"}, DeptMapPromote, {"encounter_id"}, "DeptMap", JoinKind.LeftOuter),
    ExpandDept = Table.ExpandTableColumn(MergeDept, "DeptMap", {"department_id"}, {"department_id"}),
    
    // Select & Rename
    SelectColumns = Table.SelectColumns(ExpandDept, {
        "Id", "PATIENT", "ORGANIZATION", "PROVIDER", "PAYER", "department_id",
        "encounter_date", "start_datetime", "stop_datetime",
        "encounter_class", "CODE", "DESCRIPTION",
        "BASE_ENCOUNTER_COST", "TOTAL_CLAIM_COST", "PAYER_COVERAGE", "patient_out_of_pocket",
        "length_of_stay_hours", "length_of_stay_days"
    }),
    RenameColumns = Table.RenameColumns(SelectColumns, {
        {"Id", "encounter_id"},
        {"PATIENT", "patient_id"},
        {"ORGANIZATION", "facility_id"},
        {"PROVIDER", "provider_id"},
        {"PAYER", "payer_id"},
        {"encounter_date", "start_date"},
        {"CODE", "encounter_code"},
        {"DESCRIPTION", "encounter_description"},
        {"BASE_ENCOUNTER_COST", "base_encounter_cost"},
        {"TOTAL_CLAIM_COST", "total_claim_cost"},
        {"PAYER_COVERAGE", "payer_coverage"}
    }),
    
    // Derive Stop Date for inactive relationship and Care Setting groups
    AddStopDate = Table.AddColumn(RenameColumns, "stop_date", each Date.From(DateTimeZone.From([stop_datetime])), type date),
    AddClassGroup = Table.AddColumn(AddStopDate, "encounter_class_group", each if [encounter_class] = "ambulatory" then "Ambulatory" else if [encounter_class] = "wellness" then "Wellness" else if [encounter_class] = "outpatient" then "Outpatient" else if [encounter_class] = "urgentcare" then "Urgent Care" else if [encounter_class] = "emergency" then "Emergency" else if [encounter_class] = "inpatient" then "Inpatient" else "Other (Home/SNF/Hospice/Virtual)", type text),
    AddClassGroupSort = Table.AddColumn(AddClassGroup, "encounter_class_group_sort", each if [encounter_class] = "ambulatory" then 1 else if [encounter_class] = "wellness" then 2 else if [encounter_class] = "outpatient" then 3 else if [encounter_class] = "urgentcare" then 4 else if [encounter_class] = "emergency" then 5 else if [encounter_class] = "inpatient" then 6 else 7, Int64.Type),
    
    SetTypes = Table.TransformColumnTypes(AddClassGroupSort, {
        {"encounter_id", type text},
        {"patient_id", type text},
        {"facility_id", type text},
        {"provider_id", type text},
        {"payer_id", type text},
        {"department_id", type text},
        {"start_date", type date},
        {"stop_date", type date},
        {"start_datetime", type datetimezone},
        {"stop_datetime", type datetimezone},
        {"encounter_class", type text},
        {"encounter_code", type text},
        {"encounter_description", type text},
        {"base_encounter_cost", Currency.Type},
        {"total_claim_cost", Currency.Type},
        {"payer_coverage", Currency.Type},
        {"patient_out_of_pocket", Currency.Type},
        {"length_of_stay_hours", type number},
        {"length_of_stay_days", type number},
        {"encounter_class_group", type text},
        {"encounter_class_group_sort", Int64.Type}
    })
in
    SetTypes
```

---

### Script 8: `Fact_Bed_Daily`
In Power Query, connect to CSV: `data/synthetic_extensions/fact_bed_daily.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\fact_bed_daily.csv"), [Delimiter=",", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    AddBedDailyId = Table.AddColumn(PromoteHeaders, "bed_daily_id", each [date_id] & "_" & [facility_id] & "_" & [department_id], type text),
    SetTypes = Table.TransformColumnTypes(AddBedDailyId, {
        {"bed_daily_id", type text},
        {"date_id", type date},
        {"facility_id", type text},
        {"department_id", type text},
        {"available_beds", Int64.Type},
        {"occupied_beds", Int64.Type},
        {"occupancy_rate", type number}
    })
in
    SetTypes
```

---

### Script 9: `Fact_Claim`
In Power Query, connect to CSV: `data/processed/claims_cleaned.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\claims_cleaned.csv"), [Delimiter=",", Columns=40, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SelectColumns = Table.SelectColumns(PromoteHeaders, {
        "Id", "PATIENTID", "PROVIDERID", "PRIMARYPATIENTINSURANCEID",
        "claim_date", "service_datetime", "claim_status",
        "total_billed_amount", "total_paid_amount", "outstanding_amount"
    }),
    RenameColumns = Table.RenameColumns(SelectColumns, {
        {"Id", "claim_id"},
        {"PATIENTID", "patient_id"},
        {"PROVIDERID", "provider_id"},
        {"PRIMARYPATIENTINSURANCEID", "primary_payer_id"},
        {"claim_date", "service_date"}
    }),
    ReplaceNullPayer = Table.ReplaceValue(RenameColumns, null, "e03e23c9-4df1-3eb6-a62d-f70f02301496", Replacer.ReplaceValue, {"primary_payer_id"}),
    ReplaceBlankPayer = Table.ReplaceValue(ReplaceNullPayer, "", "e03e23c9-4df1-3eb6-a62d-f70f02301496", Replacer.ReplaceValue, {"primary_payer_id"}),
    SetTypes = Table.TransformColumnTypes(ReplaceBlankPayer, {
        {"claim_id", type text},
        {"patient_id", type text},
        {"provider_id", type text},
        {"primary_payer_id", type text},
        {"service_date", type date},
        {"service_datetime", type datetimezone},
        {"claim_status", type text},
        {"total_billed_amount", Currency.Type},
        {"total_paid_amount", Currency.Type},
        {"outstanding_amount", Currency.Type}
    }),
    RoundBilled = Table.TransformColumns(SetTypes, {{"total_billed_amount", each Number.Round(_, 2), Currency.Type}, {"total_paid_amount", each Number.Round(_, 2), Currency.Type}}),
    CleanOutstanding = Table.TransformColumns(RoundBilled, {{"outstanding_amount", each Number.Round(_, 2), Currency.Type}}),
    FixFloatStatus = Table.ReplaceValue(CleanOutstanding, each [claim_status], each if Number.Round([total_billed_amount] - [total_paid_amount], 2) <= 0.01 and [total_billed_amount] > 0 then "PAID" else [claim_status], Replacer.ReplaceValue, {"claim_status"})
in
    FixFloatStatus
```

---

### Script 10: `Fact_Claim_Transaction`
In Power Query, connect to CSV: `data/processed/claims_transactions_cleaned.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\processed\claims_transactions_cleaned.csv"), [Delimiter=",", Columns=12, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    SelectColumns = Table.SelectColumns(PromoteHeaders, {
        "ID", "CLAIMID", "PATIENTID", "transaction_date", "transaction_datetime",
        "transaction_type", "AMOUNT", "PAYMENTS", "OUTSTANDING", "METHOD"
    }),
    RenameColumns = Table.RenameColumns(SelectColumns, {
        {"ID", "transaction_id"},
        {"CLAIMID", "claim_id"},
        {"PATIENTID", "patient_id"},
        {"AMOUNT", "line_amount"},
        {"PAYMENTS", "line_payments"},
        {"OUTSTANDING", "line_outstanding"},
        {"METHOD", "payment_method"}
    }),
    SetTypes = Table.TransformColumnTypes(RenameColumns, {
        {"transaction_id", type text},
        {"claim_id", type text},
        {"patient_id", type text},
        {"transaction_date", type date},
        {"transaction_datetime", type datetimezone},
        {"transaction_type", type text},
        {"payment_method", type text},
        {"line_amount", Currency.Type},
        {"line_payments", Currency.Type},
        {"line_outstanding", Currency.Type}
    })
in
    SetTypes
```

---

### Script 11: `Fact_Feedback`
In Power Query, connect to CSV: `data/synthetic_extensions/fact_feedback.csv`:

```powerquery
let
    Source = Csv.Document(File.Contents("c:\Almabetter\Projects\medipulse_healthcare_analytics\data\synthetic_extensions\fact_feedback.csv"), [Delimiter=",", Columns=9, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ReplaceNone = Table.ReplaceValue(PromoteHeaders, "None", "No Grievance", Replacer.ReplaceValue, {"complaint_category"}),
    ReplaceNull = Table.ReplaceValue(ReplaceNone, "", "No Grievance", Replacer.ReplaceValue, {"complaint_category"}),
    ReplaceTrueNull = Table.ReplaceValue(ReplaceNull, null, "No Grievance", Replacer.ReplaceValue, {"complaint_category"}),
    SetTypes = Table.TransformColumnTypes(ReplaceTrueNull, {
        {"feedback_id", type text},
        {"patient_id", type text},
        {"encounter_id", type text},
        {"facility_id", type text},
        {"department_id", type text},
        {"feedback_date", type date},
        {"waiting_time_minutes", Int64.Type},
        {"satisfaction_score", Int64.Type},
        {"complaint_category", type text}
    }),
    AddRatingLabel = Table.AddColumn(SetTypes, "satisfaction_rating_label", each if [satisfaction_score] = 1 then "1 Star" else Text.From([satisfaction_score]) & " Stars", type text)
in
    AddRatingLabel
```
