import pandas as pd
from src.logger import get_logger

logger = get_logger("indicators", to_console=True)

def calculate_rsi(df, period=14):
    """
    Calculate the Relative Strength Index (RSI) for a given period.
    """
    try:
        delta = df['close'].diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)

        avg_gain = gain.rolling(window=period).mean()
        avg_loss = loss.rolling(window=period).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    except Exception as e:
        logger.error(f"RSI calculation failed: {e}")
        return pd.Series()

def calculate_moving_average(df, window):
    """
    Calculate simple moving average (SMA) for a given window.
    """
    try:
        return df['close'].rolling(window=window).mean()
    except Exception as e:
        logger.error(f"Moving average calculation failed: {e}")
        return pd.Series()

def add_indicators(df):
    """
    Add RSI, 20-day SMA, and 50-day SMA to the DataFrame.
    """
    try:
        df = df.copy()
        df['RSI'] = calculate_rsi(df)
        df['20DMA'] = calculate_moving_average(df, 20)
        df['50DMA'] = calculate_moving_average(df, 50)
        return df
    except Exception as e:
        logger.error(f"Indicator addition failed: {e}")
        return df