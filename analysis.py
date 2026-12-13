"""Reusable analysis pipeline for Nassau Candy profitability project.
Run: python analysis.py --input data/nassau_candy.csv --output outputs
"""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

REQUIRED = ["Sales", "Gross Profit", "Cost", "Units"]

def read_file(path):
    path = Path(path)
    if path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    return pd.read_csv(path)

def prepare(df):
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}. Found: {list(df.columns)}")
    for c in REQUIRED:
        df[c] = pd.to_numeric(df[c].astype(str).str.replace(",", "", regex=False).str.replace("$", "", regex=False), errors="coerce")
    for c in ["Order Date", "Ship Date"]:
        if c in df.columns:
            df[c] = pd.to_datetime(df[c], errors="coerce")
    for c in ["Division", "Product Name", "Region", "State/Province", "City"]:
        if c in df.columns:
            df[c] = df[c].astype("string").str.strip()
    df["Data Issue"] = np.select(
        [df["Sales"].isna(), df["Gross Profit"].isna(), df["Cost"].isna(), df["Sales"] <= 0, df["Units"].isna() | (df["Units"] <= 0)],
        ["Missing sales", "Missing gross profit", "Missing cost", "Non-positive sales", "Missing/non-positive units"],
        default="Valid")
    valid = df[(df["Sales"] > 0) & df["Sales"].notna() & df["Gross Profit"].notna() & df["Cost"].notna()].copy()
    valid["Gross Margin %"] = valid["Gross Profit"].div(valid["Sales"]).mul(100)
    valid["Profit per Unit"] = np.where(valid["Units"] > 0, valid["Gross Profit"] / valid["Units"], np.nan)
    return df, valid

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="CSV or Excel dataset path")
    parser.add_argument("--output", default="outputs")
    args = parser.parse_args()
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    raw = read_file(args.input)
    df, valid = prepare(raw)
    product_col = "Product Name" if "Product Name" in valid.columns else "Product ID" if "Product ID" in valid.columns else None
    results = {
        "data_quality.csv": df["Data Issue"].value_counts(dropna=False).rename_axis("Issue").reset_index(name="Rows"),
    }
    if product_col:
        p = valid.groupby(product_col, dropna=False, as_index=False).agg(Sales=("Sales","sum"), Profit=("Gross Profit","sum"), Cost=("Cost","sum"), Units=("Units","sum"))
        p["Gross Margin %"] = p["Profit"].div(p["Sales"]).mul(100)
        p["Profit per Unit"] = np.where(p["Units"] > 0, p["Profit"] / p["Units"], np.nan)
        p["Revenue Contribution %"] = p["Sales"] / p["Sales"].sum() * 100
        p["Profit Contribution %"] = p["Profit"] / p["Profit"].sum() * 100 if p["Profit"].sum() else np.nan
        p = p.sort_values("Profit", ascending=False)
        p["Cumulative Revenue %"] = p["Revenue Contribution %"].cumsum()
        p["Cumulative Profit %"] = p["Profit Contribution %"].cumsum()
        results["product_profitability.csv"] = p
    if "Division" in valid.columns:
        d = valid.groupby("Division", dropna=False, as_index=False).agg(Sales=("Sales","sum"), Profit=("Gross Profit","sum"), Cost=("Cost","sum"), Units=("Units","sum"))
        d["Gross Margin %"] = d["Profit"].div(d["Sales"]).mul(100)
        results["division_performance.csv"] = d.sort_values("Profit", ascending=False)
    if "Order Date" in valid.columns:
        dated = valid.dropna(subset=["Order Date"]).copy()
        dated["Month"] = dated["Order Date"].dt.to_period("M").astype(str)
        results["monthly_trends.csv"] = dated.groupby("Month", as_index=False).agg(Sales=("Sales","sum"), Profit=("Gross Profit","sum"))
    for name, table in results.items():
        table.to_csv(out / name, index=False)
    summary = [
        "# Automated Analysis Summary", "",
        f"- Raw rows: {len(df):,}",
        f"- Valid rows used for sales/profit analysis: {len(valid):,}",
        f"- Total revenue: {valid['Sales'].sum():,.2f}",
        f"- Total gross profit: {valid['Gross Profit'].sum():,.2f}",
        f"- Weighted gross margin: {(valid['Gross Profit'].sum()/valid['Sales'].sum()*100):.2f}%" if valid["Sales"].sum() else "- Weighted gross margin: N/A",
        "", "## Data-quality counts", df["Data Issue"].value_counts(dropna=False).to_string(),
        "", "Note: these metrics reflect the supplied dataset and cleaning rules; investigate data issues before final submission."
    ]
    (out / "summary.md").write_text("\n".join(summary), encoding="utf-8")
    print("\n".join(summary))
    print(f"\nSaved output files to: {out.resolve()}")

if __name__ == "__main__":
    main()
