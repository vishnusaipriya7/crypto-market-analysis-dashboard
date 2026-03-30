import os
import subprocess
import sys

def run_command(command):
    print(f"Running: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
    else:
        print(result.stdout)
    return result.returncode

def setup():
    # 1. Create directories
    dirs = ['data/raw', 'data/processed', 'notebooks', 'reports', 'dashboard']
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    print("Directories created.")

    # 2. Install/Upgrade dependencies
    run_command("pip install yfinance pandas numpy matplotlib seaborn plotly --upgrade")

    # 3. Run fetch_data.py
    run_command("python scripts/fetch_data.py")

    # 4. Run preprocess_data.py
    run_command("python scripts/preprocess_data.py")

if __name__ == "__main__":
    setup()
