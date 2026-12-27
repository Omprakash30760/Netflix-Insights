import numpy as np
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    BASE_DIR / "data" / "netflix_titles.csv"
)

print("Dataset shape:")
print(df.shape)


print("\nFirst Five rows of the Dataset:")
print(df.head(5))

print("\nDataset Information:")
print(df.info())

print("\nStatiscal Summary:")
print(df.describe())

print("\nMissing Values in the Dataset:")
print(df.isnull().sum())

print("\nDuplicate Rows in the Dataset:")
print(df.duplicated().sum())

print("\nContent Distribution by Type:")
print(df["type"].value_counts())

print("\n Top 10 Released Years:")
print(df["release_year"].value_counts().head(10))

print("\n Top ten countries with the most content:")
print(df["country"].value_counts().head(10))

df["date_added"] = pd.to_datetime(
    df["date_added"].str.strip(),
    format="%B %d, %Y",
    errors="coerce"
)

print("\nDate Added Range:")
print(df["date_added"].min(), "to", df["date_added"].max())

print("\nPercentage distribution of Movies and TV Shows")
print(df["type"].value_counts(normalize=True)*100)

print("\nYear has the highest number of titles")
print(df["release_year"].value_counts().head(1))