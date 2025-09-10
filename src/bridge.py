import os, pandas as pd
from datetime import timedelta

ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(ROOT, "data")
DATA_PATH = os.path.join(DATA_DIR, "sample_stream.csv")

def data_path() -> str:
    return DATA_PATH

def load_data(path: str = DATA_PATH) -> pd.DataFrame:
    if not os.path.exists(path):
        return pd.DataFrame(columns=[
            "timestamp","line_speed","temp","vibration","parts_in","parts_out","scrap_flag"
        ])
    df = pd.read_csv(path)
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df = df.dropna(subset=["timestamp"]).sort_values("timestamp").reset_index(drop=True)
    return df

def window(df: pd.DataFrame, minutes: int = 10) -> pd.DataFrame:
    if df.empty: return df
    t_end = df["timestamp"].iloc[-1]
    return df[df["timestamp"] >= t_end - timedelta(minutes=minutes)].reset_index(drop=True)