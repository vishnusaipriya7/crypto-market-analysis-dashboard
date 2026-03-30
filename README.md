# Bitcoin Market Analytics Project

A professional data analytics project investigating Bitcoin market dynamics, risk-adjusted returns, and asset correlations.

## 🚀 Project Overview
This repository contains an end-to-end data pipeline for financial analysis.
1. **Data Collection**: Automatic fetching of 5 years of historical data for BTC, ETH, Gold, and S&P 500.
2. **Preprocessing**: Data cleaning, handling market gaps, and feature engineering (SMA, Volatility, Returns).
3. **Analysis**: Statistical correlation analysis and trend identification.
4. **Dashboarding**: Instructions and processed data for Power BI integration.

## 📁 Project Structure
## 📸 Dashboard Mockup
![Dashboard Preview](file:///C:/Users/VISHNU%20SAI%20PRIYA/.gemini/antigravity/brain/a555d537-5262-4981-8771-ebd38824522e/bitcoin_dashboard_preview_1774842351145.png)

## 🌐 Live Web Dashboard (Streamlit)
To view the interactive dashboard locally:
```bash
pip install -r requirements.txt
streamlit run scripts/dashboard_app.py
```

## ☁️ How to Host (FREE)
### 1. GitHub Repository
1. Create a new repository on GitHub.
2. In your terminal, run:
   ```bash
   git add .
   git commit -m "Initialize Bitcoin Analytics Hub"
   git remote add origin <YOUR_REPO_URL>
   git push -u origin main
   ```
### 2. Streamlit Community Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io).
2. Connect your GitHub account.
3. Select this repo and the file `scripts/dashboard_app.py`.
4. Click **Deploy!**

## 💡 Key Features
- **Dynamic Risk Scaling**: Visualizes the volatility difference between Crypto and TradFi.
- **Support Identifiers**: Automated 50/200 SMA trend detection.
- **Cross-Asset Correlation**: Statistical heatmap of market relationships.
