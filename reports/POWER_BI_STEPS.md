# Power BI Dashboard Setup: Bitcoin Market Analytics

Follow these steps to create a professional dashboard using the processed data.

## 1. Load the Data
1. Open Power BI Desktop.
2. Click **Get Data** > **Text/CSV**.
3. Select `d:\bitcoin\data\processed\bitcoin_market_data_processed.csv`.
4. In the Power Query editor, ensure the **Date** column is recognized as a 'Date' type.

## 2. Key Calculated Measures (DAX)
To add advanced analytics, create these measures:
- **Relative Volatility**:
  ```dax
  Relative Volatility = DIVIDE(AVERAGE('Table'[BTC-USD_30d_Vol]), AVERAGE('Table'[GSPC_30d_Vol]))
  ```
- **BTC High/Low Indicator**:
  ```dax
  Trend = IF(AVERAGE('Table'[BTC-USD_Close]) > AVERAGE('Table'[BTC-USD_200_SMA]), "Bullish", "Bearish")
  ```

## 3. Recommended Visualizations
- **Line Chart (Price Trends)**:
  - Axis: `Date`
  - Values: `BTC-USD_Close`, `BTC-USD_50_SMA`, `BTC-USD_200_SMA`.
  - *Insight*: Show how SMA crosses act as buy/sell signals.
- **Line Chart (Risk)**:
  - Axis: `Date`
  - Values: `BTC-USD_30d_Vol`, `GSPC_30d_Vol`.
  - *Insight*: Contrast Bitcoin's risk with the stock market.
- **Slicers**:
  - Add a **Date Slicer** at the top for year-over-year comparison.
  - Add a **Metric Slicer** to toggle between 'Close Price' and 'Daily Returns'.

## 4. Design Tips for a "Premium" Look
- **Theme**: Use a "Dark Mode" theme (View > Themes > Dark).
- **Colors**: Use Bitcoin Orange (#F7931A), Ethereum Blue (#3C3C3D), and Gold (#D4AF37).
- **Backgrounds**: Use subtle gradients for chart backgrounds.
- **Context**: Add Text Boxes explaining major events (e.g., "2021 Bull Run," "2022 FTX Collapse").
