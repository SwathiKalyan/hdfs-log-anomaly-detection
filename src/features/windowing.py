import pandas as pd


def create_time_windows(
    df: pd.DataFrame,
    window_size: str = "1min"
) -> pd.DataFrame:
    """
    Create time-based windows and aggregate event counts.
    """

    df = df.copy()

    # Combine date + time into timestamp
    df["timestamp"] = pd.to_datetime(
        df["date"] + df["time"],
        format="%y%m%d%H%M%S",
        errors="coerce"
    )

    df = df.sort_values("timestamp")

    # Set timestamp as index
    df = df.set_index("timestamp")

    # Group by window
    window_df = df.groupby(pd.Grouper(freq=window_size)).agg(
        total_events=("event_type", "count"),
        unique_blocks=("block_id", "nunique"),
        block_received_count=(
            "event_type",
            lambda x: (x == "block_received").sum()
        ),
        packet_terminated_count=(
            "event_type",
            lambda x: (x == "packet_terminated").sum()
        ),
    )

    # Remove empty windows
    window_df = window_df.dropna()

    return window_df.reset_index()
