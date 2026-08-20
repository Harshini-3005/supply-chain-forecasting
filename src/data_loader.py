from pathlib import Path
import pandas as pd
from src.config import RAW_DATA_DIR

COLUMN_ALIASES = {
    "SKU": "SKU_ID",
    "SKU_ID": "SKU_ID",
    "sku": "SKU_ID",
    "Date": "Date",
    "date": "Date",
    "Units Sold": "Units_Sold",
    "Units_Sold": "Units_Sold",
    "Number of products sold": "Units_Sold",
    "Inventory levels": "Inventory_Level",
    "Inventory_Level": "Inventory_Level",
    "Stock levels": "Inventory_Level",
    "Lead times": "Supplier_Lead_Time",
    "Supplier lead time": "Supplier_Lead_Time",
    "Supplier_Lead_Time": "Supplier_Lead_Time",
    "Lead_Time": "Supplier_Lead_Time",
    "Supplier name": "Supplier_ID",
    "Supplier_ID": "Supplier_ID",
    "Revenue generated": "Revenue",
    "Revenue": "Revenue",
    "Price": "Unit_Price",
    "Unit Price": "Unit_Price",
    "Unit_Price": "Unit_Price",
    "Costs": "Unit_Cost",
    "Unit_Cost": "Unit_Cost",
}

def available_csv_files():
    return sorted(RAW_DATA_DIR.glob("*.csv"))

def load_dataset(path=None):
    files = available_csv_files() if path is None else [Path(path)]
    if not files:
        raise FileNotFoundError("No CSV dataset found in data/raw.")
    # Prefer Kaggle dataset over included sample when it exists.
    files = sorted(files, key=lambda p: (p.name.startswith("sample_"), p.name))
    df = pd.read_csv(files[0])
    df = df.rename(columns={c: COLUMN_ALIASES.get(c, c) for c in df.columns})
    if "Date" not in df.columns:
        # Create a date index only if the dataset does not contain dates.
        df["Date"] = pd.date_range("2025-01-01", periods=len(df), freq="D")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).copy()
    return df, files[0].name
