# Phase 91 — Plotly Interactive SAR Scatter (v1.1)

## Goal
Create an interactive Plotly scatter plot of pIC50 vs MW colored by scaffold family, saved as offline HTML.

## CLI
```bash
PYTHONUTF8=1 python main.py --compounds data/compounds.csv
```

## Outputs
- `output/sar_scatter.html` — interactive Plotly scatter with hover data
- Console summary with MW/pIC50 ranges and per-family statistics

## Logic
1. Load compounds.csv, compute MW from SMILES using RDKit Descriptors.MolWt
2. Parse scaffold family from compound_name prefix
3. Plotly express scatter: x=MW, y=pIC50, color=family (FAMILY_COLORS palette)
4. Hover shows compound_name and SMILES
5. Save as standalone HTML with embedded plotly.js

## Key Concepts
- Plotly express scatter with color_discrete_map
- RDKit molecular weight calculation
- Offline HTML export (include_plotlyjs=True)

## Verification Checklist
- [x] `--help` works
- [x] MW computed for all 45/45 compounds
- [x] HTML file saved (output/sar_scatter.html)
- [x] Scatter colored by 6 scaffold families
- [x] Per-family stats printed

## Results
- MW range: 80.1 - 265.2 Da
- pIC50 range: 5.75 - 8.55
- ind family: highest avg pIC50 (7.90), moderate MW (144.2)
- naph family: highest avg MW (224.3)
- No correlation between MW and pIC50 across families

## Deviations
- None

## Risks
- None
