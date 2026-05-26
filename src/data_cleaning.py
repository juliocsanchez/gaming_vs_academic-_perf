from pathlib import Path
import pandas as pd

CATEGORIES = ["gender", "gaming_genre", "stress_level"]

def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    df = df.drop_duplicates()
    df[CATEGORIES] = df[CATEGORIES].astype("category")

    return df