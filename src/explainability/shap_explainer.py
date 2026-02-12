import shap
import pandas as pd
from sklearn.ensemble import IsolationForest


def explain_instance(
    model: IsolationForest,
    df: pd.DataFrame,
    feature_columns: list[str],
    row_index: int
):
    """
    Compute SHAP values for a single instance.
    Returns SHAP values and base value.
    """

    explainer = shap.TreeExplainer(model)

    X = df[feature_columns]

    shap_values = explainer.shap_values(X)

    return {
        "shap_values": shap_values[row_index],
        "base_value": explainer.expected_value
    }
