import pandas as pd
import numpy as np
import os
import glob

def load_data(raw_dir):
    """Loads all CSV files from raw_dir and returns a merged DataFrame."""
    all_files = glob.glob(os.path.join(raw_dir, "*.csv"))
    dfs = []
    
    for filename in all_files:
        asset_name = os.path.basename(filename).split('_')[0]
        df = pd.read_csv(filename, parse_dates=['Date'])
        # Identify price column (Yahoo Finance usually uses 'Adj Close' or 'Close')
        # Here we look for 'Close' or 'Adj Close'
        price_col = 'Adj Close' if 'Adj Close' in df.columns else 'Close'
        
        # Rename columns to reflect the asset
        df = df[['Date', price_col]].rename(columns={price_col: f"{asset_name}_Price"})
        df.set_index('Date', inplace=True)
        dfs.append(df)
        
    if not dfs:
        return pd.DataFrame()
        
    # Join all dataframes on Date
    main_df = dfs[0]
    for df in dfs[1:]:
        main_df = main_df.join(df, how='outer')
        
    return main_df

def preprocess_financial_data(df, processed_dir):
    """Cleans, fills gaps, and engineers features."""
    if df.empty:
        print("Empty DataFrame provided.")
        return
        
    # Fill missing values: forward fill then backward fill
    # Crypto trades 24/7, stocks only on weekdays. 
    # Forward fill ensures stock prices "stay the same" through the weekend to align with crypto.
    df.ffill(inplace=True)
    df.dropna(inplace=True) # Drop early rows where not all assets are available yet
    
    # Feature Engineering
    for col in [c for c in df.columns if "_Price" in c]:
        name = col.split('_')[0]
        
        # Daily Returns (%)
        df[f"{name}_Daily_Return"] = df[col].pct_change()
        
        # Cumulative Returns (for growth comparison)
        df[f"{name}_Cumulative_Return"] = (1 + df[f"{name}_Daily_Return"]).cumprod() - 1
        
        # 30-Day Rolling Volatility (Standard Deviation of returns)
        df[f"{name}_Volatility_30d"] = df[f"{name}_Daily_Return"].rolling(window=30).std() * np.sqrt(365)
        
        # 50d and 200d Moving Averages
        df[f"{name}_SMA_50"] = df[col].rolling(window=50).mean()
        df[f"{name}_SMA_200"] = df[col].rolling(window=200).mean()
        
    if not os.path.exists(processed_dir):
        os.makedirs(processed_dir)
        
    df.to_csv(os.path.join(processed_dir, "bitcoin_market_data_processed.csv"))
    print(f"SUCCESS: Processed data saved to {processed_dir}")

if __name__ == "__main__":
    RAW_PATH = "data/raw"
    PROCESSED_PATH = "data/processed"
    
    # Check if raw data exists
    if os.path.exists(RAW_PATH) and len(os.listdir(RAW_PATH)) > 0:
        data = load_data(RAW_PATH)
        preprocess_financial_data(data, PROCESSED_PATH)
    else:
        print(f"ERROR: No data found in {RAW_PATH}. Run fetch_data.py first.")
