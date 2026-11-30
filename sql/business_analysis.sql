-- ==============================================================================
-- MediPulse: Healthcare Intelligence & Hospital Performance Analytics Platform
-- Production Business Intelligence & KPI Analytical Queries
-- Target DBMS: PostgreSQL 14+ / ANSI SQL:2016 Compliant
-- Schema: medipulse
-- ==============================================================================

SET search_path TO medipulse, public;

-- ------------------------------------------------------------------------------
-- DOMAIN 1: HOSPITAL OPERATIONS ANALYTICAL QUERIES
-- ------------------------------------------------------------------------------

-- Query 1.1: Inpatient Average Length of Stay (ALOS) by Department & Facility
-- Purpose: Benchmark acute inpatient discharge velocity across clinical service lines.
SELECT 
    dorg.facility_name,
    dd.department_name,
    COUNT(fe.encounter_id) AS total_inpatient_discharges,
    ROUND(AVG(fe.length_of_stay_days), 2) AS mean_alos_days,
    ROUND(PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY fe.length_of_stay_days)::numeric, 2) AS median_alos_days,
    ROUND(MAX(fe.length_of_stay_days), 2) AS max_alos_days
FROM medipulse.fact_encounter fe
JOIN medipulse.dim_organization dorg ON fe.facility_id = dorg.facility_id
JOIN medipulse.dim_department dd ON fe.department_id = dd.department_id
WHERE fe.encounter_class = 'inpatient'
GROUP BY dorg.facility_name, dd.department_name
ORDER BY total_inpatient_discharges DESC, mean_alos_days DESC;

-- Query 1.2: Weighted Bed Occupancy Rate & Congestion Frequency by Unit
-- Purpose: Calculate mathematically sound weighted bed occupancy (Occupied / Available).
SELECT 
    dd.department_name,
    SUM(fbd.occupied_beds) AS total_occupied_bed_days,
    SUM(fbd.available_beds) AS total_available_bed_days,
    ROUND((SUM(fbd.occupied_beds)::numeric / NULLIF(SUM(fbd.available_beds), 0)) * 100, 2) AS weighted_occupancy_rate_pct,
    COUNT(CASE WHEN fbd.occupancy_rate > 0.85 THEN 1 END) AS critical_congestion_days,
    ROUND((COUNT(CASE WHEN fbd.occupancy_rate > 0.85 THEN 1 END)::numeric / COUNT(*)) * 100, 2) AS congestion_frequency_pct
FROM medipulse.fact_bed_daily fbd
JOIN medipulse.dim_department dd ON fbd.department_id = dd.department_id
GROUP BY dd.department_name
ORDER BY weighted_occupancy_rate_pct DESC;

-- Query 1.3: 30-Day Acute Encounter Readmission Analysis
-- Purpose: Identify patients returning for acute/emergency care within 30 days of prior visit.
WITH ranked_encounters AS (
    SELECT 
        patient_id,
        encounter_id,
        facility_id,
        encounter_class,
        start_date,
        LAG(start_date) OVER (PARTITION BY patient_id ORDER BY start_date, start_datetime) AS prev_encounter_date
    FROM medipulse.fact_encounter
    WHERE encounter_class IN ('emergency', 'inpatient', 'urgentcare')
)
SELECT 
    encounter_class,
    COUNT(*) AS total_acute_encounters,
    COUNT(CASE WHEN prev_encounter_date IS NOT NULL AND (start_date - prev_encounter_date) BETWEEN 1 AND 30 THEN 1 END) AS readmissions_30d,
    ROUND((COUNT(CASE WHEN prev_encounter_date IS NOT NULL AND (start_date - prev_encounter_date) BETWEEN 1 AND 30 THEN 1 END)::numeric / COUNT(*)) * 100, 2) AS readmission_rate_30d_pct
FROM ranked_encounters
GROUP BY encounter_class
ORDER BY readmission_rate_30d_pct DESC;

-- ------------------------------------------------------------------------------
-- DOMAIN 2: REVENUE CYCLE & CLAIMS ANALYTICAL QUERIES
-- ------------------------------------------------------------------------------

-- Query 2.1: Payer Collection Efficiency & Net Collection Ratio (NCR)
-- Purpose: Assess financial performance, realization rates, and outstanding balances by payer.
SELECT 
    dp.payer_name,
    COUNT(fc.claim_id) AS total_claims_submitted,
    ROUND(SUM(fc.total_billed_amount) / 1000000.0, 2) AS total_billed_millions,
    ROUND(SUM(fc.total_paid_amount) / 1000000.0, 2) AS total_collected_millions,
    ROUND(SUM(fc.outstanding_amount) / 1000000.0, 2) AS total_outstanding_millions,
    ROUND((SUM(fc.total_paid_amount) / NULLIF(SUM(fc.total_billed_amount), 0)) * 100, 2) AS net_collection_ratio_pct,
    COUNT(CASE WHEN fc.claim_status = 'DENIED' THEN 1 END) AS denied_claims_count,
    ROUND((COUNT(CASE WHEN fc.claim_status = 'DENIED' THEN 1 END)::numeric / COUNT(*)) * 100, 2) AS denial_rate_pct
FROM medipulse.fact_claim fc
JOIN medipulse.dim_payer dp ON fc.primary_payer_id = dp.payer_id
GROUP BY dp.payer_name
ORDER BY total_billed_millions DESC;

