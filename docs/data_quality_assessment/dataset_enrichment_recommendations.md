# MediPulse Dataset Enrichment Recommendations

To elevate MediPulse from a strong baseline analytics portfolio project to an **enterprise-grade hospital intelligence platform**, the following legitimate datasets are recommended (prioritized by analytical impact):

| Priority | Proposed Dataset | Grain | Required Join Keys | Key Columns | Source Type | Feasibility |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Synthea Clinical Pack (`conditions`, `procedures`, `medications`)** | One row per event | `patient_id`, `encounter_id` | `CODE`, `DESCRIPTION`, `START`, `STOP`, `BASE_COST`, `TOTALCOST` | **Already in `data/raw/`** (real Synthea) | **Immediate** — zero external download needed. |
| **2** | **Expanded Bed Capacity & `DEP_OBGYN` Extension** | One row per `date_id × facility_id × department_id` | `facility_id`, `department_id`, `date_id` | `available_beds`, `occupied_beds`, `occupancy_rate` | **Synthetic** (clearly labeled, `seed=42`) | **High** — extend from `3` to all `111` inpatient orgs + include `DEP_OBGYN`. |
| **3** | **Claim Denial & Adjudication Events** | One row per claim adjudication event | `claim_id`, `payer_id`, `service_date` | `adjudication_status` (`PAID`/`DENIED`/`PARTIAL`/`PENDING`), `denial_reason_code`, `allowed_amount`, `write_off_amount` | **Synthetic RCM extension** or CMS public benchmarks | **High** — unlocks real denial-management analytics (must be clearly separated from raw Synthea!). |
| **4** | **Nurse & Physician Staffing Schedule** | One row per `date_id × facility_id × department_id × shift` | `facility_id`, `department_id`, `date_id` | `scheduled_nurses`, `worked_hours`, `overtime_hours`, `patient_to_nurse_ratio` | **Synthetic** (calibrated to CMS/AHRQ benchmarks) | **Medium** — unlocks staffing vs. wait time & readmission analysis. |
| **5** | **CMS Hospital Compare / Public Quality Benchmarks** | One row per facility × measure | `facility_name` / CCN crosswalk | National ALOS, 30-day readmission benchmark, HCAHPS star ratings | **Public open data** (CMS.gov) | **Medium** — provides realistic external benchmarks without fabricating targets. |

> **Governance Rule:** Any newly generated synthetic records **must** reside in `data/synthetic_extensions/`, use a fixed deterministic seed (`seed=42`), reference existing `Dim_Facility`/`Dim_Department`/`Fact_Encounter` keys, and be **explicitly labeled as synthetic** in the dashboard and documentation. Never mix fabricated denials/comments with raw Synthea records silently.
