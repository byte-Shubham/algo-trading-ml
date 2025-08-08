import gspread
from src.logger import get_logger

logger = get_logger("sheets_logger", to_console=True)

class GoogleSheetsLogger:
    def __init__(self, creds_path, sheet_id):
        """
        Initialize the Google Sheets client.
        """
        try:
            self.gc = gspread.service_account(filename=creds_path)
            self.sheet = self.gc.open_by_key(sheet_id)
            logger.info("Connected to Google Sheets successfully.")
        except Exception as e:
            logger.error(f"Failed to connect to Google Sheets: {e}")
            raise

    def log_trades(self, trades_df):
        """
        Log trades DataFrame to the 'Trade_Log' tab.
        """
        try:
            try:
                worksheet = self.sheet.worksheet("Trade_Log")
            except gspread.exceptions.WorksheetNotFound:
                worksheet = self.sheet.add_worksheet(title="Trade_Log", rows="100", cols="10")
            
            worksheet.clear()
            worksheet.update([trades_df.columns.values.tolist()] + trades_df.values.tolist())
            logger.info("Logged trades to Google Sheets.")
        except Exception as e:
            logger.error(f"Failed to log trades: {e}")

    def log_summary(self, summary_dict):
        """
        Log summary dictionary to the 'Summary_PnL' tab.
        """
        try:
            try:
                worksheet = self.sheet.worksheet("Summary_PnL")
            except gspread.exceptions.WorksheetNotFound:
                worksheet = self.sheet.add_worksheet(title="Summary_PnL", rows="10", cols="5")
            
            worksheet.clear()
            data = [["Metric", "Value"]]
            for k, v in summary_dict.items():
                data.append([k, v])
            worksheet.update(data)
            logger.info("Logged summary to Google Sheets.")
        except Exception as e:
            logger.error(f"Failed to log summary: {e}")
