import pandas as pd
from src.logger import get_logger

logger = get_logger("backtest", to_console=True)

def backtest_signals(df):
    """
    Simple backtest:
    - Buy on close when signal is 'BUY'
    - Sell on next day's close
    - Compute returns and summary stats
    Returns:
        trades_df: DataFrame with trades and returns
        summary: dict with total trades, win rate, total P&L
    """
    try:
        trades = []
        df = df.reset_index(drop=True)

        for i in range(len(df) - 1):
            row = df.loc[i]
            if row["signal"] == "BUY":
                buy_price = row["close"]
                sell_price = df.loc[i + 1, "close"]
                ret_pct = (sell_price - buy_price) / buy_price * 100

                trades.append({
                    "date": row["date"],
                    "buy_price": buy_price,
                    "sell_price": sell_price,
                    "return_pct": ret_pct
                })

        trades_df = pd.DataFrame(trades)

        if trades_df.empty:
            logger.warning("No trades were generated.")
            summary = {
                "total_trades": 0,
                "win_rate": 0,
                "total_pnl_pct": 0
            }
        else:
            wins = (trades_df["return_pct"] > 0).sum()
            total = len(trades_df)
            win_rate = (wins / total) * 100
            total_pnl = trades_df["return_pct"].sum()

            summary = {
                "total_trades": total,
                "win_rate": round(win_rate, 2),
                "total_pnl_pct": round(total_pnl, 2)
            }

        logger.info(f"Backtest complete. Summary: {summary}")
        return trades_df, summary

    except Exception as e:
        logger.error(f"Backtest failed: {e}")
        return pd.DataFrame(), {}
