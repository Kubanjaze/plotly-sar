# Phase 91 — Plotly Interactive SAR Scatter (v1.0)

## Goal
Create an interactive Plotly scatter plot of pIC50 vs MW colored by scaffold family, saved as offline HTML.

## CLI
```bash
PYTHONUTF8=1 python main.py --compounds data/compounds.csv
```

## Outputs
- `output/sar_scatter.html` — interactive Plotly scatter (offline)
- Console summary

## Logic
1. Load compounds.csv, compute MW from SMILES using RDKit
2. Parse scaffold family from compound_name
3. Create Plotly scatter: x=MW, y=pIC50, color=family, hover=compound_name+SMILES
4. Save as standalone HTML

## Key Concepts
- Plotly express scatter with color groups
- RDKit molecular weight calculation
- Offline HTML export

## Verification Checklist
- [ ] `--help` works
- [ ] MW computed for all 45 compounds
- [ ] HTML file saved and contains Plotly data
- [ ] Scatter colored by scaffold family

## Risks
- None significant
