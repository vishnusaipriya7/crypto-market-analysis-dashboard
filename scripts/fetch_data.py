import yfinance as yf
import pandas as pd
import os
from datetime import datetime

def fetch_crypto_data(tickers, start_date, end_date, output_dir):
    """
    Fetches historical price data for a list of tickers from Yahoo Finance.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    for ticker in tickers:
        print(f"Fetching data for {ticker}...")
        try:
            # Download data
            data = yf.download(ticker, start=start_date, end=end_date)
            
            if data.empty:
                print(f"No data found for {ticker}")
                continue
                
            # Flatten multi-index columns if they exist (yfinance sometimes returns them)
            if isinstance(data.columns, pd.MultiIndex):
                data.columns = data.columns.get_level_values(0)
            
            # Save to CSV
            file_name = f"{ticker.replace('^', '').replace('=', '')}_raw.csv"
            file_path = os.path.join(output_dir, file_name)
            data.to_csv(file_path)
            print(f"SUCCESS: Saved to {file_path}")
            
        except Exception as e:
            print(f"FAILED to fetch {ticker}: {e}")

if __name__ == "__main__":
    assets = ["BTC-USD", "ETH-USD", "GC=F", "^GSPC"]
    START = "2019-01-01"
    END = datetime.now().strftime('%Y-%m-%d')
    OUTPUT_RAW = "data/raw"
    
    if not os.path.exists(OUTPUT_RAW):
        os.makedirs(OUTPUT_RAW)
        print(f"Created {OUTPUT_RAW}")
    
    for asset in assets:
        fetch_crypto_data([asset], START, END, OUTPUT_RAW)
