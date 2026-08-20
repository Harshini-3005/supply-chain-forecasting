import pandas as pd
import numpy as np

def clean_and_engineer(df):
    data = df.copy()
    data.columns = [str(c).strip() for c in data.columns]

    for col in ["Units_Sold", "Inventory_Level", "Supplier_Lead_Time",
                "Reorder_Point", "Order_Quantity", "Promotions",
                "Stockout_Events", "Unit_Cost", "Unit_Price", "Forecasted_Demand"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    if "SKU_ID" not in data.columns:
        data["SKU_ID"] = "ALL_PRODUCTS"
    if "Supplier_ID" not in data.columns:
        data["Supplier_ID"] = "UNKNOWN_SUPPLIER"

    if "Units_Sold" not in data.columns:
        raise ValueError("The dataset must contain a sales/demand column that maps to Units_Sold.")

    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data = data.dropna(subset=["Date", "Units_Sold"]).sort_values(["SKU_ID", "Date"])
    data = data.drop_duplicates().copy()

    data["month"] = data["Date"].dt.month
    data["dayofweek"] = data["Date"].dt.dayofweek
    data["day"] = data["Date"].dt.day
    data["weekofyear"] = data["Date"].dt.isocalendar().week.astype(int)

    data["lag_1"] = data.groupby("SKU_ID")["Units_Sold"].shift(1)
    data["lag_7"] = data.groupby("SKU_ID")["Units_Sold"].shift(7)
    data["rolling_mean_7"] = (
        data.groupby("SKU_ID")["Units_Sold"]
        .transform(lambda s: s.shift(1).rolling(7, min_periods=3).mean())
    )

    for col in ["Inventory_Level", "Supplier_Lead_Time", "Promotions", "Unit_Price"]:
        if col not in data.columns:
            data[col] = 0
        data[col] = data[col].fillna(data[col].median() if data[col].notna().any() else 0)

    data["Revenue"] = (
        data["Units_Sold"] * data["Unit_Price"]
        if "Revenue" not in data.columns else pd.to_numeric(data["Revenue"], errors="coerce").fillna(0)
    )
    return data
