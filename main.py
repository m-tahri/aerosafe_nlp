"""Load and clean an ASRS export (CSV) into a pandas DataFrame."""
from pathlib import Path

import pandas as pd

# Resolve the path relative to this file, not the current working directory
DATA_PATH = Path(__file__).parent / "data" / "raw" / "ASRS_DBOnline_2026.csv"


def load_asrs(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path.resolve()}")
    if path.stat().st_size == 0:
        raise ValueError(f"File is empty (0 bytes): {path.resolve()}")

    # ASRS exports usually have a two-row header (category + field name)
    df = pd.read_csv(path, header=[0, 1], low_memory=False)

    # Flatten the MultiIndex into single strings, e.g. "Time_Date"
    df.columns = [
        "_".join(str(level).strip() for level in col if "Unnamed" not in str(level))
        for col in df.columns
    ]
    return df


if __name__ == "__main__":
    df = load_asrs(DATA_PATH)
    print(df.shape)
    print(df.columns.tolist())
    print(df.head())