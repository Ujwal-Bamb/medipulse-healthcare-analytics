# MediPulse Healthcare Realism Assessment

**Audit Scope:** 30 CSV files (`data/raw/`, `data/processed/`, `data/synthetic_extensions/`), 443 total columns, 16 relationship integrity checks.  
**Data Sources:** Synthea synthetic EHR baseline (`seed` managed by Synthea) + deterministic synthetic operational extensions (`seed=42`).

## Domain-by-Domain Realism & Completeness Verdict

| Domain | Completeness | Realism | Verdict | Key Evidence |
| :--- | :--- | :--- | :--- | :--- |
| **Patient Domain** | High | Strong | **Portfolio-Ready** | `1,119` unique patients (`1,042` active `2016–2026`), complete demographics (`age` 0–110, mean `40.26`, `gender`, `race`, `ethnicity`, `city`, `state`, `zip_code`, `annual_income`). `death_date` and `maiden`/`suffix` are legitimately conditional. |
| **Clinical Domain** | High (raw) / Partial (Power BI) | Strong | **Under-Utilized** | `64,849` encounters (`1917–2026`, `48,397` in `2016–2026`), `829` inpatient stays (`420` in `2016–2026`). Raw clinical richness (`conditions.csv`, `procedures.csv`, `medications.csv`, `observations.csv`, `allergies.csv`, `careplans.csv`, `immunizations.csv`, `imaging_studies.csv`) exists in `data/raw/` but is **not loaded into Power BI**. |
| **Hospital Operations** | Partial | Moderate (Synthetic) | **Limited Coverage** | `798` `Dim_Facility` organizations (`724` with encounters, `74` inactive). `fact_bed_daily.csv` covers only **`3 / 798` facilities** (`5 / 6` `has_beds=True` departments; `DEP_OBGYN` excluded), `2024-01-01`–`2026-11-30` (`15,975` rows). Weighted occupancy = **`79.62%`** (`623,240 / 782,775`). No nurse/physician staffing schedules exist. |
| **Revenue Cycle** | High (volume) / Limited (RCM) | Low-Moderate (Baseline) | **Source Limitation** | `116,427` claim headers (`87,589` in `2016–2026`), `$163,173,915.20` all-time (`$133,440,149.27` in `2016–2026`). `total_billed_amount == total_paid_amount` (`$0.00` net difference), `0` denied claims, `0%` denial rate. **`8,511` null `PRIMARYPATIENTINSURANCEID` rows** represent uninsured/self-pay visits (handled in Power Query). |
| **Patient Experience** | Moderate (Synthetic) | Moderate | **Synthetic Only** | `6,500` surveys (`2023-01-02`–`2026-12-04`) across **`513 / 798` facilities (`64.3%`)** and all `10` departments. Mean satisfaction **`3.33 / 5`**, Top-Box (4–5★) **`52.78%`**, mean wait **`21.51 min`**. No free-text patient comments exist. |

## Why Specific Limitations Exist (Source vs. Pipeline)
1. **Only 3 facilities with bed snapshots:** Deliberate scope of the synthetic operational extension (`data/synthetic_extensions/bed_capacity.csv` + `fact_bed_daily.csv`, `seed=42`). **Not** a join or pipeline error. `DEP_OBGYN` has `has_beds=True` in `departments.csv` but zero generated rows in `fact_bed_daily.csv`.
2. **Zero denied claims & 100% settlement:** Native property of the **Synthea** generator (`claims_cleaned.csv`: `STATUS1='CLOSED'` for `116,308` claims, `'BILLED'` for `119` claims fully settled by `PAYMENT` transaction lines). **Not** a DAX error.
3. **Limited survey coverage (513 / 798 orgs, 2023–2026):** Intentional sampling window of `fact_feedback.csv` (`seed=42`).
4. **Long historical tail (1917–2015):** Authentic Synthea longitudinal records for older patients; not corrupted/placeholder dates. Default reporting windows (`2016–2026`, `2024–2026`, `2023–2026`) keep recent views readable while preserving 100% of history.
