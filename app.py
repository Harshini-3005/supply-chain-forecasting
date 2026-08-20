import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from src.data_loader import load_dataset
from src.preprocessing import clean_and_engineer
from src.inventory import calculate_inventory_metrics
from src.supplier_analytics import supplier_summary
from src.forecasting import load_model
from src.config import MODEL_PATH

st.set_page_config(page_title="Supply Chain AI", page_icon="📦", layout="wide")

@st.cache_data
def get_data():
    raw, source = load_dataset()
    data = clean_and_engineer(raw)
    data = calculate_inventory_metrics(data)
    return data, source

st.title("📦 AI-Based Supply Chain Demand Forecasting & Inventory Optimization")
st.caption("End-to-end supply chain analytics • Machine learning • Inventory intelligence")

try:
    df, source = get_data()
except Exception as e:
    st.error(f"Unable to load data: {e}")
    st.stop()

st.sidebar.success(f"Dataset: {source}")
st.sidebar.header("Filters")

sku_options = ["All"] + sorted(df["SKU_ID"].astype(str).unique().tolist())
selected_sku = st.sidebar.selectbox("Select Product / SKU", sku_options)
filtered = df if selected_sku == "All" else df[df["SKU_ID"].astype(str) == selected_sku]

if "Region" in filtered.columns:
    regions = ["All"] + sorted(filtered["Region"].dropna().astype(str).unique().tolist())
    selected_region = st.sidebar.selectbox("Select Region", regions)
    if selected_region != "All":
        filtered = filtered[filtered["Region"].astype(str) == selected_region]

page = st.sidebar.radio("Navigate", [
    "Executive Dashboard", "Demand Forecast", "Inventory Intelligence",
    "Supplier Analytics", "Raw Data"
])

if page == "Executive Dashboard":
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Demand", f"{filtered['Units_Sold'].sum():,.0f}")
    c2.metric("Revenue", f"{filtered['Revenue'].sum():,.0f}")
    c3.metric("Average Inventory", f"{filtered['Inventory_Level'].mean():,.0f}")
    c4.metric("High-Risk / Reorder", int(filtered["Inventory_Status"].isin(["HIGH STOCKOUT RISK", "REORDER NOW"]).sum()))

    left, right = st.columns(2)
    with left:
        daily = filtered.groupby("Date", as_index=False)["Units_Sold"].sum()
        fig = px.line(daily, x="Date", y="Units_Sold", title="Demand Trend")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        status = filtered["Inventory_Status"].value_counts().reset_index()
        status.columns = ["Status", "Count"]
        fig = px.pie(status, names="Status", values="Count", title="Inventory Health")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top Products by Demand")
    top = filtered.groupby("SKU_ID", as_index=False)["Units_Sold"].sum().sort_values("Units_Sold", ascending=False).head(10)
    st.plotly_chart(px.bar(top, x="SKU_ID", y="Units_Sold", title="Top SKU Demand"), use_container_width=True)

elif page == "Demand Forecast":
    st.subheader("Demand Forecasting")
    if MODEL_PATH.exists():
        bundle = load_model()
        st.success("XGBoost model is trained and ready.")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("MAE", f"{bundle['metrics']['MAE']:.2f}")
        m2.metric("RMSE", f"{bundle['metrics']['RMSE']:.2f}")
        m3.metric("Training Rows", bundle["metrics"]["Training Rows"])
        m4.metric("Test Rows", bundle["metrics"]["Test Rows"])

        model_data = filtered.dropna(subset=bundle["features"]).copy()
        if not model_data.empty:
            model_data["Predicted_Demand"] = bundle["model"].predict(model_data[bundle["features"]])
            chart = model_data.groupby("Date", as_index=False)[["Units_Sold", "Predicted_Demand"]].mean()
            long = chart.melt("Date", var_name="Series", value_name="Demand")
            st.plotly_chart(px.line(long, x="Date", y="Demand", color="Series",
                                    title="Actual vs Predicted Demand"), use_container_width=True)
        else:
            st.warning("Not enough engineered feature rows for the selected filter.")
    else:
        st.warning("Model not trained yet. Run: python train.py")

elif page == "Inventory Intelligence":
    st.subheader("Inventory Intelligence")
    latest = filtered.sort_values("Date").groupby("SKU_ID", as_index=False).tail(1)
    show_cols = [c for c in [
        "SKU_ID", "Inventory_Level", "Units_Sold", "Safety_Stock",
        "Calculated_Reorder_Point", "Recommended_Order_Quantity", "Inventory_Status"
    ] if c in latest.columns]
    st.dataframe(latest[show_cols].sort_values("Inventory_Status"), use_container_width=True)

    status_counts = latest["Inventory_Status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Products"]
    st.plotly_chart(px.bar(status_counts, x="Status", y="Products", title="Inventory Status Summary"),
                    use_container_width=True)

elif page == "Supplier Analytics":
    st.subheader("Supplier Performance")
    summary = supplier_summary(filtered)
    if summary.empty:
        st.info("Supplier information is not available in this dataset.")
    else:
        st.dataframe(summary, use_container_width=True)
        st.plotly_chart(px.bar(summary, x="Supplier_ID", y="Supplier_Score",
                               title="Supplier Score"), use_container_width=True)

else:
    st.subheader("Data Preview")
    st.dataframe(filtered.tail(500), use_container_width=True)
    st.write("Rows:", len(filtered), "Columns:", len(filtered.columns))
