from src.data_ingestion import fetch_stock_data
from src.indicators import add_indicators
from src.strategy import generate_signals
from src.backtest import backtest_signals
from src.sheets_logger import GoogleSheetsLogger
from src.ml_model import train_and_evaluate

def main():
    # List of stocks
    stocks = ['TCS', 'INFY', 'RELIANCE']

    # Initialize Google Sheets logger
    creds_path = "config/creds.json.json"  # Check the file name spelling
    sheet_id = "1OPkktvpEWpBR2gGPKjeQEJAJ_L1P212J2Ulr2gdwe5s"
    sheets_logger = GoogleSheetsLogger(creds_path, sheet_id)

    for ticker in stocks:
        print(f"\nProcessing {ticker}...")

        # Step 1: Fetch data
        df = fetch_stock_data(ticker, period="6mo", interval="1d")
        if df.empty:
            print(f"No data for {ticker}. Skipping.")
            continue

        # Step 2: Add indicators
        df = add_indicators(df)

        # Step 3: Generate signals
        df = generate_signals(df)

        # Step 4: Backtest
        trades_df, summary = backtest_signals(df)

        # Step 5: Display backtest summary
        print(f"Backtest Summary for {ticker}:")
        print(f"Total Trades: {summary.get('total_trades', 0)}")
        print(f"Win Rate: {summary.get('win_rate', 0)}%")
        print(f"Total PnL: {summary.get('total_pnl_pct', 0)}%")

        # Step 6: Run ML model to predict next-day movement
        accuracy = train_and_evaluate(df, model_type="logistic")
        if accuracy is not None:
            print(f"ML Prediction Accuracy for {ticker}: {round(accuracy * 100, 2)}%")

        # Step 7: Log to Google Sheets
        if not trades_df.empty:
            sheets_logger.log_trades(trades_df)
            sheets_logger.log_summary(summary)

if __name__ == "__main__":
    main()