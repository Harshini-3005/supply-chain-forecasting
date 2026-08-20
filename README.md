# Supply Chain Demand Forecasting & Inventory Optimization System 📦📈

An end-to-end **supply chain analytics system** that forecasts product demand, detects stockout and overstock risks, and generates data-driven inventory reorder recommendations — all wrapped in an interactive Streamlit dashboard.

## ✨ Features

- 📊 **Demand Forecasting** — Predicts future product demand using an XGBoost-based machine learning model
- ⚠️ **Stockout & Overstock Risk Detection** — Flags inventory items at risk of running out or being overstocked based on forecasted demand vs. current stock levels
- 🔁 **Reorder Recommendations** — Generates actionable inventory reorder suggestions to optimize stock levels
- 🏭 **Supplier Analytics** — Analyzes supplier performance and reliability metrics
- 📈 **Interactive Dashboard** — Streamlit-powered dashboard covering demand trends, inventory intelligence, supplier analytics, and key business KPIs
- 🗄️ **SQL-Backed Data Layer** — Structured storage and querying of processed supply chain data
- 📉 **Rich Visualizations** — Interactive charts and graphs built with Plotly for deeper data exploration

## 🛠️ Tech Stack

- **Language:** Python
- **Machine Learning:** XGBoost
- **Data Processing:** Pandas
- **Database:** SQL
- **Visualization:** Plotly
- **Dashboard/UI:** Streamlit

## 🚀 Getting Started

### Prerequisites
- Python 3.8+

### Installation

```bash
git clone https://github.com/Harshini-3005/supply-chain-forecasting.git
cd supply-chain-forecasting
pip install -r requirements.txt
```

### Usage

1. **Download and prepare the dataset:**
```bash
   python download_kaggle_dataset.py
```
2. **Train the forecasting model:**
```bash
   python train.py
```
3. **Run the full pipeline (optional, if applicable):**
```bash
   python run_project.py
```
4. **Launch the dashboard:**
```bash
   streamlit run app.py
```

## 📂 Project Structure
├── assets/ # Static assets for the dashboard
├── data/
│ ├── raw/ # Raw dataset files
│ └── processed/ # Cleaned & engineered data
├── database/ # SQL schema and database files
├── models/ # Trained model artifacts (demand_model.pkl)
├── notebooks/ # Exploratory data analysis & modeling notebooks
├── reports/ # Generated reports and outputs
├── src/
│ ├── data_loader.py # Dataset loading
│ ├── preprocessing.py # Data cleaning & feature engineering
│ ├── inventory.py # Inventory metrics calculation
│ ├── supplier_analytics.py # Supplier performance analysis
│ ├── forecasting.py # Model loading & demand prediction
│ └── config.py # Project configuration
├── app.py # Streamlit dashboard entry point
├── train.py # Model training script
├── run_project.py # Pipeline runner
└── requirements.txt


## 🎯 How It Works

1. **Data Ingestion** — Load and clean raw supply chain data
2. **Feature Engineering** — Process data to compute inventory metrics and supplier summaries
3. **Demand Forecasting** — Predict future demand using a trained XGBoost model
4. **Risk Analysis** — Identify stockout and overstock risks by comparing forecasted demand against current inventory
5. **Recommendations** — Generate reorder suggestions to optimize inventory levels
6. **Dashboard** — Visualize demand trends, inventory health, and supplier KPIs interactively via Streamlit

## 🎯 Use Cases

- Retail and e-commerce demand planning
- Warehouse inventory optimization
- Supplier performance monitoring
- Business intelligence reporting for supply chain teams

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

**Keywords:** supply chain analytics, demand forecasting python, xgboost forecasting model, inventory optimization system, streamlit dashboard, stockout prediction, supplier analytics, sql inventory management, plotly data visualization
