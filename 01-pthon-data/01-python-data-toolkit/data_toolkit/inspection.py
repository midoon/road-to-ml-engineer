import pandas as pd # type: ignore[reportMissingModuleSource]

def inspection_dataframe(df: pd.DataFrame) -> dict:
    jumlah_baris = df.shape[0]
    jumlah_kolom = df.shape[1]
    columns = df.columns.tolist()
    tipe_data = df.dtypes.to_dict()
    missing_values = df.isnull().sum().to_dict()
    unique_values = {col: df[col].nunique() for col in df.columns}

    return {
        "jumlah_baris": jumlah_baris,
        "jumlah_kolom": jumlah_kolom,
        "columns": columns,
        "tipe_data": tipe_data,
        "missing_values": missing_values,
        "unique_values": unique_values
    }

def sample_dataframe(df: pd.DataFrame, rows: int, seed:int = 42) -> pd.DataFrame:
    return df.sample(n=rows, random_state=seed)