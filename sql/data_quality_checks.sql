-- ==============================================================================
-- MediPulse: Healthcare Intelligence & Hospital Performance Analytics Platform
-- Automated Data Quality & Warehouse Verification Suite
-- Target DBMS: PostgreSQL 14+ / ANSI SQL:2016 Compliant
-- Schema: medipulse
-- ==============================================================================

SET search_path TO medipulse, public;

-- ------------------------------------------------------------------------------
-- TEST 1: PRIMARY KEY UNIQUENESS & NOT-NULL AUDIT
-- Expected Result: 0 rows returned for all queries. Any returned row indicates a PK violation.
-- ------------------------------------------------------------------------------

-- 1.1 dim_patient Primary Key
SELECT 'dim_patient' AS table_name, patient_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.dim_patient
GROUP BY patient_id
HAVING COUNT(*) > 1 OR patient_id IS NULL;

-- 1.2 dim_organization Primary Key
SELECT 'dim_organization' AS table_name, facility_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.dim_organization
GROUP BY facility_id
HAVING COUNT(*) > 1 OR facility_id IS NULL;

-- 1.3 dim_provider Primary Key
SELECT 'dim_provider' AS table_name, provider_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.dim_provider
GROUP BY provider_id
HAVING COUNT(*) > 1 OR provider_id IS NULL;

-- 1.4 dim_payer Primary Key
SELECT 'dim_payer' AS table_name, payer_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.dim_payer
GROUP BY payer_id
HAVING COUNT(*) > 1 OR payer_id IS NULL;

-- 1.5 dim_department Primary Key
SELECT 'dim_department' AS table_name, department_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.dim_department
GROUP BY department_id
HAVING COUNT(*) > 1 OR department_id IS NULL;

-- 1.6 fact_encounter Primary Key
SELECT 'fact_encounter' AS table_name, encounter_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.fact_encounter
GROUP BY encounter_id
HAVING COUNT(*) > 1 OR encounter_id IS NULL;

-- 1.7 fact_claim Primary Key
SELECT 'fact_claim' AS table_name, claim_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.fact_claim
GROUP BY claim_id
HAVING COUNT(*) > 1 OR claim_id IS NULL;

-- 1.8 fact_bed_daily Composite Grain Uniqueness
SELECT 'fact_bed_daily' AS table_name, 
       date_id || '_' || facility_id || '_' || department_id AS composite_grain, 
       COUNT(*) AS duplicate_count
FROM medipulse.fact_bed_daily
GROUP BY date_id, facility_id, department_id
HAVING COUNT(*) > 1;

-- 1.9 fact_feedback Primary Key
SELECT 'fact_feedback' AS table_name, feedback_id AS key_value, COUNT(*) AS duplicate_count
FROM medipulse.fact_feedback
GROUP BY feedback_id
HAVING COUNT(*) > 1 OR feedback_id IS NULL;

-- ------------------------------------------------------------------------------
-- TEST 2: FOREIGN KEY REFERENTIAL INTEGRITY (ORPHAN CHECK)
-- Expected Result: 0 rows returned. Any returned row indicates broken referential integrity.
-- ------------------------------------------------------------------------------

-- 2.1 fact_encounter -> dim_patient
SELECT 'fact_encounter_orphan_patient' AS test_name, COUNT(*) AS orphan_count
FROM medipulse.fact_encounter fe
LEFT JOIN medipulse.dim_patient dp ON fe.patient_id = dp.patient_id
WHERE dp.patient_id IS NULL;

-- 2.2 fact_encounter -> dim_organization
SELECT 'fact_encounter_orphan_facility' AS test_name, COUNT(*) AS orphan_count
FROM medipulse.fact_encounter fe
LEFT JOIN medipulse.dim_organization dorg ON fe.facility_id = dorg.facility_id
WHERE dorg.facility_id IS NULL;

-- 2.3 fact_bed_daily -> dim_organization
SELECT 'fact_bed_daily_orphan_facility' AS test_name, COUNT(*) AS orphan_count
FROM medipulse.fact_bed_daily fbd
LEFT JOIN medipulse.dim_organization dorg ON fbd.facility_id = dorg.facility_id
WHERE dorg.facility_id IS NULL;

