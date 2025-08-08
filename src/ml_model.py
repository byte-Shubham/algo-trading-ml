import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier
from src.logger import get_logger

logger = get_logger("ml_model", to_console=True)

def add_macd(df):
    """
    Calculate MACD and add it to the DataFrame.
    """
    exp1 = df['close'].ewm(span=12, adjust=False).mean()
    exp2 = df['close'].ewm(span=26, adjust=False).mean()
    df['MACD'] = exp1 - exp2
    return df

def prepare_ml_data(df):
    """
    Prepare features and target for ML model.
    Target: 1 if next day's close > today's close, else 0.
    Features: RSI, MACD, Volume
    """
    try:
        df = df.copy()
        df = add_macd(df)

        # Shift close to create target variable
        df['target'] = (df['close'].shift(-1) > df['close']).astype(int)

        # Drop last row (NaN target)
        df.dropna(inplace=True)

        features = df[['RSI', 'MACD', 'volume']]
        target = df['target']

        return features, target

    except Exception as e:
        logger.error(f"Failed to prepare ML data: {e}")
        return pd.DataFrame(), pd.Series()

def train_and_evaluate(df, model_type="logistic"):
    """
    Train and evaluate ML model.
    model_type: 'logistic' or 'tree'
    """
    try:
        X, y = prepare_ml_data(df)
        if X.empty:
            logger.warning("No ML data to train on.")
            return

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        if model_type == "logistic":
            model = LogisticRegression(max_iter=1000)
        else:
            model = DecisionTreeClassifier()

        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        accuracy = accuracy_score(y_test, y_pred)
        logger.info(f"{model_type.capitalize()} model accuracy: {round(accuracy * 100, 2)}%")

        return accuracy

    except Exception as e:
        logger.error(f"ML training failed: {e}")
