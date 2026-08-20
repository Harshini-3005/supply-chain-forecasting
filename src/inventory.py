import numpy as np
import pandas as pd

def calculate_inventory_metrics(df):
    data = df.copy()
    avg_demand = data.groupby("SKU_ID")["Units_Sold"].transform("mean")
    demand_std = data.groupby("SKU_ID")["Units_Sold"].transform("std").fillna(0)

    lead = pd.to_numeric(data.get("Supplier_Lead_Time", 7), errors="coerce")
    if not isinstance(lead, pd.Series):
        lead = pd.Series(7, index=data.index)
    lead = lead.fillna(7).clip(lower=1)

    safety_stock = 1.65 * demand_std * np.sqrt(lead)
    reorder_point = avg_demand * lead + safety_stock

    stock = pd.to_numeric(data.get("Inventory_Level", 0), errors="coerce")
    if not isinstance(stock, pd.Series):
        stock = pd.Series(0, index=data.index)
    stock = stock.fillna(0)

    recommended_qty = np.maximum(0, np.ceil(reorder_point - stock))
    status = np.where(stock < safety_stock, "HIGH STOCKOUT RISK",
             np.where(stock < reorder_point, "REORDER NOW",
             np.where(stock > reorder_point * 2.5, "OVERSTOCK", "HEALTHY")))

    data["Safety_Stock"] = safety_stock
    data["Calculated_Reorder_Point"] = reorder_point
    data["Recommended_Order_Quantity"] = recommended_qty.astype(int)
    data["Inventory_Status"] = status
    return data
