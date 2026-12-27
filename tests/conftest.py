
import pytest
import pandas as pd
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def dataset():

    path = BASE_DIR / "data" / "netflix_engineered.csv"

    df = pd.read_csv(path)

    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

    for column in ["country_list", "genre_list"]:

        df[column] = df[column].apply(json.loads)

    return df
