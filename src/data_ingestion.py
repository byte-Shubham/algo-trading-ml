import yfinance as yf
import pandas as pd
from src.logger import get_logger

logger = get_logger("data_ingestion", to_console=True)

def fetch_stock_data(ticker, period="6mo", interval="1d", save_csv=False):
    """
    Fetch historical stock data for NSE tickers using yfinance.
    
    Args:
        ticker (str): Example - 'TCS', 'RELIANCE'
        period (str): How much data to get (e.g., '6mo', '1y')
        interval (str): Frequency (e.g., '1d' = daily)
        save_csv (bool): Save the file as CSV or not

    Returns:
        DataFrame with columns: ['date', 'open', 'high', 'low', 'close', 'volume']
    """
    try:
        # Ensure NSE format
        if not ticker.endswith(".NS"):
            ticker = f"{ticker}.NS"

        logger.info(f"Fetching stock data for {ticker}")

        df = yf.download(ticker, period=period, interval=interval, auto_adjust=False)
        df.dropna(inplace=True)
        df.reset_index(inplace=True)
        # Flatten multi-index columns if needed
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = [col[0] for col in df.columns]

        print("DEBUG COLUMNS:", df.columns.tolist())



        if df.empty:
            logger.warning(f"No data found for {ticker}")
            return pd.DataFrame()

        df.dropna(inplace=True)
        df.reset_index(inplace=True)

        # Keep only relevant columns
        columns = ["Date", "Open", "High", "Low", "Close", "Volume"]
        if not set(columns).issubset(df.columns):
            logger.error("Some expected columns are missing in the data.")
            return pd.DataFrame()

        df = df[columns]
        df.rename(columns={
            "Date": "date",
            "Open": "open",
            "High": "high",
            "Low": "low",
            "Close": "close",
            "Volume": "volume"
        }, inplace=True)

        if save_csv:
            output_path = f"data/{ticker.replace('.NS', '')}_data.csv"
            df.to_csv(output_path, index=False)
            logger.info(f"Saved stock data to {output_path}")

        return df

    except Exception as e:
        logger.error(f"Error while fetching stock data for {ticker}: {e}")
        return pd.DataFrame()
