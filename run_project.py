import subprocess
import sys
from pathlib import Path

def run(cmd):
    print("\n>", " ".join(cmd))
    return subprocess.call(cmd)

raw = Path("data/raw")
raw.mkdir(parents=True, exist_ok=True)

print("STEP 1: Preparing dataset")
run([sys.executable, "download_kaggle_dataset.py"])

print("\nSTEP 2: Training model")
code = run([sys.executable, "train.py"])
if code != 0:
    print("Training failed. Please read the error above.")
    raise SystemExit(code)

print("\nSTEP 3: Starting Streamlit")
subprocess.call([sys.executable, "-m", "streamlit", "run", "app.py"])
