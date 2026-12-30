"""Reproducible Phase 3A Clinical ETL for MediPulse Healthcare Analytics.

Reads raw Synthea files (read-only):
  - data/raw/conditions.csv
  - data/raw/procedures.csv
  - data/raw/medications.csv

Writes cleaned datasets under data/processed/:
  - conditions_clinical.csv
  - procedures_clinical.csv
  - medications_clinical.csv

Preserves all source rows, identifiers, dates, and financial values.
"""

from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROC_DIR = ROOT / "data" / "processed"
OUT_DOC_DIR = ROOT / "docs" / "clinical_integration_assessment"
OUT_DOC_DIR.mkdir(parents=True, exist_ok=True)

# Explicit SNOMED-CT code sets verified across all 265 distinct codes in conditions.csv
SOCIAL_FINDING_CODES = {
    73595000,    # Stress (finding) [Synthea SDOH module]
    160903007,   # Full-time employment (finding)
    160904001,   # Part-time employment (finding)
    423315002,   # Limited social contact (finding)
    422650009,   # Social isolation (finding)
    741062008,   # Not in labor force (finding)
    706893006,   # Victim of intimate partner abuse (finding)
    424393004,   # Reports of violence in the environment (finding)
    224299000,   # Received higher education (finding)
    73438004,    # Unemployed (finding)
    160968000,   # Risk activity involvement (finding)
    473461003,   # Educated to high school level (finding)
    266948004,   # Has a criminal record (finding)
    105531004,   # Housing unsatisfactory (finding)
    224295006,   # Only received primary school education (finding)
    713458007,   # Lack of access to transportation (finding)
    266934004,   # Transport problem (finding)
    446654005,   # Refugee (person)
    1187604002,  # Serving in military service (finding)
    32911000,    # Homeless (finding)
}

ADMIN_PREVENTIVE_CODES = {
    314529007,       # Medication review due (situation)
    72892002,        # Normal pregnancy (finding)
    161744009,       # Past pregnancy history of miscarriage (situation)
    267020005,       # History of tubal ligation (situation)
    399261000,       # History of coronary artery bypass grafting (situation)
    428251008,       # History of appendectomy (situation)
    1290882004,      # History of seizure (situation)
    399211009,       # History of myocardial infarction (situation)
    183996000,       # Sterilization requested (situation)
    698306007,       # Awaiting transplantation of kidney (situation)
    161665007,       # History of renal transplant (situation)
    1231000119100,   # History of aortic valve replacement (situation)
    108631000119101, # History of autologous bone marrow transplant (situation)
    698303004,       # Awaiting transplantation of bone marrow (situation)
    161622006,       # History of lower limb amputation (situation)
    161679004,       # History of artificial joint (situation)
    152621000119105, # History of allotransplantation of bone marrow (situation)
    153351000119102, # History of peripheral stem cell transplant (situation)
}

OTHER_NON_DISORDER_CODES = {
    10939881000119105, # Unhealthy alcohol drinking behavior (finding)
    361055000,         # Misuses drugs (finding)
    449868002,         # Smokes tobacco daily (finding)
    840544004,         # Suspected disease caused by SARS-CoV-2 (situation)
    315268008,         # Suspected prostate cancer (situation)
    162573006,         # Suspected lung cancer (situation)
    876882001,         # Died in hospice (finding)
    428915008,         # Toxoplasma gondii antibody detected (finding)
}


def classify_condition(code_val: int) -> tuple[str, bool]:
    if code_val in SOCIAL_FINDING_CODES:
        return ("Social Finding", False)
    if code_val in ADMIN_PREVENTIVE_CODES:
        return ("Administrative/Preventive", False)
    if code_val in OTHER_NON_DISORDER_CODES:
        return ("Other", False)
    return ("Clinical Disorder", True)


