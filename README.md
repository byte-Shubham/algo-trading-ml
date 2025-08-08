# Algo Trading System with ML & Automation

This project is a Python-based algorithmic trading prototype that:

- Fetches historical stock data from Yahoo Finance.
- Implements a trading strategy combining RSI and Moving Average crossover.
- Backtests the strategy on NIFTY 50 stocks.
- Logs trade signals and P&L to Google Sheets automatically.
- Trains a basic ML model to predict next-day movement.
- Outputs prediction accuracy metrics.

---

##  Project Structure

```
ALGO_TRADING_PROJECT/
├── config/                 # Contains creds.json.json for Google Sheets
├── logs/                   # Logging output directory
├── src/                    # Source code modules
│   ├── __pycache__/        # Python cache files (auto-generated)
│   ├── __init__.py         # Marks src as a package
│   ├── backtest.py         # Backtesting logic
│   ├── data_ingestion.py   # Stock data download
│   ├── exceptions.py       # Custom exception classes
│   ├── indicators.py       # RSI, DMA, MACD indicators
│   ├── logger.py           # Logging setup
│   ├── ml_model.py         # ML model training
│   ├── sheets_logger.py    # Google Sheets integration
│   └── strategy.py         # Signal generation logic
├── venv/                   # Python virtual environment
├── .gitignore              # (optional, if using Git)
├── main.py                 # Main execution script
├── README.md               # Project description
└── requirements.txt        # Dependency list
```

---

##  Setup Instructions

1. **Clone or download the project folder.**

2. **Create and activate a virtual environment (recommended):**

```bash
python -m venv venv
venv\Scripts\activate   # On Windows
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Google Sheets Credentials:**

- In the `config/` folder, place your `creds.json.json` file downloaded from Google Cloud Console.
- Share your target Google Sheet with the client email found inside `creds.json.json`.

---

## ▶ Running the Project

Run the main script:

```bash
python main.py
```

This will:

- Download 6 months of daily data for TCS, INFY, and RELIANCE.
- Compute indicators and generate trading signals.
- Backtest the strategy.
- Log results and summary to Google Sheets.
- Train a Logistic Regression model and print prediction accuracy.

---

##  Machine Learning

- **Features Used:**
  - RSI
  - MACD
  - Volume

- **Target:**
  - Predict next-day price movement (Up/Down)

- **Model:**
  - Logistic Regression (default)
  - You can switch to Decision Tree in `main.py` if needed.

---

##  Requirements

Dependencies listed in `requirements.txt`:

- yfinance  
- pandas  
- numpy  
- scikit-learn  
- matplotlib  
- ta  
- gspread  
- google-auth  
- schedule

---

##  Author

**Shubham Kumar**
