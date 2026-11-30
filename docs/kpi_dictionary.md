# MediPulse: Enterprise KPI Dictionary & Metric Catalog
## Standardized Metric Definitions for Hospital Operations, Revenue Cycle & Patient Experience

### Metric Catalog Summary Matrix

| Metric ID | KPI Name | Domain | Unit | Entity Grain | Benchmark Target | Verified Baseline |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **KPI-01** | Inpatient Average Length of Stay (ALOS) | Operations | Days | Inpatient Encounter | 4.0 - 5.0 days | **4.68 days** |
| **KPI-02** | Weighted Bed Occupancy Rate (BOR) | Operations | % | Daily Facility-Department | 75.0% - 82.0% | **79.62%** |
| **KPI-03** | Mean Clinical Waiting Time | Experience | Minutes | Survey Response | < 30 minutes | **21.5 minutes** |
| **KPI-04** | 30-Day Acute Readmission Rate | Operations | % | Patient Encounter Sequence | < 12.0% | **42.10% (Acute visits)** |
| **KPI-05** | Daily Patient Encounter Throughput | Operations | Visits/Day | Calendar Date | Longitudinal Growth | **17.8 encounters/day** |
| **KPI-06** | Net Collection Ratio (NCR) | Revenue | % | Claim Header | 95.0% - 98.0% | **100.00% (Settled sample)** |
| **KPI-07** | Initial Claim Denial Rate | Revenue | % | Claim Header | < 5.0% | **0.00% (Baseline Synthea)** |
| **KPI-08** | Patient Financial Liability Share | Revenue | % | Encounter | < 15.0% | **18.42%** |
| **KPI-09** | Patient Satisfaction Index (PSI) | Experience | Stars (1-5) | Survey Response | >= 4.00 stars | **3.33 stars** |
| **KPI-10** | Waiting-Time Rating Elasticity | Experience | Stars/Min | Survey Response | $\beta > -0.010$ | **-0.015 stars/min** |

---

### Detailed KPI Specifications

#### KPI-01: Inpatient Average Length of Stay (ALOS)
- **Clinical Definition:** The average number of days that an admitted patient occupies an inpatient acute hospital bed from admission to formal discharge.
- **Formula:**
  $$\text{ALOS} = \frac{\sum (\text{stop\_datetime} - \text{start\_datetime})_{\text{inpatient}}}{\text{Total Closed Inpatient Discharges}}$$
- **Numerator:** Sum of inpatient hospital days across closed inpatient encounters.
- **Denominator:** Count of closed inpatient encounters.
- **Unit:** Days (numeric, 2 decimal places).
- **Entity Grain:** `fact_encounter` (Filtered where `encounter_class = 'inpatient'`).
- **Source Lineage:** `encounters_cleaned.csv` (`start_datetime`, `stop_datetime`, `encounter_class`, `length_of_stay_days`).
- **Filters:** `encounter_class = 'inpatient'` AND `length_of_stay_days > 0`.
- **Target Benchmark:** 4.0 to 5.0 days (AHRQ / CMS National Inpatient Average).
- **Business Interpretation:** Direct indicator of bed capacity utilization and clinical pathway efficiency. Reductions in ALOS free hospital beds for elective surgical admissions.
- **Limitations:** Does not adjust for Case Mix Index (CMI) or clinical patient comorbidity tiers.

#### KPI-02: Weighted Bed Occupancy Rate (BOR)
- **Clinical Definition:** The percentage of staffed, operational acute beds occupied by active inpatients on a daily snapshot basis.
- **Formula:**
  $$\text{BOR} = \frac{\sum_{\text{days, units}} \text{occupied\_beds}}{\sum_{\text{days, units}} \text{available\_beds}} \times 100$$
