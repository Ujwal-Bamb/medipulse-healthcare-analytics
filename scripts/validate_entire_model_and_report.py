"""
Comprehensive Programmatic Validation Suite
Validates all TMDL files, relationships, DAX measures, and PBIR report visuals.
"""

from pathlib import Path
import json
import re
import requests
import jsonschema

WORKSPACE_ROOT = Path("c:/Almabetter/Projects/medipulse_healthcare_analytics")
POWERBI_DIR = WORKSPACE_ROOT / "powerbi"
MODEL_DIR = POWERBI_DIR / "MediPulse_Dashboard.SemanticModel" / "definition"
REPORT_DIR = POWERBI_DIR / "MediPulse_Dashboard.Report" / "definition"
TABLES_DIR = MODEL_DIR / "tables"
PAGES_DIR = REPORT_DIR / "pages"

errors = []
warnings = []

print("=" * 60)
print("1. VALIDATING TMDL MODEL DEFINITIONS & RELATIONSHIPS")
print("=" * 60)

# Check model.tmdl
model_tmdl = MODEL_DIR / "model.tmdl"
if not model_tmdl.exists():
    errors.append(f"Missing {model_tmdl}")
else:
    print("Found model.tmdl")

# Extract tables, columns, measures
tables = {}
for tmdl_file in TABLES_DIR.glob("*.tmdl"):
    t_name = tmdl_file.stem
    content = tmdl_file.read_text(encoding="utf-8")
    lines = content.splitlines()
    
    cols = []
    measures = []
    
    in_measure = False
    current_meas_name = None
    
    for idx, line in enumerate(lines):
        line_str = line.strip()
        if line_str.startswith("column "):
            m = re.match(r"column\s+(?:'([^']+)'|([^\s\t=]+))", line_str)
            if m:
                cols.append(m.group(1) or m.group(2))
        elif line_str.startswith("measure "):
            m = re.match(r"measure\s+(?:'([^']+)'|([^\s=]+))\s*=", line_str)
            if m:
                current_meas_name = m.group(1) or m.group(2)
                measures.append(current_meas_name)
                in_measure = True
        elif in_measure:
            # Check for bad concatenation in DAX
            if line_str.startswith("formatString:") or line_str.startswith("displayFolder:"):
                in_measure = False
            elif "formatString:" in line_str or "displayFolder:" in line_str:
                errors.append(f"Corrupted metadata in measure '{current_meas_name}' at line {idx+1} in {tmdl_file.name}: {line_str}")
    
    tables[t_name] = {"columns": cols, "measures": measures}
    print(f"Table '{t_name}': {len(cols)} columns, {len(measures)} measures")

# Check relationships
rel_file = MODEL_DIR / "relationships.tmdl"
if not rel_file.exists():
    errors.append(f"Missing {rel_file}")
else:
    rel_content = rel_file.read_text(encoding="utf-8")
    rels = rel_content.split("relationship ")
    active_rels = 0
    inactive_rels = 0
    for r in rels:
        r = r.strip()
        if not r:
            continue
        lines = r.splitlines()
        rel_name = lines[0].strip()
        from_col = None
        to_col = None
        is_active = True
        for l in lines[1:]:
            l_str = l.strip()
            if l_str.startswith("fromColumn:"):
                from_col = l_str.split("fromColumn:")[1].strip()
            elif l_str.startswith("toColumn:"):
                to_col = l_str.split("toColumn:")[1].strip()
            elif "isActive: false" in l_str:
                is_active = False
        
        if is_active:
            active_rels += 1
        else:
            inactive_rels += 1
            
        # Verify from_col and to_col exist
        if from_col and "." in from_col:
            ft, fc = from_col.split(".", 1)
            fc = fc.strip("'")
            if ft not in tables:
                errors.append(f"Relationship '{rel_name}' references non-existent fromTable '{ft}'")
            elif fc not in tables[ft]["columns"]:
                errors.append(f"Relationship '{rel_name}' references non-existent fromColumn '{fc}' in '{ft}'")
        if to_col and "." in to_col:
            tt, tc = to_col.split(".", 1)
            tc = tc.strip("'")
            if tt not in tables:
                errors.append(f"Relationship '{rel_name}' references non-existent toTable '{tt}'")
            elif tc not in tables[tt]["columns"]:
                errors.append(f"Relationship '{rel_name}' references non-existent toColumn '{tc}' in '{tt}'")
                
    print(f"Validated relationships: {active_rels} active, {inactive_rels} inactive.")

print("\n" + "=" * 60)
print("2. VALIDATING PBIR REPORT, PAGES & VISUALS")
print("=" * 60)

