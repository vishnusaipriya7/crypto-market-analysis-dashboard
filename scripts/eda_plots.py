import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Define paths
FILE_PATH = os.path.join('data', 'processed', 'bitcoin_market_data_processed.csv')
OUTPUT_DIR = 'reports'

def generate_eda():
    if not os.path.exists(FILE_PATH):
        print(f"Error: {FILE_PATH} not found.")
        return

    # Ensure reports directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Load data
    df = pd.read_csv(FILE_PATH)
    df['Date'] = pd.to_datetime(df['Date'])
    df.set_index('Date', inplace=True)

    # Set style
    sns.set_theme(style="whitegrid")

    # Plot 1: Cumulative Returns
    plt.figure(figsize=(12, 6))
    ret_cols = [c for c in df.columns if '_Cumulative_Return' in c]
    for col in ret_cols:
        label = col.replace('_Cumulative_Return', '')
        plt.plot(df.index, df[col], label=label)
    
    plt.title('Cumulative Returns: Bitcoin vs Benchmark Assets (5Y)', fontsize=14)
    plt.ylabel('Return Multiplier')
    plt.legend()
    plt.savefig(os.path.join(OUTPUT_DIR, 'cumulative_returns.png'))
    plt.close()

    # Plot 2: BTC Volatility vs S&P 500
    plt.figure(figsize=(12, 6))
    if 'BTC-USD_30d_Vol' in df.columns and 'GSPC_30d_Vol' in df.columns:
        plt.plot(df.index, df['BTC-USD_30d_Vol'], label='Bitcoin Volatility', color='orange')
        plt.plot(df.index, df['GSPC_30d_Vol'], label='S&P 500 Volatility', color='blue', alpha=0.7)
        plt.title('Bitcoin vs S&P 500 Volatility (30-Day Rolling)', fontsize=14)
        plt.ylabel('Volatility (Std Dev of Returns)')
        plt.legend()
        plt.savefig(os.path.join(OUTPUT_DIR, 'volatility_comparison.png'))
    plt.close()

    # Plot 3: Correlation Heatmap
    daily_ret_cols = [c for c in df.columns if '_Daily_Return' in c]
    if daily_ret_cols:
        corr = df[daily_ret_cols].corr()
        plt.figure(figsize=(10, 8))
        sns.heatmap(corr, annot=True, cmap='RdYlGn', center=0)
        plt.title('Correlation Matrix of Daily Returns', fontsize=14)
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, 'correlation_matrix.png'))
    plt.close()

    print(f"Success: Plots generated in {OUTPUT_DIR}/")

if __name__ == "__main__":
    generate_eda()
