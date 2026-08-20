from pathlib import Path
import shutil
import kagglehub

HANDLE = "ziya07/high-dimensional-supply-chain-inventory-dataset"
DESTINATION = Path("data/raw")

def main():
    DESTINATION.mkdir(parents=True, exist_ok=True)
    print(f"Downloading Kaggle dataset: {HANDLE}")
    try:
        cache_path = Path(kagglehub.dataset_download(HANDLE))
        csv_files = list(cache_path.rglob("*.csv"))
        if not csv_files:
            raise FileNotFoundError("No CSV file found in the downloaded Kaggle dataset.")
        for csv_file in csv_files:
            target = DESTINATION / csv_file.name
            shutil.copy2(csv_file, target)
            print(f"Copied: {target}")
        print("Kaggle dataset download completed successfully.")
    except Exception as e:
        print("Kaggle download could not be completed automatically.")
        print("Reason:", e)
        print("The included sample dataset is still ready, so you can run the project now.")
        print("If Kaggle authentication is required, log in to Kaggle and retry this script.")

if __name__ == "__main__":
    main()