def main() -> None:
    pat_ids = set(pd.read_csv(PROC_DIR / "patients_cleaned.csv", usecols=["Id"])["Id"].astype(str))
    enc_ids = set(pd.read_csv(PROC_DIR / "encounters_cleaned.csv", usecols=["Id"])["Id"].astype(str))
    pay_ids = set(pd.read_csv(PROC_DIR / "payers_cleaned.csv", usecols=["Id"])["Id"].astype(str))

    summary = {}

    # ------------------------------------------------------------------
    # 1. Conditions ETL
    # ------------------------------------------------------------------
    cond = pd.read_csv(RAW_DIR / "conditions.csv", low_memory=False)
    src_cond_rows = len(cond)
    cond["START"] = pd.to_datetime(cond["START"], errors="raise").dt.strftime("%Y-%m-%d")
    cond["STOP"] = pd.to_datetime(cond["STOP"], errors="coerce").dt.strftime("%Y-%m-%d")
    cond["CODE"] = cond["CODE"].astype("int64")

    # Sort deterministically before assigning surrogate ID
    cond = cond.sort_values(["START", "PATIENT", "ENCOUNTER", "CODE"], kind="mergesort").reset_index(drop=True)
    cond.insert(0, "condition_id", [f"CND_{i:06d}" for i in range(1, len(cond) + 1)])

    cats = cond["CODE"].map(lambda c: classify_condition(int(c)))
    cond["condition_category"] = [c[0] for c in cats]
    cond["is_clinical_disorder"] = [c[1] for c in cats]
    cond["is_ongoing"] = cond["STOP"].isna()

    # Strict validation assertions
    assert len(cond) == src_cond_rows == 40636
    assert cond["condition_id"].nunique() == len(cond)
    assert cond["condition_category"].isna().sum() == 0
    assert cond["is_clinical_disorder"].isna().sum() == 0
    assert set(cond["condition_category"].unique()) == {
        "Clinical Disorder", "Social Finding", "Administrative/Preventive", "Other"
    }
    assert (cond.loc[cond["condition_category"] == "Clinical Disorder", "is_clinical_disorder"] == True).all()
    assert (cond.loc[cond["condition_category"] != "Clinical Disorder", "is_clinical_disorder"] == False).all()
    assert len(set(cond["PATIENT"].astype(str)) - pat_ids) == 0
    assert len(set(cond["ENCOUNTER"].astype(str)) - enc_ids) == 0

    cond = cond.rename(columns={
        "START": "start_date",
        "STOP": "stop_date",
        "PATIENT": "patient_id",
        "ENCOUNTER": "encounter_id",
        "SYSTEM": "code_system",
        "CODE": "condition_code",
        "DESCRIPTION": "condition_description",
    })
    cond.to_csv(PROC_DIR / "conditions_clinical.csv", index=False)

    summary["conditions"] = {
        "source_rows": src_cond_rows,
        "output_rows": len(cond),
        "duplicate_rows": int(cond.drop(columns=["condition_id"]).duplicated().sum()),
        "orphan_patients": 0,
        "orphan_encounters": 0,
        "date_min": str(cond["start_date"].min()),
        "date_max": str(cond["start_date"].max()),
        "ongoing_count": int(cond["is_ongoing"].sum()),
        "category_counts": {k: int(v) for k, v in cond["condition_category"].value_counts().items()},
        "clinical_disorder_true": int(cond["is_clinical_disorder"].sum()),
        "clinical_disorder_false": int((~cond["is_clinical_disorder"]).sum()),
    }

    # ------------------------------------------------------------------
    # 2. Procedures ETL
    # ------------------------------------------------------------------
    proc = pd.read_csv(RAW_DIR / "procedures.csv", low_memory=False)
    src_proc_rows = len(proc)
    proc_start_dt = pd.to_datetime(proc["START"], errors="raise", utc=True)
    proc_stop_dt = pd.to_datetime(proc["STOP"], errors="coerce", utc=True)
    proc["start_date"] = proc_start_dt.dt.strftime("%Y-%m-%d")
    proc["stop_date"] = proc_stop_dt.dt.strftime("%Y-%m-%d")
    proc["start_datetime"] = proc["START"]
    proc["stop_datetime"] = proc["STOP"]
    proc["CODE"] = proc["CODE"].astype("int64")
    proc["BASE_COST"] = pd.to_numeric(proc["BASE_COST"], errors="raise").round(2)
    proc["REASONCODE"] = proc["REASONCODE"].apply(lambda x: str(int(x)) if pd.notna(x) else "")
    proc["REASONDESCRIPTION"] = proc["REASONDESCRIPTION"].fillna("")

    proc = proc.sort_values(["start_datetime", "PATIENT", "ENCOUNTER", "CODE"], kind="mergesort").reset_index(drop=True)
    proc.insert(0, "procedure_id", [f"PRC_{i:06d}" for i in range(1, len(proc) + 1)])

    proc = proc.rename(columns={
        "PATIENT": "patient_id",
        "ENCOUNTER": "encounter_id",
        "SYSTEM": "code_system",
        "CODE": "procedure_code",
        "DESCRIPTION": "procedure_description",
        "BASE_COST": "base_cost",
        "REASONCODE": "reason_code",
        "REASONDESCRIPTION": "reason_description",
    })[
        [
            "procedure_id", "patient_id", "encounter_id", "start_date", "stop_date",
            "start_datetime", "stop_datetime", "code_system", "procedure_code",
            "procedure_description", "base_cost", "reason_code", "reason_description",
        ]
    ]

    assert len(proc) == src_proc_rows == 180579
    assert proc["procedure_id"].nunique() == len(proc)
    assert len(set(proc["patient_id"].astype(str)) - pat_ids) == 0
    assert len(set(proc["encounter_id"].astype(str)) - enc_ids) == 0
    assert (proc["base_cost"] < 0).sum() == 0
    proc.to_csv(PROC_DIR / "procedures_clinical.csv", index=False)

    summary["procedures"] = {
        "source_rows": src_proc_rows,
        "output_rows": len(proc),
        "duplicate_rows": int(proc.drop(columns=["procedure_id"]).duplicated().sum()),
        "orphan_patients": 0,
        "orphan_encounters": 0,
        "date_min": str(proc["start_date"].min()),
        "date_max": str(proc["start_date"].max()),
        "total_base_cost": round(float(proc["base_cost"].sum()), 2),
        "mean_base_cost": round(float(proc["base_cost"].mean()), 2),
        "median_base_cost": round(float(proc["base_cost"].median()), 2),
        "missing_reason_rows": int((proc["reason_code"] == "").sum()),
    }

    # ------------------------------------------------------------------
    # 3. Medications ETL
    # ------------------------------------------------------------------
    med = pd.read_csv(RAW_DIR / "medications.csv", low_memory=False)
    src_med_rows = len(med)
    med_start_dt = pd.to_datetime(med["START"], errors="raise", utc=True)
    med_stop_dt = pd.to_datetime(med["STOP"], errors="coerce", utc=True)
    med["start_date"] = med_start_dt.dt.strftime("%Y-%m-%d")
    med["stop_date"] = med_stop_dt.dt.strftime("%Y-%m-%d")
    med["start_datetime"] = med["START"]
    med["stop_datetime"] = med["STOP"].fillna("")
    med["CODE"] = med["CODE"].astype("int64")
    med["BASE_COST"] = pd.to_numeric(med["BASE_COST"], errors="raise").round(2)
    med["PAYER_COVERAGE"] = pd.to_numeric(med["PAYER_COVERAGE"], errors="raise").round(2)
    med["DISPENSES"] = pd.to_numeric(med["DISPENSES"], errors="raise").astype("int64")
    med["TOTALCOST"] = pd.to_numeric(med["TOTALCOST"], errors="raise").round(2)
    med["REASONCODE"] = med["REASONCODE"].apply(lambda x: str(int(x)) if pd.notna(x) else "")
    med["REASONDESCRIPTION"] = med["REASONDESCRIPTION"].fillna("")

    med = med.sort_values(["start_datetime", "PATIENT", "ENCOUNTER", "CODE"], kind="mergesort").reset_index(drop=True)
    med.insert(0, "medication_id", [f"MED_{i:06d}" for i in range(1, len(med) + 1)])

    # Explicit outlier indicator (preserve original values untouched!)
    med["is_cost_outlier"] = med["TOTALCOST"] > 100000.0

    med = med.rename(columns={
        "PATIENT": "patient_id",
        "PAYER": "payer_id",
        "ENCOUNTER": "encounter_id",
        "CODE": "medication_code",
        "DESCRIPTION": "medication_description",
        "BASE_COST": "base_cost",
        "PAYER_COVERAGE": "payer_coverage",
        "DISPENSES": "dispenses",
        "TOTALCOST": "total_cost",
        "REASONCODE": "reason_code",
        "REASONDESCRIPTION": "reason_description",
    })[
        [
            "medication_id", "patient_id", "encounter_id", "payer_id",
            "start_date", "stop_date", "start_datetime", "stop_datetime",
            "medication_code", "medication_description", "base_cost",
            "payer_coverage", "dispenses", "total_cost", "is_cost_outlier",
            "reason_code", "reason_description",
        ]
    ]

    assert len(med) == src_med_rows == 51578
    assert med["medication_id"].nunique() == len(med)
    assert len(set(med["patient_id"].astype(str)) - pat_ids) == 0
    assert len(set(med["encounter_id"].astype(str)) - enc_ids) == 0
    assert len(set(med["payer_id"].astype(str)) - pay_ids) == 0
    assert (med["total_cost"] < 0).sum() == 0
    med.to_csv(PROC_DIR / "medications_clinical.csv", index=False)

    summary["medications"] = {
        "source_rows": src_med_rows,
        "output_rows": len(med),
        "duplicate_rows": int(med.drop(columns=["medication_id"]).duplicated().sum()),
        "orphan_patients": 0,
        "orphan_encounters": 0,
        "orphan_payers": 0,
        "date_min": str(med["start_date"].min()),
        "date_max": str(med["start_date"].max()),
        "total_cost_sum": round(float(med["total_cost"].sum()), 2),
        "mean_total_cost": round(float(med["total_cost"].mean()), 2),
        "median_total_cost": round(float(med["total_cost"].median()), 2),
        "max_total_cost": round(float(med["total_cost"].max()), 2),
        "outlier_gt_100k_rows": int(med["is_cost_outlier"].sum()),
        "outlier_gt_100k_sum": round(float(med.loc[med["is_cost_outlier"], "total_cost"].sum()), 2),
        "missing_stop_rows": int(med["stop_date"].isna().sum()),
        "missing_reason_rows": int((med["reason_code"] == "").sum()),
    }

    (OUT_DOC_DIR / "phase3a_etl_dq_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
