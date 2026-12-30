# Power BI Project Guide

This folder contains the version-controlled Power BI Project (`MediPulse_Dashboard.pbip`).

- `MediPulse_Dashboard.pbip`: entry point opened in Power BI Desktop.
- `MediPulse_Dashboard.Report/`: PBIR report definition containing 6 pages, 147 visuals, 36 sidebar navigation buttons, theme JSON, and image assets (`StaticResources/`).
- `MediPulse_Dashboard.SemanticModel/`: TMDL semantic model containing 27 tables (21 model tables and 6 auto-generated date tables), 191 DAX measures (`tables/_Measures.tmdl`), and 41 relationships (`relationships.tmdl`).
- `diagramLayout.json`: Model View layout metadata.

## How to Open and Refresh
1. Open `MediPulse_Dashboard.pbip` in Power BI Desktop with the **Power BI Project (.pbip)** preview feature enabled.
2. Click **Home > Refresh** to rebuild the local `.pbi/cache.abf` cache (ignored by Git).
3. Use `Ctrl+Click` on the left sidebar (in Edit mode) or the bottom page tabs to switch between all six pages.

Note: refreshing `Fact_Claim` and `Fact_Claim_Transaction` requires generating `data/processed/claims_cleaned.csv` and `claims_transactions_cleaned.csv` locally. See [`../data/README.md`](../data/README.md).
