
import pandas as pd
import json
from pathlib import Path

# ==========================================
# 0. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    BASE_DIR / "data" / "netflix_engineered.csv"
)

df["date_added"] = pd.to_datetime(
    df["date_added"], errors="coerce"
)

df["country_list"] = df["country_list"].apply(json.loads)
df["genre_list"] = df["genre_list"].apply(json.loads)

movies = df[df["type"] == "Movie"]
tv_shows = df[df["type"] == "TV Show"]

total = len(df)

insights = []


def add_insight(title, content):
    insights.append((title, content))
    print(f"\n{title}")
    print(content)


# ==========================================
# 1. CONTENT PORTFOLIO INSIGHTS
# ==========================================

movie_count = len(movies)
tv_count = len(tv_shows)

movie_pct = movie_count / total * 100
tv_pct = tv_count / total * 100

add_insight(
    "1. Content Portfolio",
    f"The dataset contains {total:,} titles, "
    f"including {movie_count:,} movies ({movie_pct:.2f}%) "
    f"and {tv_count:,} TV shows ({tv_pct:.2f}%). "
    f"Movies are the dominant catalog category, "
    f"with approximately {movie_count / tv_count:.2f} "
    f"movies for every TV show."
)


# ==========================================
# 2. GENRE INSIGHTS
# ==========================================

genres = (
    df["genre_list"]
    .explode()
    .dropna()
    .value_counts()
)

top_genre = genres.index[0]
top_genre_count = genres.iloc[0]

top_movie_genre = (
    movies["genre_list"]
    .explode()
    .dropna()
    .value_counts()
    .idxmax()
)

top_tv_genre = (
    tv_shows["genre_list"]
    .explode()
    .dropna()
    .value_counts()
    .idxmax()
)

add_insight(
    "2. Genre Distribution",
    f"The catalog contains {len(genres)} distinct genre labels. "
    f"The most frequently listed genre is {top_genre}, "
    f"appearing on {top_genre_count:,} titles. "
    f"The leading movie genre is {top_movie_genre}, "
    f"while the leading TV show genre is {top_tv_genre}. "
    f"These figures measure catalog representation, "
    f"not audience popularity."
)


# ==========================================
# 3. GEOGRAPHIC INSIGHTS
# ==========================================

countries = (
    df["country_list"]
    .explode()
    .dropna()
    .value_counts()
)

known_country_titles = (
    df["country_count"] > 0
).sum()

international_titles = (
    df["country_count"] > 1
).sum()

international_pct = (
    international_titles / known_country_titles * 100
)

top_country = countries.index[0]
top_country_count = countries.iloc[0]

add_insight(
    "3. Geographic Representation",
    f"The dataset contains {len(countries)} distinct "
    f"country labels. {top_country} is associated with "
    f"the largest number of titles ({top_country_count:,}). "
    f"{international_titles:,} titles are associated with "
    f"multiple countries, representing "
    f"{international_pct:.2f}% of titles with known "
    f"country information. Country associations "
    f"do not measure regional Netflix availability."
)


# ==========================================
# 4. RATING INSIGHTS
# ==========================================

known_ratings = df[df["rating"] != "Unknown"]

rating_counts = (
    known_ratings["rating"].value_counts()
)

top_rating = rating_counts.index[0]
top_rating_count = rating_counts.iloc[0]

rating_pct = (
    top_rating_count / len(known_ratings) * 100
)

add_insight(
    "4. Audience Maturity Ratings",
    f"The most frequently recorded maturity rating "
    f"is {top_rating}, covering {top_rating_count:,} "
    f"titles ({rating_pct:.2f}% of known ratings). "
    f"This identifies the dominant catalog rating, "
    f"not the age distribution of actual viewers."
)


# ==========================================
# 5. CONTENT ADDITION TRENDS
# ==========================================

yearly_additions = (
    df.dropna(subset=["year_added"])
    .groupby("year_added")
    .size()
    .sort_index()
)

# Exclude partial first and final calendar years
# from the peak-year comparison.

first_date = df["date_added"].min()
last_date = df["date_added"].max()

comparison_years = yearly_additions[
    (yearly_additions.index > first_date.year)
    & (yearly_additions.index < last_date.year)
]

if not comparison_years.empty:

    peak_year = int(comparison_years.idxmax())
    peak_count = int(comparison_years.max())

    add_insight(
        "5. Content Addition Trends",
        f"Among the intervening calendar years, "
        f"{peak_year} recorded the highest number "
        f"of catalog additions ({peak_count:,} titles). "
        f"The dataset spans {first_date.date()} to "
        f"{last_date.date()}. Boundary years were excluded "
        f"from the peak-year comparison. These numbers "
        f"describe recorded additions within this dataset."
    )


