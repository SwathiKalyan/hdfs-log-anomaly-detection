import re
import pandas as pd


BLOCK_ID_PATTERN = re.compile(r"(blk_-?\d+)")


def extract_block_id(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extract block_id from message column.
    Returns a new DataFrame with block_id column added.
    """
    df = df.copy()

    df["block_id"] = df["message"].apply(
        lambda msg: (
            BLOCK_ID_PATTERN.search(msg).group(1)
            if isinstance(msg, str) and BLOCK_ID_PATTERN.search(msg)
            else None
        )
    )

    return df

def extract_event_type(df: pd.DataFrame) -> pd.DataFrame:
    """
    Classify log message into event_type categories.
    """
    df = df.copy()

    def classify(message: str) -> str | None:
        if not isinstance(message, str):
            return None

        if "allocateBlock" in message:
            return "block_allocated"
        elif "addStoredBlock" in message:
            return "block_stored"
        elif "Receiving block" in message:
            return "block_receiving"
        elif "Received block" in message:
            return "block_received"
        elif "PacketResponder" in message and "terminating" in message:
            return "packet_terminated"
        elif "Verification succeeded" in message:
            return "block_verified"
        else:
            return None

    df["event_type"] = df["message"].apply(classify)

    return df