-- 2.4 fact_bed_daily -> dim_department
SELECT 'fact_bed_daily_orphan_dept' AS test_name, COUNT(*) AS orphan_count
FROM medipulse.fact_bed_daily fbd
LEFT JOIN medipulse.dim_department dd ON fbd.department_id = dd.department_id
WHERE dd.department_id IS NULL;

-- 2.5 fact_claim -> dim_patient
SELECT 'fact_claim_orphan_patient' AS test_name, COUNT(*) AS orphan_count
FROM medipulse.fact_claim fc
LEFT JOIN medipulse.dim_patient dp ON fc.patient_id = dp.patient_id
WHERE dp.patient_id IS NULL;

-- 2.6 fact_feedback -> fact_encounter
SELECT 'fact_feedback_orphan_encounter' AS test_name, COUNT(*) AS orphan_count
FROM medipulse.fact_feedback ff
LEFT JOIN medipulse.fact_encounter fe ON ff.encounter_id = fe.encounter_id
WHERE fe.encounter_id IS NULL;

-- ------------------------------------------------------------------------------
-- TEST 3: BUSINESS RULE & VALUE RANGE AUDIT
-- Expected Result: 0 rows returned. Any row indicates invalid physical/business bounds.
-- ------------------------------------------------------------------------------

-- 3.1 Bed Occupancy Mathematical Range & Cap
SELECT 'invalid_bed_occupancy' AS test_name, COUNT(*) AS violation_count
FROM medipulse.fact_bed_daily
WHERE occupancy_rate < 0.0000 
   OR occupancy_rate > 1.0000 
   OR occupied_beds > available_beds
   OR available_beds < 0;

-- 3.2 Encounter Chronology Check
SELECT 'invalid_encounter_chronology' AS test_name, COUNT(*) AS violation_count
FROM medipulse.fact_encounter
WHERE stop_datetime IS NOT NULL 
  AND stop_datetime < start_datetime;

-- 3.3 Encounter Non-Negative Financials
SELECT 'negative_encounter_cost' AS test_name, COUNT(*) AS violation_count
FROM medipulse.fact_encounter
WHERE total_claim_cost < 0.00 
   OR base_encounter_cost < 0.00 
   OR payer_coverage < 0.00;

-- 3.4 Patient Feedback Score & Waiting Time Bounds
SELECT 'invalid_feedback_values' AS test_name, COUNT(*) AS violation_count
FROM medipulse.fact_feedback
WHERE satisfaction_score NOT BETWEEN 1 AND 5
   OR waiting_time_minutes < 0;

-- 3.5 Feedback Temporal Sequence Check (Feedback must be >= Encounter Start)
SELECT 'feedback_precedes_encounter' AS test_name, COUNT(*) AS violation_count
FROM medipulse.fact_feedback ff
JOIN medipulse.fact_encounter fe ON ff.encounter_id = fe.encounter_id
WHERE ff.feedback_date < fe.start_date;

-- ------------------------------------------------------------------------------
-- TEST 4: GRAIN PRESERVATION & JOIN GUARDRAIL PROOF
-- Demonstrates why fact_claim_transaction MUST NEVER be joined directly to fact_claim
-- ------------------------------------------------------------------------------

-- Correct Aggregated Approach (Grain Preserved):
WITH claim_summary AS (
    SELECT fc.claim_id,
           fc.total_billed_amount,
           fc.total_paid_amount,
           COALESCE(SUM(fct.payments), 0.00) AS total_line_payments
    FROM medipulse.fact_claim fc
    LEFT JOIN medipulse.fact_claim_transaction fct ON fc.claim_id = fct.claim_id
    GROUP BY fc.claim_id, fc.total_billed_amount, fc.total_paid_amount
)
SELECT 'Grain-Preserved Verification' AS test_case,
       COUNT(*) AS total_claims,
       SUM(total_billed_amount) AS total_billed_correct,
       SUM(total_paid_amount) AS total_paid_correct
FROM claim_summary;
