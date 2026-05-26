from sqlalchemy import create_engine
from pathlib import Path
import pandas as pd 

def save_bd(df: pd.DataFrame, db_path: str,table_name:str):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    engine = create_engine(f"sqlite:///{db_path}")
    df.to_sql(table_name,con=engine, if_exists='replace',index=False)
    return engine

def read_from_bd(db_path:str,table_name:str) -> pd.DataFrame:
    engine = create_engine(f"sqlite:///{db_path}")
    return pd.read_sql(f"SELECT * FROM {table_name}",con=engine)