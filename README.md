# AI-Based Supply Chain Demand Forecasting & Inventory Optimization System

## Ready-to-run project

This ZIP contains the complete project structure, Python source code, database schema, Streamlit dashboard, training pipeline, a runnable sample dataset, and a script to download the selected Kaggle dataset.

### Selected Kaggle dataset
**High-Dimensional Supply Chain Inventory Dataset**
Handle: `ziya07/high-dimensional-supply-chain-inventory-dataset`

Dataset page:
https://www.kaggle.com/datasets/ziya07/high-dimensional-supply-chain-inventory-dataset

The public dataset contains daily SKU-level supply-chain information including demand, inventory, supplier lead times, reorder policies, promotions, stockout events, costs, prices, and forecast-related fields.

## Quick start

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run_project.py
```

`run_project.py` will:
1. Try to download the Kaggle dataset automatically.
2. Keep the included sample CSV as a fallback if Kaggle is unavailable.
3. Train the XGBoost demand forecasting model.
4. Start the Streamlit dashboard.

You can also run each step manually:

```powershell
python download_kaggle_dataset.py
python train.py
streamlit run app.py
```

## Main features
- Executive KPI dashboard
- Historical demand analysis
- XGBoost demand forecasting
- Model MAE and RMSE evaluation
- Inventory status classification
- Safety stock calculation
- Reorder point calculation
- Recommended order quantity
- Stockout and overstock risk detection
- Supplier analytics
- Product-level filtering
- PostgreSQL database schema

## Folder structure

```text
AI_SUPPLY_CHAIN_FORECASTING_COMPLETE/
├── app.py
├── run_project.py
├── download_kaggle_dataset.py
├── train.py
├── requirements.txt
├── README.md
├── data/
│   ├── raw/
│   │   └── sample_supply_chain_data.csv
│   └── processed/
├── models/
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── forecasting.py
│   ├── inventory.py
│   └── supplier_analytics.py
├── database/
│   └── schema.sql
└── notebooks/
    └── EDA_and_Modeling.ipynb
```