# ==========================================
# 6. DURATION AND SEASON INSIGHTS
# ==========================================

avg_duration = movies["movie_duration"].mean()
median_duration = movies["movie_duration"].median()

avg_seasons = tv_shows["tv_seasons"].mean()

single_season = (
    tv_shows["tv_seasons"] == 1
).sum()

single_season_pct = (
    single_season / tv_shows["tv_seasons"].count() * 100
)

add_insight(
    "6. Duration and Season Patterns",
    f"The average movie duration is "
    f"{avg_duration:.2f} minutes, while the median "
    f"is {median_duration:.0f} minutes. "
    f"TV shows average {avg_seasons:.2f} seasons. "
    f"{single_season:,} TV shows have only one season "
    f"({single_season_pct:.2f}% of shows with known "
    f"season counts). This describes catalog structure, "
    f"not cancellation rates or viewing success."
)


# ==========================================
# 7. RELEASE-TO-ADDITION INSIGHTS
# ==========================================

valid_gaps = df[
    df["release_to_add_years"] >= 0
]["release_to_add_years"]

same_year = (valid_gaps == 0).sum()

same_year_pct = (
    same_year / len(valid_gaps) * 100
)

negative_gaps = (
    df["release_to_add_years"] < 0
).sum()

add_insight(
    "7. Release-to-Addition Patterns",
    f"Among {len(valid_gaps):,} titles with "
    f"non-negative year differences, "
    f"{same_year:,} titles ({same_year_pct:.2f}%) "
    f"were added during their recorded release year. "
    f"The median calendar-year difference is "
    f"{valid_gaps.median():.0f} years. "
    f"{negative_gaps} negative differences were excluded "
    f"from this calculation and flagged for investigation."
)


# ==========================================
# 8. DATA QUALITY INSIGHTS
# ==========================================

unknown_country = (
    df["country_count"] == 0
).sum()

unknown_director = (
    df["director_count"] == 0
).sum()

unknown_cast = (
    df["cast_count"] == 0
).sum()

missing_dates = df["date_added"].isna().sum()

unknown_ratings = (
    df["rating"] == "Unknown"
).sum()

add_insight(
    "8. Data Quality and Limitations",
    f"The dataset contains {total:,} titles and "
    f"{df['show_id'].duplicated().sum()} duplicate show IDs. "
    f"However, {unknown_country:,} titles have unknown "
    f"country information, {unknown_director:,} have no "
    f"known director, {unknown_cast:,} have no known cast, "
    f"{unknown_ratings:,} have unknown ratings, and "
    f"{missing_dates} lack addition dates. "
    f"The findings represent a historical catalog snapshot, "
    f"not the current Netflix catalog."
)


# ==========================================
# 9. BUSINESS RECOMMENDATIONS
# ==========================================

add_insight(
    "9. Recommended Further Analysis",
    "Combine catalog information with audience engagement, "
    "watch hours, completion rates, production costs, "
    "regional availability and subscriber data before "
    "making content investment or acquisition decisions. "
    "The current dataset supports catalog analysis "
    "but cannot measure profitability or audience demand."
)


# ==========================================
# 10. EXPORT BUSINESS INSIGHTS REPORT
# ==========================================

report_dir = BASE_DIR / "reports"

report_dir.mkdir(exist_ok=True)

report_path = report_dir / "business_insights.md"

report_lines = [
    "# Netflix Insights - Business Insights Report",
    "",
    "## Executive Summary",
    "",
    f"- Total titles: {total:,}",
    f"- Movies: {movie_count:,}",
    f"- TV Shows: {tv_count:,}",
    f"- Analytical columns: {len(df.columns)}",
    f"- Dataset cutoff: {last_date.date()}",
    ""
]

for title, content in insights:
    report_lines.append(f"## {title}")
    report_lines.append("")
    report_lines.append(content)
    report_lines.append("")

report_path.write_text(
    "\n".join(report_lines),
    encoding="utf-8"
)

insights_df = pd.DataFrame(
    insights,
    columns=["Category", "Insight"]
)

insights_df.to_csv(
    report_dir / "business_insights.csv",
    index=False
)

print("\n========================================")
print("BUSINESS INSIGHTS COMPLETED SUCCESSFULLY")
print("========================================")

print("Total Insights:", len(insights))

print("Report Saved To:", report_path)

print(
    "CSV Report:",
    report_dir / "business_insights.csv"
)
