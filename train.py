from src.data_loader import load_dataset
from src.preprocessing import clean_and_engineer
from src.forecasting import train_demand_model
from src.inventory import calculate_inventory_metrics
from src.config import PROCESSED_DATA_DIR

def main():
    print("Loading dataset...")
    df, filename = load_dataset()
    print(f"Using dataset: {filename}")
    print(f"Raw rows: {len(df):,}")

    print("Cleaning and creating features...")
    df = clean_and_engineer(df)
    df = calculate_inventory_metrics(df)
    df.to_csv(PROCESSED_DATA_DIR / "processed_supply_chain_data.csv", index=False)

    print("Training XGBoost demand forecasting model...")
    _, metrics, _ = train_demand_model(df)
    print("\nTRAINING COMPLETE")
    for key, value in metrics.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
