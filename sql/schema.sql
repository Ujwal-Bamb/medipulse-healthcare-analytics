-- ==============================================================================
-- MediPulse: Healthcare Intelligence & Hospital Performance Analytics Platform
-- Warehouse Schema Definition (DDL)
-- Target DBMS: PostgreSQL 14+ / ANSI SQL:2016 Compliant
-- Schema: medipulse
-- ==============================================================================

CREATE SCHEMA IF NOT EXISTS medipulse;
SET search_path TO medipulse, public;

-- ------------------------------------------------------------------------------
-- 1. DIMENSION TABLES
-- ------------------------------------------------------------------------------

-- Dimension: Date (Calendar Dimension)
-- Grain: One row per calendar day
DROP TABLE IF EXISTS medipulse.dim_date CASCADE;
CREATE TABLE medipulse.dim_date (
    date_id             DATE PRIMARY KEY,
    day_of_week         INTEGER NOT NULL CHECK (day_of_week BETWEEN 1 AND 7),
    day_name            VARCHAR(10) NOT NULL,
    day_of_month        INTEGER NOT NULL CHECK (day_of_month BETWEEN 1 AND 31),
    month_number        INTEGER NOT NULL CHECK (month_number BETWEEN 1 AND 12),
    month_name          VARCHAR(10) NOT NULL,
    quarter             INTEGER NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    year                INTEGER NOT NULL,
    is_weekend          BOOLEAN NOT NULL
);

-- Dimension: Patient
-- Grain: One row per unique patient (Synthea natural key)
DROP TABLE IF EXISTS medipulse.dim_patient CASCADE;
CREATE TABLE medipulse.dim_patient (
    patient_id          VARCHAR(64) PRIMARY KEY,
    birth_date          DATE NOT NULL,
    death_date          DATE,
    prefix              VARCHAR(16),
    first_name          VARCHAR(64),
    last_name           VARCHAR(64),
    gender              VARCHAR(8) NOT NULL CHECK (gender IN ('M', 'F', 'OTHER')),
    race                VARCHAR(32),
    ethnicity           VARCHAR(32),
    city                VARCHAR(64),
    state               VARCHAR(32),
    zip                 VARCHAR(16),
    latitude            NUMERIC(10, 6),
    longitude           NUMERIC(10, 6)
);

-- Dimension: Organization (Hospital Facilities)
-- Grain: One row per physical healthcare facility
DROP TABLE IF EXISTS medipulse.dim_organization CASCADE;
CREATE TABLE medipulse.dim_organization (
    facility_id         VARCHAR(64) PRIMARY KEY,
    facility_name       VARCHAR(128) NOT NULL,
    address             VARCHAR(128),
    city                VARCHAR(64),
    state               VARCHAR(32),
    zip                 VARCHAR(16),
    latitude            NUMERIC(10, 6),
    longitude           NUMERIC(10, 6)
);

-- Dimension: Provider
-- Grain: One row per licensed healthcare provider
DROP TABLE IF EXISTS medipulse.dim_provider CASCADE;
CREATE TABLE medipulse.dim_provider (
    provider_id         VARCHAR(64) PRIMARY KEY,
    facility_id         VARCHAR(64) REFERENCES medipulse.dim_organization(facility_id),
    provider_name       VARCHAR(128) NOT NULL,
    gender              VARCHAR(8),
    speciality          VARCHAR(64),
    city                VARCHAR(64),
    state               VARCHAR(32),
    zip                 VARCHAR(16)
);

-- Dimension: Payer (Health Insurance Organizations)
-- Grain: One row per health insurance payer entity
DROP TABLE IF EXISTS medipulse.dim_payer CASCADE;
CREATE TABLE medipulse.dim_payer (
    payer_id            VARCHAR(64) PRIMARY KEY,
    payer_name          VARCHAR(128) NOT NULL,
    ownership           VARCHAR(64),
    city                VARCHAR(64),
    state_headquartered VARCHAR(32),
    phone               VARCHAR(32)
);

