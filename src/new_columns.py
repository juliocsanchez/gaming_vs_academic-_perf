import pandas as pd
from pathlib import Path


def features_analysis(df: pd.DataFrame, filename: str ="gaming_academic_clean_new_columns.csv") -> pd.DataFrame:
    df = df.copy()
    df['study_game_ratio'] = df['study_hours'] / df['gaming_hours'].replace(0,pd.NA)
    df['balance_score'] = df['study_hours'] - df['gaming_hours']
    df['balance'] = df['balance_score'].apply(lambda x: 0 if x < 0 else 1)
    df['gaming_group'] = pd.cut(
        df["gaming_hours"],
        bins=[-1,2,4,6,10],
        labels=[0,1,2,3]
    )

    df['grade_group'] = pd.cut(
        df['grades'],
        bins = [0,60,80,100],
        labels = [0,1,2]
    )

    processed_dir = Path("data/processed")
    processed_dir.mkdir(parents=True, exist_ok=True)

    output_path = processed_dir / filename
    df.to_csv(output_path, index=False)

    return df