-- Query 2.2: Patient Financial Liability Breakdown by Care Setting Class
-- Purpose: Quantify patient out-of-pocket financial exposure across care settings.
SELECT 
    fe.encounter_class,
    COUNT(*) AS total_encounters,
    ROUND(SUM(fe.total_claim_cost) / 1000000.0, 2) AS total_cost_millions,
    ROUND(SUM(fe.payer_coverage) / 1000000.0, 2) AS payer_covered_millions,
    ROUND(SUM(fe.patient_out_of_pocket) / 1000000.0, 2) AS patient_oop_millions,
    ROUND((SUM(fe.patient_out_of_pocket) / NULLIF(SUM(fe.total_claim_cost), 0)) * 100, 2) AS patient_liability_share_pct,
    ROUND(AVG(fe.patient_out_of_pocket), 2) AS avg_patient_oop_per_visit
FROM medipulse.fact_encounter fe
GROUP BY fe.encounter_class
ORDER BY total_cost_millions DESC;

-- ------------------------------------------------------------------------------
-- DOMAIN 3: PATIENT EXPERIENCE & QUALITY ANALYTICAL QUERIES
-- ------------------------------------------------------------------------------

-- Query 3.1: Patient Satisfaction & Top-Box Performance by Clinical Department
-- Purpose: Evaluate patient sentiment across clinical service lines against CMS targets.
SELECT 
    dd.department_name,
    COUNT(ff.feedback_id) AS total_survey_responses,
    ROUND(AVG(ff.satisfaction_score), 2) AS mean_satisfaction_stars,
    ROUND(AVG(ff.waiting_time_minutes), 1) AS mean_waiting_time_minutes,
    COUNT(CASE WHEN ff.satisfaction_score >= 4 THEN 1 END) AS top_box_responses,
    ROUND((COUNT(CASE WHEN ff.satisfaction_score >= 4 THEN 1 END)::numeric / COUNT(*)) * 100, 2) AS top_box_pct,
    COUNT(CASE WHEN ff.satisfaction_score <= 2 THEN 1 END) AS bottom_box_responses,
    ROUND((COUNT(CASE WHEN ff.satisfaction_score <= 2 THEN 1 END)::numeric / COUNT(*)) * 100, 2) AS bottom_box_pct
FROM medipulse.fact_feedback ff
JOIN medipulse.dim_department dd ON ff.department_id = dd.department_id
GROUP BY dd.department_name
ORDER BY mean_satisfaction_stars DESC;

-- Query 3.2: Waiting Time Tier Impact on Satisfaction Decay
-- Purpose: Quantify the operational threshold where waiting time precipitates rating collapse.
SELECT 
    CASE 
        WHEN ff.waiting_time_minutes < 30 THEN '1. Under 30 min (Optimal)'
        WHEN ff.waiting_time_minutes BETWEEN 30 AND 59 THEN '2. 30 to 59 min (Acceptable)'
        WHEN ff.waiting_time_minutes BETWEEN 60 AND 89 THEN '3. 60 to 89 min (Delayed)'
        ELSE '4. 90+ min (Severe Delay)'
    END AS waiting_time_tier,
    COUNT(*) AS patient_volume,
    ROUND(AVG(ff.satisfaction_score), 2) AS avg_satisfaction_score,
    ROUND((COUNT(CASE WHEN ff.satisfaction_score >= 4 THEN 1 END)::numeric / COUNT(*)) * 100, 2) AS top_box_satisfaction_pct,
    ROUND((COUNT(CASE WHEN ff.complaint_category IS NOT NULL THEN 1 END)::numeric / COUNT(*)) * 100, 2) AS formal_complaint_rate_pct
FROM medipulse.fact_feedback ff
GROUP BY 1
ORDER BY 1;

-- Query 3.3: Enterprise Cross-Domain Facility Scorecard
-- Purpose: Unified executive balance sheet combining operational, financial, and quality KPIs.
WITH op_kpis AS (
    SELECT facility_id, 
           COUNT(*) AS total_visits,
           ROUND(AVG(length_of_stay_days), 2) AS avg_stay_days,
           SUM(total_claim_cost) AS facility_billed_cost
    FROM medipulse.fact_encounter
    GROUP BY facility_id
),
exp_kpis AS (
    SELECT facility_id,
           COUNT(*) AS survey_count,
           ROUND(AVG(satisfaction_score), 2) AS avg_stars,
           ROUND(AVG(waiting_time_minutes), 1) AS avg_wait_min,
           COUNT(complaint_category) AS total_complaints
    FROM medipulse.fact_feedback
    GROUP BY facility_id
)
SELECT 
    dorg.facility_name,
    op.total_visits,
    op.avg_stay_days,
    ROUND(op.facility_billed_cost / 1000000.0, 2) AS billed_cost_millions,
    COALESCE(exp.avg_stars, 0.00) AS satisfaction_stars,
    COALESCE(exp.avg_wait_min, 0.0) AS avg_wait_minutes,
    COALESCE(exp.total_complaints, 0) AS total_complaints
FROM medipulse.dim_organization dorg
JOIN op_kpis op ON dorg.facility_id = op.facility_id
LEFT JOIN exp_kpis exp ON dorg.facility_id = exp.facility_id
ORDER BY op.total_visits DESC
LIMIT 15;
