# Dashboard Concept: Institutional Bitcoin Analytics

This diagram illustrates the recommended layout for your Power BI dashboard to maximize impact during interviews.

```mermaid
graph TD
    A[Slicer: Date Range / Year Selector] --> B[Top KPIs]
    B --> B1[Current BTC Price]
    B --> B2[30-Day Volatility]
    B --> B3[Sharpe Ratio]
    
    B1 --> C[Main Chart: BTC Price vs 50/200 SMAs]
    C --> D[Risk Chart: BTC vs S&P 500 Rolling Volatility]
    
    D --> E[Bottom Section]
    E --> E1[Correlation Heatmap]
    E --> E2[Key Insights Text Box]
```

## Dashboard Components
1. **Price Analysis**: A line chart with `BTC_Close`, `SMA_50`, and `SMA_200`. This shows "Golden Cross" and "Death Cross" events.
2. **Volatility Analysis**: Comparison of `BTC_Volatility` vs `GSPC_Volatility`. This highlights Bitcoin's high-risk/high-reward nature.
3. **Correlation Analysis**: A heatmap or matrix showing how Bitcoin moves relative to Gold and the S&P 500.

## Interview Talking Point
"I designed the dashboard to follow an 'Institutional Grade' aesthetic, prioritizing clarity, dark mode for readability, and the inclusion of technical indicators like the 200-day SMA, which are standard for fund managers."
