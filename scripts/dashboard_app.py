import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# Set page config
st.set_page_config(page_title="Bitcoin Market Analytics", layout="wide", initial_sidebar_state="expanded")

# Path to the processed data
FILE_PATH = os.path.join('data', 'processed', 'bitcoin_market_data_processed.csv')

def load_data():
    if not os.path.exists(FILE_PATH):
        st.error(f"Data file not found at {FILE_PATH}. Please run scripts/preprocess_data.py first.")
        return None
    df = pd.read_csv(FILE_PATH)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def main():
    st.title("₿ Bitcoin Market Analytics & Risk Assessment")
    st.markdown("""
        *Building a job-ready data analyst portfolio. Comparison of Bitcoin vs Ethereum, Gold, and S&P 500.*
    """)

    df = load_data()
    if df is None:
        return

    # Sidebar
    st.sidebar.header("Filter Results")
    date_range = st.sidebar.date_input("Select Date Range", 
                                     [df['Date'].min(), df['Date'].max()],
                                     min_value=df['Date'].min(),
                                     max_value=df['Date'].max())
    
    # Filter data
    if len(date_range) == 2:
        df_filtered = df[(df['Date'] >= pd.to_datetime(date_range[0])) & (df['Date'] <= pd.to_datetime(date_range[1]))]
    else:
        df_filtered = df

    # Top Metrics (KPIs)
    latest_btc = df_filtered.iloc[-1]['BTC-USD_Close']
    change_btc = ((latest_btc - df_filtered.iloc[0]['BTC-USD_Close']) / df_filtered.iloc[0]['BTC-USD_Close']) * 100

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("BTC Current Price", f"${latest_btc:,.2f}", f"{change_btc:+.2f}%")
    
    if 'BTC-USD_30d_Vol' in df_filtered.columns:
        latest_vol = df_filtered.iloc[-1]['BTC-USD_30d_Vol'] * 100
        col2.metric("30d Rolling Volatility", f"{latest_vol:.2f}%")
    
    col3.metric("Asset Group", "Multi-Asset (Crypto + TradFi)")
    col4.metric("Days Analyzed", len(df_filtered))

    # Main Chart: BTC Price with SMAs
    st.header("1. Price Trend Analysis")
    fig_price = go.Figure()
    fig_price.add_trace(go.Scatter(x=df_filtered['Date'], y=df_filtered['BTC-USD_Close'], name='BTC Price', line=dict(color='#F7931A', width=2)))
    if 'BTC-USD_50_SMA' in df_filtered.columns:
        fig_price.add_trace(go.Scatter(x=df_filtered['Date'], y=df_filtered['BTC-USD_50_SMA'], name='50-day SMA', line=dict(color='#3C3C3D', width=1, dash='dash')))
    if 'BTC-USD_200_SMA' in df_filtered.columns:
        fig_price.add_trace(go.Scatter(x=df_filtered['Date'], y=df_filtered['BTC-USD_200_SMA'], name='200-day SMA', line=dict(color='#D4AF37', width=1, dash='dot')))
    
    fig_price.update_layout(template="plotly_dark", height=500, xaxis_title="Date", yaxis_title="Price (USD)")
    st.plotly_chart(fig_price, use_container_width=True)

    # Risk and Correlation Section
    row2_col1, row2_col2 = st.columns(2)

    with row2_col1:
        st.header("2. Risk Comparison (Volatility)")
        fig_vol = go.Figure()
        fig_vol.add_trace(go.Scatter(x=df_filtered['Date'], y=df_filtered['BTC-USD_30d_Vol'], name='Bitcoin', line=dict(color='#F7931A')))
        if 'GSPC_30d_Vol' in df_filtered.columns:
            fig_vol.add_trace(go.Scatter(x=df_filtered['Date'], y=df_filtered['GSPC_30d_Vol'], name='S&P 500', line=dict(color='#3C3C3D')))
        fig_vol.update_layout(template="plotly_dark", height=400, xaxis_title="Date", yaxis_title="Volatility (Std Dev)")
        st.plotly_chart(fig_vol, use_container_width=True)

    with row2_col2:
        st.header("3. Correlation Heatmap")
        returns_cols = [c for c in df_filtered.columns if '_Daily_Return' in c]
        if returns_cols:
            corr_matrix = df_filtered[returns_cols].corr()
            fig_corr = px.imshow(corr_matrix, 
                                 labels=dict(color="Correlation"),
                                 x=[c.split('_')[0] for c in returns_cols],
                                 y=[c.split('_')[0] for c in returns_cols],
                                 color_continuous_scale='RdYlGn',
                                 zmin=-1, zmax=1)
            fig_corr.update_layout(template="plotly_dark", height=400)
            st.plotly_chart(fig_corr, use_container_width=True)

if __name__ == "__main__":
    main()
