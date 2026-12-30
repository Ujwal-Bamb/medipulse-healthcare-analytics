# MediPulse Data Recovery Opportunities

Based on the full 30-file, 443-column audit (`dataset_inventory.csv`, `column_completeness_report.csv`, `relationship_integrity_report.csv`), the following missing or unused fields can be legitimately recovered from existing files **without fabricating data**:

| Missing / Unused Gap | Recovery Source | Evidence & Method | Impact |
| :--- | :--- | :--- | :--- |
| **`Claim -> Primary Payer` null FKs (`8,511` rows)** | `data/processed/payers_cleaned.csv` | Already recovered in Power Query (`Fact_Claim.tmdl`) by mapping `null`/empty `PRIMARYPATIENTINSURANCEID` to the `NO_INSURANCE` payer UUID (`Self-Pay / Uninsured`). | Clean payer totals; `0` orphan payers. |
| **Clinical diagnosis & condition context** | `data/raw/conditions.csv` | Present in `data/raw/` with `PATIENT` + `ENCOUNTER` join keys. Load as a `Fact_Condition` or `Dim_Condition` table to enable diagnosis-based ALOS, readmission, and cost analysis. | High — unlocks clinical depth for Executive & Operations pages. |
| **Procedures & surgical volume** | `data/raw/procedures.csv` | Present in `data/raw/` linked by `ENCOUNTER` + `PATIENT`. | High — explains high-cost inpatient encounters. |
| **Medication utilization** | `data/raw/medications.csv` | Present in `data/raw/` linked by `ENCOUNTER` + `PATIENT` (includes `BASE_COST`, `TOTALCOST`, `DISPENSES`). | Medium-High — adds pharmacy cost analysis. |
| **Vital signs & labs** | `data/raw/observations.csv` | Present in `data/raw/` linked by `ENCOUNTER` + `PATIENT`. (Large file; filter to key clinical vitals/labs if loading into Power BI.) | Medium — supports clinical acuity stratification. |
| **Patient payer history** | `data/raw/payer_transitions.csv` | Present in `data/raw/` showing coverage start/end transitions by `PATIENT` + `PAYER`. | Medium — enables churn/coverage-gap analysis. |
| **Raw claim header statuses (`STATUS1`, `STATUS2`, `STATUSP`)** | `data/raw/claims.csv` | `119` claims have `STATUS1='BILLED'` while settled via transaction lines. Expose as documentation/audit notes rather than inventing denials. | Low — improves RCM transparency. |

## Non-Recoverable (Truly Empty in Source)
The following `16` columns are **100% empty in the raw Synthea exports** and cannot be recovered from existing files:
- `payers.csv` / `payers_cleaned.csv`: `ADDRESS`, `CITY`, `STATE_HEADQUARTERED`, `ZIP`, `PHONE` (10 columns across raw + processed)
- `claims.csv` / `claims_cleaned.csv`: `REFERRINGPROVIDERID` (2 columns across raw + processed)
- `claims_transactions.csv`: `MODIFIER1`, `MODIFIER2`, `LINENOTE` (3 columns)
- `allergies.csv`: `STOP` (1 column)