- **Numerator:** Total daily occupied bed days across selected facilities and units.
- **Denominator:** Total daily available staffed bed capacity across selected facilities and units.
- **Unit:** Percentage (%).
- **Entity Grain:** `fact_bed_daily` (Composite key: `date_id + facility_id + department_id`).
- **Source Lineage:** `fact_bed_daily.csv` (`occupied_beds`, `available_beds`, `occupancy_rate`).
- **Filters:** Operational active units (`has_beds = TRUE`).
- **Target Benchmark:** 75.0% to 82.0% (Operational Safety Standard; >85% induces ED boarding).
- **Business Interpretation:** Critical metric of facility capacity safety. High values indicate imminent gridlock; low values indicate underutilized capital assets.
- **Limitations:** Pre-aggregated daily snapshots do not measure intra-day bed turnover or boarding queue delays.

#### KPI-03: Mean Clinical Waiting Time
- **Clinical Definition:** Average time in minutes elapsed from patient arrival at the clinical facility until initial evaluation by a healthcare provider.
- **Formula:**
  $$\text{Mean Wait Time} = \frac{\sum \text{waiting\_time\_minutes}}{\text{Total Surveyed Encounters}}$$
- **Numerator:** Sum of patient waiting time in minutes.
- **Denominator:** Total completed feedback records with recorded waiting time.
- **Unit:** Minutes.
- **Entity Grain:** `fact_feedback` (`feedback_id`).
- **Source Lineage:** `fact_feedback.csv` (`waiting_time_minutes`).
- **Filters:** Surveys with `waiting_time_minutes >= 0`.
- **Target Benchmark:** < 30.0 minutes for scheduled clinics; < 45.0 minutes for emergency triage.
- **Business Interpretation:** Primary operational driver of patient satisfaction and clinic walkout rates.
- **Limitations:** Relies on survey-sampled encounters rather than automated RFID/electronic check-in timestamps.

#### KPI-04: 30-Day Acute Readmission Rate
- **Clinical Definition:** Percentage of acute encounters where the patient has a preceding acute hospital discharge within the past 30 calendar days.
- **Formula:**
  $$\text{Readmission Rate} = \frac{\text{Acute Visits with Prior Visit } \in [1, 30] \text{ Days}}{\text{Total Indexed Acute Discharges}} \times 100$$
- **Numerator:** Count of acute encounters occurring 1 to 30 days after a prior encounter.
- **Denominator:** Total eligible acute discharges.
- **Unit:** Percentage (%).
- **Entity Grain:** `fact_encounter` (Patient longitudinal sequence).
- **Source Lineage:** `encounters_cleaned.csv` (`PATIENT`, `start_datetime`, `encounter_class`).
- **Filters:** `encounter_class IN ('emergency', 'inpatient', 'urgentcare')`.
- **Target Benchmark:** < 12.0% (CMS HRRP Benchmark).
- **Business Interpretation:** Key barometer of post-discharge care coordination and outpatient treatment adherence.
- **Limitations:** Synthea multi-visit simulation does not differentiate planned elective readmissions from unplanned emergency readmissions.

#### KPI-05: Daily Encounter Throughput Velocity
- **Clinical Definition:** Average number of patient encounters managed across the hospital network per calendar day.
- **Formula:**
  $$\text{Throughput Velocity} = \frac{\text{Total Encounters}}{\text{Total Calendar Days in Window}}$$
- **Numerator:** Total completed encounters.
- **Denominator:** Distinct calendar days spanning the observation window.
- **Unit:** Encounters per Day.
- **Entity Grain:** Enterprise-level aggregate.
- **Source Lineage:** `encounters_cleaned.csv` (`start_datetime`).
- **Target Benchmark:** Trajectory aligns with regional demographic expansion.
- **Business Interpretation:** Measures network utilization, provider productivity, and clinical volume growth.

#### KPI-06: Net Collection Ratio (NCR)
- **Financial Definition:** The percentage of gross submitted charges realized as collected payments from payers and patients.
- **Formula:**
  $$\text{NCR} = \frac{\sum \text{total\_paid\_amount}}{\sum \text{total\_billed\_amount}} \times 100$$
