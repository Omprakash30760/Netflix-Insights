from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    BASE_DIR / "data" / "netflix_titles.csv"
)



text_columns = df.select_dtypes(include="object").columns

for column in text_columns:
    df[column] = df[column].str.strip()

# Convert empty strings into missing values
df.replace("", pd.NA, inplace=True)

print("Text Standardization Completed!")

print("\nDataset Information:")
df.info()

print("\nMissing Values After Standardization:")
print(df.isnull().sum())

print("\nDataset Shape:")
print(df.shape)


df["date_added"] = pd.to_datetime(
    df["date_added"],
    format="%B %d, %Y",
    errors="coerce"
)

print("\nDate Column Data Type:")
print(df["date_added"].dtype)

print("\nDate Range:")
print(df["date_added"].min())
print(df["date_added"].max())



df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")

print("\nMissing Text Values Handled Successfully!")


print("\nRecords With Missing Duration:")

print(
    df.loc[
        df["duration"].isna(),
        ["show_id", "title", "type", "rating", "duration"]
    ].to_string(index=False)
)


print("\nRecords With Missing Rating:")

print(
    df.loc[
        df["rating"].isna(),
        ["show_id", "title", "type", "rating", "duration"]
    ].to_string(index=False)
)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nDataset Shape:")
print(df.shape)



mask = (
    df["duration"].isna()
    & df["rating"].str.fullmatch(r"\d+\s+min", na=False)
)


df.loc[mask, "duration"] = df.loc[mask, "rating"]


df.loc[mask, "rating"] = pd.NA



df["rating"] = df["rating"].fillna("Unknown")

print("\nDuration and Rating Correction Completed!")

print("\nCorrected Records:")
print(
    df.loc[mask, ["show_id", "title", "rating", "duration"]]
    .to_string(index=False)
)

print("\nRemaining Missing Values:")
print(df.isnull().sum())



print("\n========== DATA VALIDATION ==========")

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nDuplicate Show IDs:")
print(df["show_id"].duplicated().sum())

print("\nContent Types:")
print(df["type"].value_counts())

print("\nUnique Ratings:")
print(df["rating"].unique())

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nFinal Data Types:")
print(df.dtypes)

print("\nFinal Dataset Shape:")
print(df.shape)


output_path = Path(__file__).resolve().parent / "data" / "netflix_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned Dataset Exported Successfully!")
print("Saved to:", output_path)
print("Final Dataset Shape:", df.shape)