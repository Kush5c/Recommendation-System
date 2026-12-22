import pandas as pd
from pathlib import Path
PROJECT_ROOT=Path(__file__).resolve().parents[3]
DATA_DIR=PROJECT_ROOT/"data"/"raw"/"ml-1m"
def load_ratings():
    return pd.read_csv(
        DATA_DIR/"ratings.dat",
        sep="::",engine="python",
        header=None,
        names=["user_id","movie_id","rating","timestamp"])
def load_movies():
    return pd.read_csv(
        DATA_DIR/"movies.dat",
        sep="::",
        engine="python",
        header=None,
        names=["movie_id","title","genres"],encoding="latin-1")
def load_users():
    return pd.read_csv(
        DATA_DIR/"users.dat",
        sep="::",
        engine="python",
        header=None,
        names=["user_id","gender","age","occupation","zip_code"],
        dtype={"zip_code": "string"})