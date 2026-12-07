import pandas as pd # type: ignore[reportMissingModuleSource]

def sample_dataframe(df: pd.DataFrame, rows: int, seed:int = 42) -> pd.DataFrame:
    if rows > len(df):
        raise ValueError(f"Jumlah baris yang diminta ({rows}) melebihi jumlah baris dalam DataFrame ({len(df)}).")
    return df.sample(n=rows, random_state=seed)