# Senior Engineering Operating Rules & Guardrails
## Environment: Google Antigravity | Windows PowerShell

### 1. Antigravity & Shell Execution Rules
1. **Operating System & Shell:** The execution shell is Windows PowerShell. Do not issue POSIX-only commands (`cat`, `ls -la`, `export`, `grep`, `head`, `tail`) unless aliased safely in PowerShell. Prefer standard PowerShell cmdlets (`Get-Content`, `Get-ChildItem`, `Select-Object`, `Select-String`, `Measure-Object`) or cross-platform Python scripts.
2. **Escaping and String Literal Handling:** When invoking Python or inline scripts from PowerShell, avoid double quoting within double-quoted scriptblocks that cause tokenization and interpolation errors. Use single-quoted PowerShell strings or execute via Python script files.
3. **Background Process Handling:** Commands running beyond standard execution windows must be managed via tool protocols. Avoid infinite loops or unmonitored polling.

### 2. Workspace & Directory Governance
1. **Approved Directory Layout:**
   - Root: `AGENTS.md`, `README.md`
   - `.agent/rules/`: Operational guardrails (`senior-engineer.md`)
   - `data/raw/`: Read-only source datasets
   - `data/synthetic_extensions/`: Validated synthetic extensions
   - `data/processed/`: Standardized, cleaned datasets ready for analytical modeling
   - `notebooks/`: Exactly the five approved sequentially numbered Jupyter notebooks
   - `sql/`: Schema DDL, data quality tests, and analytical queries
   - `docs/`: Exactly the eight approved business analysis and project tracking documents
   - `powerbi/`: Production-ready Power BI modeling, DAX measure, layout, and reconciliation specifications (`*.md`, `*.dax`). Desktop `.pbix` binary is reserved strictly for manual assembly.
   - `tools/`: Helper utilities and source generation artifacts
2. **No Extraneous Files:** Do not create ad-hoc scratch scripts, duplicate notebook copies (e.g., `-checkpoint.ipynb`, `_v2.ipynb`), or auxiliary folders.

### 3. Notebook Execution & Verification Standard
1. **Execution Protocol:** All notebooks must execute end-to-end without interactive prompts or hidden state dependencies using:
   `jupyter nbconvert --to notebook --execute --inplace "notebooks/<name>.ipynb"`
2. **Deterministic Outputs:** Notebook execution cells must contain actual runtime outputs, visualizations, and statistical tables. Code cells must not end with unhandled exceptions.
3. **Chunking on Large Datasets:** When loading large CSVs (`claims_transactions.csv` ~569MB, `observations.csv` ~151MB), use chunked iteration or selective column loading (`usecols`) to prevent memory exhaustion and execution timeouts.

### 4. Data Warehouse & SQL Standards
1. **Relational Integrity:** All DDL scripts in `sql/schema.sql` must declare primary keys, foreign keys, not-null constraints, and appropriate indexes for fact and dimension tables.
2. **PostgreSQL Environment Verification:** Verify connectivity before attempting schema migrations or data loads. If database credentials or host access are missing or blocked, document the blocker with specificity and mark dependent stages `BLOCKED`. Never fake successful database transactions.
3. **SQL Quality Assurance:** `sql/data_quality_checks.sql` must provide repeatable integrity checks covering primary key uniqueness, foreign key validity, negative financial values, invalid date sequences, and out-of-range occupancy percentages.

### 5. Writing & Communication Standards
1. **Direct, Plain Technical Prose:** Avoid hyperbole, marketing buzzwords, and repetitive AI clichés (e.g., *delve, tapestry, testament, game-changer, robust, seamless, leverage, in conclusion, it is important to note*).
2. **No Emojis & No Watermarks:** Maintain clean, production-grade documentation and code comments.
3. **File Referencing:** All internal document links must use valid relative paths or clickable `file:///` URIs.