-- Dimension: Department
-- Grain: One row per clinical or administrative hospital department
DROP TABLE IF EXISTS medipulse.dim_department CASCADE;
CREATE TABLE medipulse.dim_department (
    department_id       VARCHAR(32) PRIMARY KEY,
    department_name     VARCHAR(64) NOT NULL,
    division            VARCHAR(64) NOT NULL,
    has_beds            BOOLEAN NOT NULL DEFAULT FALSE
);

-- ------------------------------------------------------------------------------
-- 2. FACT TABLES
-- ------------------------------------------------------------------------------

-- Fact: Encounters
-- Grain: One row per discrete clinical patient encounter
DROP TABLE IF EXISTS medipulse.fact_encounter CASCADE;
CREATE TABLE medipulse.fact_encounter (
    encounter_id           VARCHAR(64) PRIMARY KEY,
    patient_id             VARCHAR(64) NOT NULL REFERENCES medipulse.dim_patient(patient_id),
    facility_id            VARCHAR(64) NOT NULL REFERENCES medipulse.dim_organization(facility_id),
    provider_id            VARCHAR(64) REFERENCES medipulse.dim_provider(provider_id),
    payer_id               VARCHAR(64) REFERENCES medipulse.dim_payer(payer_id),
    department_id          VARCHAR(32) REFERENCES medipulse.dim_department(department_id),
    start_date             DATE NOT NULL REFERENCES medipulse.dim_date(date_id),
    stop_date              DATE REFERENCES medipulse.dim_date(date_id),
    start_datetime         TIMESTAMP WITH TIME ZONE NOT NULL,
    stop_datetime          TIMESTAMP WITH TIME ZONE,
    encounter_class        VARCHAR(32) NOT NULL,
    encounter_code         VARCHAR(32),
    encounter_description  VARCHAR(256),
    base_encounter_cost    NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    total_claim_cost       NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    payer_coverage         NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    patient_out_of_pocket  NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    length_of_stay_hours   NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
    length_of_stay_days    NUMERIC(10, 2) NOT NULL DEFAULT 0.00,
    CONSTRAINT chk_enc_dates CHECK (stop_datetime IS NULL OR stop_datetime >= start_datetime),
    CONSTRAINT chk_enc_cost CHECK (total_claim_cost >= 0.00)
);

-- Fact: Daily Bed Capacity & Utilization
-- Grain: One row per facility, department, and calendar day
DROP TABLE IF EXISTS medipulse.fact_bed_daily CASCADE;
CREATE TABLE medipulse.fact_bed_daily (
    bed_daily_id           VARCHAR(128) PRIMARY KEY,
    date_id                DATE NOT NULL REFERENCES medipulse.dim_date(date_id),
    facility_id            VARCHAR(64) NOT NULL REFERENCES medipulse.dim_organization(facility_id),
    department_id          VARCHAR(32) NOT NULL REFERENCES medipulse.dim_department(department_id),
    available_beds         INTEGER NOT NULL CHECK (available_beds >= 0),
    occupied_beds          INTEGER NOT NULL CHECK (occupied_beds >= 0),
    occupancy_rate         NUMERIC(6, 4) NOT NULL,
    CONSTRAINT chk_bed_capacity CHECK (occupied_beds <= available_beds),
    CONSTRAINT chk_occupancy_range CHECK (occupancy_rate BETWEEN 0.0000 AND 1.0000),
    CONSTRAINT uq_bed_daily_grain UNIQUE (date_id, facility_id, department_id)
);

-- Fact: Claims
-- Grain: One row per insurance claim header
DROP TABLE IF EXISTS medipulse.fact_claim CASCADE;
CREATE TABLE medipulse.fact_claim (
    claim_id               VARCHAR(64) PRIMARY KEY,
    patient_id             VARCHAR(64) NOT NULL REFERENCES medipulse.dim_patient(patient_id),
    provider_id            VARCHAR(64) REFERENCES medipulse.dim_provider(provider_id),
    primary_payer_id       VARCHAR(64) REFERENCES medipulse.dim_payer(payer_id),
    service_date           DATE NOT NULL REFERENCES medipulse.dim_date(date_id),
    service_datetime       TIMESTAMP WITH TIME ZONE NOT NULL,
    total_billed_amount    NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    total_paid_amount      NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    outstanding_amount     NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    claim_status           VARCHAR(32) NOT NULL,
    CONSTRAINT chk_claim_billed CHECK (total_billed_amount >= 0.00),
    CONSTRAINT chk_claim_paid CHECK (total_paid_amount >= 0.00)
);

