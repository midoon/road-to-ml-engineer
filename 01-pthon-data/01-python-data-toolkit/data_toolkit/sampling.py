import pandas as pd # type: ignore[reportMissingModuleSource]

def sample_dataframe(df: pd.DataFrame, rows: int, seed:int = 42) -> pd.DataFrame:
    return df.sample(n=rows, random_state=seed)