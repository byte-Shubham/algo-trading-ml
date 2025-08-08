from src.logger import get_logger

logger = get_logger("strategy", to_console=True)

def generate_signals(df):
    """
    Generate buy/sell signals based on:
      - RSI < 30 for Buy
      - 20-DMA crossing above 50-DMA for confirmation
    Adds 'signal' column with 'BUY' or ''.
    """
    try:
        df = df.copy()
        df["signal"] = ""

        # Identify RSI < 30
        rsi_buy = df["RSI"] < 30

        # Identify 20-DMA crossing above 50-DMA (crossover)
        dma_cross = (df["20DMA"] > df["50DMA"]) & (df["20DMA"].shift(1) <= df["50DMA"].shift(1))

        # Assign signal when both conditions are true
        df.loc[rsi_buy & dma_cross, "signal"] = "BUY"

        logger.info(f"Generated signals: {df['signal'].value_counts().to_dict()}")
        return df

    except Exception as e:
        logger.error(f"Signal generation failed: {e}")
        return df