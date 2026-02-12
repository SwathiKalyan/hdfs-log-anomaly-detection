import pandas as pd


def add_structural_features(window_df: pd.DataFrame) -> pd.DataFrame:
    """
    Add structural ratio-based features to window-level DataFrame.
    """

    df = window_df.copy()

    # Avoid division by zero
    df["receive_to_terminate_ratio"] = df.apply(
        lambda row: (
            row["block_received_count"] / row["packet_terminated_count"]
            if row["packet_terminated_count"] > 0
            else 0
        ),
        axis=1
    )

    df["termination_intensity"] = df.apply(
        lambda row: (
            row["packet_terminated_count"] / row["total_events"]
            if row["total_events"] > 0
            else 0
        ),
        axis=1
    )

    return df
