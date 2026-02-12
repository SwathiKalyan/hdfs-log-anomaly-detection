def parse_log_line(line: str) -> dict | None:
    """
    Parse a single HDFS log line into structured fields.

    Returns None if the line is malformed.
    """
    if not line:
        return None

    parts = line.strip().split()

    if len(parts) < 6:
        return None

    return {
        "date": parts[0],
        "time": parts[1],
        "pid": parts[2],
        "log_level": parts[3],
        "component": parts[4],
        "message": " ".join(parts[5:])
    }

import pandas as pd


def parse_log_lines(lines: list[str]) -> pd.DataFrame:
    """
    Parse multiple log lines into a structured pandas DataFrame.
    """
    records = []

    for line in lines:
        parsed = parse_log_line(line)
        if parsed:
            records.append(parsed)

    return pd.DataFrame(records)
