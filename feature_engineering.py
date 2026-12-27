import pathlib as path
import pandas as pd
from pathlib import Path

data_path = Path(__file__).resolve().parent / "data" / "netflix_cleaned.csv"

df = pd.read_csv(data_path)

df["date_added"] = pd.to_datetime(
    df["date_added"], errors="coerce"
)

# Extract date-related features

df["year_added"] = df["date_added"].dt.year.astype("Int64")

df["month_added"] = df["date_added"].dt.month_name()

df["month_number"] = df["date_added"].dt.month.astype("Int64")

df["day_added"] = df["date_added"].dt.day.astype("Int64")

df["day_of_week"] = df["date_added"].dt.day_name()

df["quarter_added"] = df["date_added"].dt.quarter.astype("Int64")

print("Date Feature Engineering Completed!")

print(
    df[
        [
            "title",
            "date_added",
            "year_added",
            "month_added",
            "month_number",
            "day_added",
            "day_of_week",
            "quarter_added"
        ]
    ].head(10).to_string(index=False)
)

print("\nDataset Shape:", df.shape)

# Extract numeric duration

df["duration_value"] = (
    df["duration"]
    .str.extract(r"(\d+)")[0]
    .astype("Int64")
)

# Extract movie duration in minutes

df["movie_duration"] = df["duration_value"].where(
    df["type"] == "Movie"
)



df["tv_seasons"] = df["duration_value"].where(
    df["type"] == "TV Show"
)

print("\nDuration Feature Engineering Completed!")

print(
    df[
        [
            "title",
            "type",
            "duration",
            "duration_value",
            "movie_duration",
            "tv_seasons"
        ]
    ].head(15).to_string(index=False)
)

print("\nAverage Movie Duration:")
print(round(df["movie_duration"].mean(), 2), "minutes")

print("\nAverage TV Show Seasons:")
print(round(df["tv_seasons"].mean(), 2), "seasons")

print("\nDataset Shape:", df.shape)

# Country Feature Engineering

df["country_list"] = df["country"].apply(
    lambda x: [
        c.strip() for c in x.split(",")
        if c.strip() and c.strip() != "Unknown"
    ]
)

df["country_count"] = df["country_list"].apply(len)

df["first_listed_country"] = df["country_list"].apply(
    lambda x: x[0] if x else "Unknown"
)

print("\nCountry Feature Engineering Completed!")

print(
    df[
        ["title", "country_list", "country_count",
         "first_listed_country"]
    ].head(10).to_string(index=False)
)

# Genre Feature Engineering

df["genre_list"] = df["listed_in"].apply(
    lambda x: [
        g.strip() for g in x.split(",")
        if g.strip()
    ]
)

df["genre_count"] = df["genre_list"].apply(len)

df["first_listed_genre"] = df["genre_list"].apply(
    lambda x: x[0] if x else "Unknown"
)

print("\nGenre Feature Engineering Completed!")

print(
    df[
        ["title", "genre_list", "genre_count",
         "first_listed_genre"]
    ].head(10).to_string(index=False)
)


df["release_to_add_years"] = (
    df["year_added"] - df["release_year"]
)

df["release_decade"] = (
    (df["release_year"] // 10 * 10)
    .astype(str) + "s"
)

df["cast_count"] = df["cast"].apply(
    lambda x: len([
        c.strip() for c in x.split(",")
        if c.strip() and c.strip() != "Unknown"
    ])
)

df["director_count"] = df["director"].apply(
    lambda x: len([
        d.strip() for d in x.split(",")
        if d.strip() and d.strip() != "Unknown"
    ])
)


df["description_word_count"] = (
    df["description"].str.split().str.len()
)

print("\nAdditional Analytical Features Completed!")

print(
    df[
        [
            "title",
            "release_to_add_years",
            "release_decade",
            "cast_count",
            "director_count",
            "description_word_count"
        ]
    ].head(10).to_string(index=False)
)

print("\nFinal Dataset Shape:", df.shape)


#Feature Engineering Validation

print("\n========== FINAL VALIDATION ==========")

print("\nDataset Shape:", df.shape)

print("\nDuplicate Show IDs:")
print(df["show_id"].duplicated().sum())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nMovies With Missing Duration:")
print(
    df.loc[df["type"] == "Movie", "movie_duration"]
    .isna().sum()
)

print("\nTV Shows With Missing Seasons:")
print(
    df.loc[df["type"] == "TV Show", "tv_seasons"]
    .isna().sum()
)

print("\nTitles With Unknown Countries:")
print((df["country_count"] == 0).sum())

print("\nTitles With No Genres:")
print((df["genre_count"] == 0).sum())

print("\nNegative Release-to-Addition Year Differences:")
print((df["release_to_add_years"] < 0).sum())

print("\nTotal Engineered Features:", len(df.columns) - 12)

# Export Feature Engineered Dataset

import json

export_df = df.copy()

# Preserve list columns as JSON strings

for column in ["country_list", "genre_list"]:
    export_df[column] = export_df[column].apply(json.dumps)

output_path = (
    Path(__file__).resolve().parent
    / "data"
    / "netflix_engineered.csv"
)

export_df.to_csv(output_path, index=False)

print("\nFeature Engineered Dataset Exported Successfully!")
print("Saved to:", output_path)
print("Final Dataset Shape:", export_df.shape)