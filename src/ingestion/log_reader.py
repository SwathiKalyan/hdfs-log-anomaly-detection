def read_log_head(log_path, n_lines):
    """
    Read first n lines from a log file.
    Useful for inspection and debugging.
    """
    lines = []
    with open(log_path, "r") as f:
        for _ in range(n_lines):
            line = f.readline()
            if not line:
                break
            lines.append(line.strip())
    return lines
