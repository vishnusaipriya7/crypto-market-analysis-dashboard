# Project Report: Bitcoin Market Analytics & Risk Assessment

## 1. Executive Summary
This project provides a comprehensive analysis of Bitcoin's performance over the last 5 years, benchmarking it against traditional assets including Ethereum, Gold, and the S&P 500. The analysis focuses on risk-adjusted returns, volatility patterns, and market correlations to provide actionable insights for institutional and retail investors.

## 2. Methodology
- **Data Source**: Real-time financial data fetched via Yahoo Finance API (`yfinance`).
- **Assets Analyzed**: BTC-USD (Bitcoin), ETH-USD (Ethereum), GC=F (Gold Futures), ^GSPC (S&P 500 Index).
- **Timeframe**: Last 5 years (Rolling).
- **Processing**:
    - Handled missing values (forward-filling for weekend stock market gaps).
    - Calculated Daily Returns, Cumulative Returns, and 30-day Rolling Volatility.
    - Generated 50-day and 200-day Simple Moving Averages (SMA) for trend identification.

## 3. Key Findings

### 3.1 Cumulative Performance
Bitcoin has significantly outperformed traditional assets (S&P 500 and Gold) over the 5-year period. While volatile, the growth trajectory demonstrates its potential as a high-reward asset class.

### 3.2 Volatility & Risk
- **Bitcoin Volatility**: Remains significantly higher than the S&P 500 and Gold. 
- **Risk Mitigation**: The 200-day SMA serves as a critical support level during bear markets. Periods, where price stays above the 200-day SMA, have historically correlated with strong bull runs.

### 3.3 Correlation Analysis
- **BTC vs S&P 500**: Shows a moderate positive correlation, suggesting Bitcoin is increasingly behaving like a "risk-on" asset rather than a completely uncorrelated "digital gold."
- **BTC vs ETH**: Extremely high correlation (>0.85), indicating they move in lockstep as part of the broader crypto market beta.

## 4. Visualizations
The following charts were generated during the analysis:
1. **Cumulative Returns**: Comparison of growth across all 4 assets.
2. **Volatility Comparison**: Visualizing the "Risk Gap" between Bitcoin and the S&P 500.
3. **Correlation Heatmap**: Statistical relationship between assets.

## 5. Strategic Recommendations
1. **Portfolio Diversification**: Bitcoin should be treated as a high-volatility growth component, not a direct replacement for low-risk assets like Gold.
2. **Entry/Exit Strategy**: Institutional investors should monitor the 50/200-day SMA "Golden Cross" for momentum signals.
3. **Correlation Awareness**: Investors should be wary of assuming Bitcoin will provide a hedge during broad equity market crashes, given its increasing correlation with the S&P 500.
