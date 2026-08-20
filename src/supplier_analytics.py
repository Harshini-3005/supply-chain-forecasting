import pandas as pd

def supplier_summary(df):
    data = df.copy()
    if "Supplier_ID" not in data.columns:
        return pd.DataFrame()

    agg = data.groupby("Supplier_ID").agg(
        Average_Lead_Time=("Supplier_Lead_Time", "mean"),
        Total_Units_Sold=("Units_Sold", "sum"),
        Average_Inventory=("Inventory_Level", "mean"),
        Average_Revenue=("Revenue", "mean")
    ).reset_index()

    if "Stockout_Events" in data.columns:
        stockout = data.groupby("Supplier_ID")["Stockout_Events"].mean().reset_index(name="Stockout_Rate")
        agg = agg.merge(stockout, on="Supplier_ID", how="left")
    else:
        agg["Stockout_Rate"] = 0

    max_lead = max(float(agg["Average_Lead_Time"].max()), 1)
    max_stockout = max(float(agg["Stockout_Rate"].max()), 0.01)
    agg["Supplier_Score"] = (
        100
        - 50 * (agg["Average_Lead_Time"] / max_lead)
        - 50 * (agg["Stockout_Rate"] / max_stockout)
    ).clip(0, 100).round(1)
    return agg.sort_values("Supplier_Score", ascending=False)