- **Numerator:** Aggregate cash receipts from payers and patients.
- **Denominator:** Total gross submitted claim charges.
- **Unit:** Percentage (%).
- **Entity Grain:** `fact_claim` (`claim_id`).
- **Source Lineage:** `claims_cleaned.csv` (`total_billed_amount`, `total_paid_amount`).
- **Filters:** Claims with `total_billed_amount > 0`.
- **Target Benchmark:** 95.0% to 98.0% of net collectible revenue.
- **Business Interpretation:** Fundamental metric of revenue cycle financial recovery.
- **Limitations:** Reflects chargemaster rates rather than contractual net expectations.

#### KPI-07: Initial Claim Denial Rate
- **Financial Definition:** Percentage of claims denied or rejected by insurance payers upon initial submission.
- **Formula:**
  $$\text{Denial Rate} = \frac{\text{Count of Claims with Status 'DENIED'}}{\text{Total Claims Adjudicated}} \times 100$$
- **Numerator:** Count of claims with adjudication status = 'DENIED'.
- **Denominator:** Total submitted claims.
- **Unit:** Percentage (%).
- **Entity Grain:** `fact_claim` (`claim_id`).
- **Source Lineage:** `claims_cleaned.csv` (`claim_status`).
- **Target Benchmark:** < 5.0% (HFMA MAP Key Standard).
- **Business Interpretation:** Barometer of billing coding accuracy, prior authorization compliance, and payer friction.

#### KPI-08: Patient Financial Liability Share
- **Financial Definition:** Proportion of total encounter costs assigned as direct patient out-of-pocket responsibility (deductible, coinsurance, copayment).
- **Formula:**
  $$\text{Patient Share} = \frac{\sum \text{patient\_out\_of\_pocket}}{\sum \text{TOTAL\_CLAIM\_COST}} \times 100$$
- **Numerator:** Total patient out-of-pocket obligation.
- **Denominator:** Total healthcare encounter charges.
- **Unit:** Percentage (%).
- **Entity Grain:** `fact_encounter` (`encounter_id`).
- **Source Lineage:** `encounters_cleaned.csv` (`patient_out_of_pocket`, `TOTAL_CLAIM_COST`).
- **Target Benchmark:** < 15.0% to prevent bad debt and patient financial default.
- **Business Interpretation:** Direct predictor of self-pay bad debt write-offs and financial assistance demand.

#### KPI-09: Patient Satisfaction Index (PSI)
- **Experience Definition:** Standardized arithmetic mean rating of patient-reported care experience on a 1-to-5 Likert star scale.
- **Formula:**
  $$\text{PSI} = \frac{\sum \text{satisfaction\_score}}{\text{Total Completed Surveys}}$$
- **Numerator:** Sum of recorded satisfaction ratings (1 to 5).
- **Denominator:** Total completed feedback responses.
- **Unit:** Star Rating (1.00 to 5.00 stars).
- **Entity Grain:** `fact_feedback` (`feedback_id`).
- **Source Lineage:** `fact_feedback.csv` (`satisfaction_score`).
- **Target Benchmark:** >= 4.00 stars (CMS HCAHPS 4-Star Facility Minimum).
- **Business Interpretation:** Summary metric of patient sentiment, provider communication, and facility reputation.

#### KPI-10: Waiting-Time Rating Elasticity (Beta Decay)
- **Experience Definition:** The marginal decline in patient satisfaction star rating associated with each additional minute of clinical waiting time.
- **Formula:**
  $$\beta = \frac{\text{Cov}(\text{Waiting Time}, \text{Satisfaction})}{\text{Var}(\text{Waiting Time})}$$
- **Numerator:** Covariance of waiting time in minutes and satisfaction score.
- **Denominator:** Variance of waiting time in minutes.
- **Unit:** Stars per Minute.
- **Entity Grain:** `fact_feedback` (`feedback_id`).
- **Source Lineage:** `fact_feedback.csv` (`waiting_time_minutes`, `satisfaction_score`).
- **Target Benchmark:** $\beta > -0.010$ (Minimizing rate of satisfaction decay).
- **Business Interpretation:** Quantifies the operational value of queue reduction: reducing waiting time by 20 minutes preserves +0.30 stars of satisfaction.
