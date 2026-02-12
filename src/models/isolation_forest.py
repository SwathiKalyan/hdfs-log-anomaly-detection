from sklearn.ensemble import IsolationForest
import pandas as pd


def run_isolation_forest(
    df: pd.DataFrame,
    feature_columns: list[str],
    contamination: float = 0.05,
    random_state: int = 42
) -> pd.DataFrame:
    """
    Fit Isolation Forest and append anomaly_score and is_anomaly columns.
    """

    model = IsolationForest(
        n_estimators=100,
        max_samples="auto",
        contamination=contamination,
        random_state=random_state
    )

    X = df[feature_columns]

    model.fit(X)

    df = df.copy()

    df["anomaly_score"] = model.decision_function(X)
    df["is_anomaly"] = model.predict(X)

    return df, model

