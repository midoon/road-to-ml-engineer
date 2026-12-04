from pathlib import Path
import pandas as pd  # type: ignore[reportMissingModuleSource]

def validate_file(path: str) -> Path:
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    return file_path

def get_file_extension(path: Path) -> str:
    return path.suffix.lower()

def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)

def read_json(path: Path) -> pd.DataFrame:
    return pd.read_json(path)