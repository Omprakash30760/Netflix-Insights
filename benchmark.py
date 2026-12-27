
import pandas as pd
import json
import time
from pathlib import Path

from dashboard.filters import filter_data
from dashboard import charts


BASE_DIR = Path(__file__).resolve().parent

start = time.perf_counter()

df = pd.read_csv(
    BASE_DIR / "data" / "netflix_engineered.csv"
)

for column in ["country_list", "genre_list"]:

    df[column] = df[column].apply(json.loads)

df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

load_time = time.perf_counter() - start

start = time.perf_counter()

filtered = filter_data(
    df,
    content_types=["Movie"],
    countries=["India"]
)

filter_time = time.perf_counter() - start

charts.content_distribution.clear()

start = time.perf_counter()

charts.content_distribution(df)

chart_time = time.perf_counter() - start

start = time.perf_counter()

charts.content_distribution(df)

cached_chart_time = time.perf_counter() - start

memory = df.memory_usage(
    deep=True
).sum() / (1024 ** 2)

print("\n===== PERFORMANCE BENCHMARK =====")

print(f"Dataset loading: {load_time:.4f} seconds")

print(f"Filtering: {filter_time:.4f} seconds")

print(f"Chart generation: {chart_time:.4f} seconds")

print(f"Cached chart: {cached_chart_time:.4f} seconds")

print(f"Estimated dataset memory: {memory:.2f} MB")

print(f"Matching titles: {len(filtered)}")

print("\nBenchmark completed.")