-- Fact: Claim Transactions
-- Grain: One row per transaction / line item / payment event
-- GUARDRAIL: Do not join directly into encounter-level aggregations without grouping first.
DROP TABLE IF EXISTS medipulse.fact_claim_transaction CASCADE;
CREATE TABLE medipulse.fact_claim_transaction (
    transaction_id         VARCHAR(64) PRIMARY KEY,
    claim_id               VARCHAR(64) NOT NULL REFERENCES medipulse.fact_claim(claim_id),
    patient_id             VARCHAR(64) NOT NULL REFERENCES medipulse.dim_patient(patient_id),
    transaction_datetime   TIMESTAMP WITH TIME ZONE NOT NULL,
    transaction_date       DATE NOT NULL REFERENCES medipulse.dim_date(date_id),
    transaction_type       VARCHAR(64),
    amount                 NUMERIC(12, 2) NOT NULL,
    method                 VARCHAR(64),
    payments               NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    outstanding            NUMERIC(12, 2) NOT NULL DEFAULT 0.00
);

-- Fact: Patient Feedback & Experience
-- Grain: One row per completed post-encounter patient survey
DROP TABLE IF EXISTS medipulse.fact_feedback CASCADE;
CREATE TABLE medipulse.fact_feedback (
    feedback_id            VARCHAR(64) PRIMARY KEY,
    encounter_id           VARCHAR(64) NOT NULL REFERENCES medipulse.fact_encounter(encounter_id),
    patient_id             VARCHAR(64) NOT NULL REFERENCES medipulse.dim_patient(patient_id),
    facility_id            VARCHAR(64) NOT NULL REFERENCES medipulse.dim_organization(facility_id),
    department_id          VARCHAR(32) NOT NULL REFERENCES medipulse.dim_department(department_id),
    feedback_date          DATE NOT NULL REFERENCES medipulse.dim_date(date_id),
    waiting_time_minutes   INTEGER NOT NULL CHECK (waiting_time_minutes >= 0),
    satisfaction_score     INTEGER NOT NULL CHECK (satisfaction_score BETWEEN 1 AND 5),
    complaint_category     VARCHAR(64),
    CONSTRAINT uq_feedback_encounter UNIQUE (encounter_id)
);

-- ------------------------------------------------------------------------------
-- 3. PERFORMANCE INDEXES
-- ------------------------------------------------------------------------------

-- Encounters indexes
CREATE INDEX idx_enc_patient ON medipulse.fact_encounter(patient_id);
CREATE INDEX idx_enc_facility ON medipulse.fact_encounter(facility_id);
CREATE INDEX idx_enc_start_date ON medipulse.fact_encounter(start_date);
CREATE INDEX idx_enc_class ON medipulse.fact_encounter(encounter_class);
CREATE INDEX idx_enc_department ON medipulse.fact_encounter(department_id);

-- Bed Daily indexes
CREATE INDEX idx_bed_daily_date ON medipulse.fact_bed_daily(date_id);
CREATE INDEX idx_bed_daily_fac_dept ON medipulse.fact_bed_daily(facility_id, department_id);

-- Claims indexes
CREATE INDEX idx_claim_patient ON medipulse.fact_claim(patient_id);
CREATE INDEX idx_claim_payer ON medipulse.fact_claim(primary_payer_id);
CREATE INDEX idx_claim_date ON medipulse.fact_claim(service_date);
CREATE INDEX idx_claim_status ON medipulse.fact_claim(claim_status);

-- Claim Transactions indexes
CREATE INDEX idx_tx_claim ON medipulse.fact_claim_transaction(claim_id);
CREATE INDEX idx_tx_patient ON medipulse.fact_claim_transaction(patient_id);

-- Feedback indexes
CREATE INDEX idx_fb_facility ON medipulse.fact_feedback(facility_id);
CREATE INDEX idx_fb_dept ON medipulse.fact_feedback(department_id);
CREATE INDEX idx_fb_date ON medipulse.fact_feedback(feedback_date);
CREATE INDEX idx_fb_score ON medipulse.fact_feedback(satisfaction_score);
