"""Rebuild the cleaned dataset from the preserved original Excel workbook."""
from pathlib import Path
import pandas as pd
import json

ROOT = Path(__file__).parent
SOURCE = ROOT / "data" / "raw" / "Ecommerce_Sales_Original.xlsx"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_excel(SOURCE, sheet_name="Data")
before_rows = len(df)
before_missing = int(df.isna().sum().sum())

for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].astype("string").str.strip()

for col in ["Order Date", "Ship Date"]:
    df[col] = pd.to_datetime(df[col], errors="coerce")
for col in ["Year", "Postal Code", "Quantity"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
for col in ["Sales", "Discount", "Profit"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.drop_duplicates().reset_index(drop=True)
df.to_csv(OUT / "ecommerce_sales_cleaned.csv", index=False, encoding="utf-8-sig")
df.to_excel(OUT / "ecommerce_sales_cleaned.xlsx", index=False)

report = {
    "rows_before": before_rows,
    "rows_after": len(df),
    "exact_duplicates_removed": before_rows - len(df) - 0,
    "missing_values_before": before_missing,
    "missing_values_after": int(df.isna().sum().sum()),
    "note": "Negative profits are retained as valid business outcomes."
}
(OUT / "cleaning_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print("Cleaning complete. Output saved in data/processed/")
