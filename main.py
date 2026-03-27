"""Phase 91 — Plotly Interactive SAR Scatter: pIC50 vs MW colored by scaffold family."""
import sys
import os

if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

import argparse
import pandas as pd
import plotly.express as px
from rdkit import Chem, RDLogger
from rdkit.Chem import Descriptors

RDLogger.DisableLog("rdApp.*")

FAMILY_COLORS = {
    "benz": "#4C72B0", "naph": "#DD8452", "ind": "#55A868",
    "quin": "#C44E52", "pyr": "#8172B2", "bzim": "#937860",
    "other": "#808080",
}


def compute_mw(smiles: str) -> float:
    """Compute molecular weight from SMILES."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return float("nan")
    return round(Descriptors.MolWt(mol), 2)


def main():
    parser = argparse.ArgumentParser(
        description="Interactive Plotly scatter: pIC50 vs MW colored by scaffold family.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--compounds", default="data/compounds.csv", help="Path to compounds CSV")
    args = parser.parse_args()

    os.makedirs("output", exist_ok=True)

    df = pd.read_csv(args.compounds)
    print(f"Loaded {len(df)} compounds from {args.compounds}")

    # Compute MW
    df["mw"] = df["smiles"].apply(compute_mw)
    valid = df["mw"].notna().sum()
    print(f"Computed MW for {valid}/{len(df)} compounds")

    # Parse family
    df["family"] = df["compound_name"].apply(lambda x: x.split("_")[0])

    # Create scatter plot
    fig = px.scatter(
        df,
        x="mw",
        y="pic50",
        color="family",
        color_discrete_map=FAMILY_COLORS,
        hover_data=["compound_name", "smiles"],
        title="SAR Scatter: pIC50 vs Molecular Weight",
        labels={"mw": "Molecular Weight (Da)", "pic50": "pIC50", "family": "Scaffold Family"},
    )
    fig.update_traces(marker=dict(size=10, line=dict(width=1, color="white")))
    fig.update_layout(
        width=900,
        height=600,
        template="plotly_white",
    )

    html_path = "output/sar_scatter.html"
    fig.write_html(html_path, include_plotlyjs=True)
    print(f"Interactive scatter saved: {html_path}")

    # Summary
    print(f"\nMW range: {df['mw'].min():.1f} - {df['mw'].max():.1f} Da")
    print(f"pIC50 range: {df['pic50'].min():.2f} - {df['pic50'].max():.2f}")
    for fam in sorted(df["family"].unique()):
        sub = df[df["family"] == fam]
        print(f"  {fam}: n={len(sub)}, avg pIC50={sub['pic50'].mean():.2f}, avg MW={sub['mw'].mean():.1f}")


if __name__ == "__main__":
    main()