# Validate pages.json
pages_meta = PAGES_DIR / "pages.json"
if not pages_meta.exists():
    errors.append(f"Missing {pages_meta}")
else:
    with open(pages_meta, "r", encoding="utf-8") as f:
        meta_data = json.load(f)
    print(f"pages.json valid, activePage: {meta_data.get('activePageName')}, pages: {len(meta_data.get('pageOrder', []))}")

# Setup schema validator for visualContainer
schema_url = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.1.0/schema.json"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
schema_cache = {}

def get_schema(url):
    if "schema.embedded.json" in url:
        url = url.replace("schema.embedded.json", "schema-embedded.json")
    if url in schema_cache:
        return schema_cache[url]
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    data = r.json()
    schema_cache[url] = data
    return data

main_schema = get_schema(schema_url)

class CustomResolver(jsonschema.RefResolver):
    def resolve_remote(self, uri):
        return get_schema(uri)

total_visuals_validated = 0

for page_dir in PAGES_DIR.iterdir():
    if not page_dir.is_dir():
        continue
    page_json = page_dir / "page.json"
    if not page_json.exists():
        errors.append(f"Missing page.json in {page_dir.name}")
        continue
    
    with open(page_json, "r", encoding="utf-8") as f:
        p_data = json.load(f)
    p_name = p_data.get("displayName", page_dir.name)
    canvas_w = p_data.get("width", 1280)
    canvas_h = p_data.get("height", 720)
    print(f"\nValidating Page '{p_name}' ({page_dir.name}):")
    
    visuals_dir = page_dir / "visuals"
    if not visuals_dir.exists():
        errors.append(f"Missing visuals directory in {page_dir.name}")
        continue
    
    page_visuals = list(visuals_dir.glob("*/visual.json"))
    print(f"  Found {len(page_visuals)} visuals")
    
    for v_file in page_visuals:
        with open(v_file, "r", encoding="utf-8") as f:
            v_data = json.load(f)
            
        # 1. Schema validation
        try:
            res = CustomResolver(base_uri=schema_url, referrer=main_schema)
            v = jsonschema.Draft7Validator(main_schema, resolver=res)
            v.validate(v_data)
        except jsonschema.ValidationError as ve:
            errors.append(f"Schema error in {v_file}: {ve.message}")
            
        # 2. Position bounds check
        pos = v_data.get("position", {})
        vx = pos.get("x", 0)
        vy = pos.get("y", 0)
        vw = pos.get("width", 0)
        vh = pos.get("height", 0)
        
        if vx + vw > canvas_w:
            errors.append(f"Visual {v_data['name']} exceeds canvas width: {vx} + {vw} = {vx+vw} > {canvas_w}")
        if vy + vh > canvas_h:
            errors.append(f"Visual {v_data['name']} exceeds canvas height: {vy} + {vh} = {vy+vh} > {canvas_h}")
            
        # 3. Reference validation against TMDL model
        query_state = v_data.get("visual", {}).get("query", {}).get("queryState", {})
        for role, role_def in query_state.items():
            for proj in role_def.get("projections", []):
                field = proj.get("field", {})
                if "Measure" in field:
                    entity = field["Measure"]["Expression"]["SourceRef"]["Entity"]
                    prop = field["Measure"]["Property"]
                    if entity not in tables:
                        errors.append(f"Visual {v_data['name']} references non-existent entity '{entity}'")
                    elif prop not in tables[entity]["measures"]:
                        errors.append(f"Visual {v_data['name']} references non-existent measure '{prop}' in '{entity}'")
                elif "Column" in field:
                    entity = field["Column"]["Expression"]["SourceRef"]["Entity"]
                    prop = field["Column"]["Property"]
                    if entity not in tables:
                        errors.append(f"Visual {v_data['name']} references non-existent entity '{entity}'")
                    elif prop not in tables[entity]["columns"]:
                        errors.append(f"Visual {v_data['name']} references non-existent column '{prop}' in '{entity}'")
                        
        total_visuals_validated += 1

print("\n" + "=" * 60)
print("VALIDATION SUMMARY")
print("=" * 60)
print(f"Total Visuals Validated: {total_visuals_validated}")
print(f"Total Errors Found: {len(errors)}")
print(f"Total Warnings Found: {len(warnings)}")

if errors:
    print("\nERRORS:")
    for e in errors:
        print(f"  - [FAIL] {e}")
else:
    print("\nALL CHECKS PASSED: 100% Schema, Model, Field Reference & Boundary Integrity!")
