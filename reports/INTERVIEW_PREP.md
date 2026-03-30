# Interview Preparation Guide: Bitcoin Market Analysis

This guide prepares you to explain this project during data analyst job interviews.

## 1. The "Tell Me About This Project" Pitch
"I built an end-to-end data pipeline to analyze Bitcoin's risk-reward profile relative to traditional assets. I used Python to automate data collection from Yahoo Finance, performed feature engineering to calculate rolling volatility and risk-adjusted returns, and finally visualized the results to provide strategic investment insights. The project highlights how Bitcoin has evolved from an uncorrelated asset to a 'risk-on' asset with high correlation to the S&P 500."

## 2. Technical Challenges & Solutions
- **Challenge**: Missing data in stock market datasets (Gold/S&P 500) on weekends when Crypto markets are open.
- **Solution**: I implemented a 'forward-fill' strategy during preprocessing to ensure a consistent time series across all assets without introducing look-ahead bias.

- **Challenge**: Handling high volatility in BTC price making standard line charts hard to read.
- **Solution**: Utilized Cumulative Returns (log-scaled or normalized) to provide a clearer long-term comparison of growth.

## 3. Key Data Metrics Explained
- **Rolling Volatility (30-day)**: Used to measure the 'fear' in the market. Higher volatility usually precedes major price corrections.
- **50/200 Day SMA**: Standard technical indicators used by institutional traders. I used these to identify trend reversals.
- **Correlation Coefficient**: Explains the relationship between movements. A value of 1.0 means perfect sync, while -1.0 means exact opposite.

## 4. Likely Interview Questions
- **Q: Why did you choose these specific assets for comparison?**
  - *A: S&P 500 represents the broad equity market, and Gold is the traditional 'safe-haven' store of value. Comparing BTC against these helps determine if it's truly 'Digital Gold' or a tech-proxy.*
- **Q: How would you scale this pipeline?**
  - *A: I would migrate the local CSV storage to a cloud database (PostgreSQL/BigQuery) and use Airflow or GitHub Actions to schedule the fetch/preprocess scripts daily.*
- **Q: What is the most important insight you found?**
  - *A: High correlation between BTC and ETH suggests that diversifying within crypto alone provides minimal risk reduction; true diversification requires assets with lower correlation like Gold.*
