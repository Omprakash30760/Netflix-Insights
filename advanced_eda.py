
import pandas as pd
import plotly.express as px
import plotly.io as pio
import json
import webbrowser
from pathlib import Path

# ==========================================
# 0. DATA LOADING AND CONFIGURATION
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

px.defaults.template = "plotly_dark"

px.defaults.color_discrete_sequence = [
    "#E50914",
    "#808080",
    "#FFFFFF",
    "#B81D24"
]

charts = []

movies = df[df["type"] == "Movie"].copy()
tv_shows = df[df["type"] == "TV Show"].copy()

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)


# ==========================================
# 1. MOVIES VS TV SHOWS
# ==========================================

type_counts = df["type"].value_counts().reset_index()
type_counts.columns = ["Type", "Count"]

fig1 = px.pie(
    type_counts,
    names="Type",
    values="Count",
    hole=0.6,
    title="Movies vs TV Shows",
    color="Type",
    color_discrete_map={
        "Movie": "#E50914",
        "TV Show": "#808080"
    }
)

fig1.update_traces(textinfo="percent+label")

charts.append(fig1)


# ==========================================
# 2. TOP 15 GENRES
# ==========================================

genre_counts = (
    df["genre_list"]
    .explode()
    .dropna()
    .value_counts()
    .head(15)
    .reset_index()
)

genre_counts.columns = ["Genre", "Count"]

fig2 = px.bar(
    genre_counts,
    x="Count",
    y="Genre",
    orientation="h",
    text="Count",
    title="Top 15 Netflix Genres"
)

fig2.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

charts.append(fig2)


# ==========================================
# 3. RATING DISTRIBUTION
# ==========================================

ratings = df["rating"].value_counts().reset_index()
ratings.columns = ["Rating", "Count"]

fig3 = px.bar(
    ratings,
    x="Rating",
    y="Count",
    text="Count",
    title="Content Rating Distribution"
)

fig3.update_layout(
    xaxis={"categoryorder": "total descending"}
)

charts.append(fig3)


# ==========================================
# 4. GEOGRAPHIC DISTRIBUTION
# ==========================================

countries = (
    df["country_list"]
    .explode()
    .dropna()
    .value_counts()
    .reset_index()
)

countries.columns = ["Country", "Count"]

fig4 = px.choropleth(
    countries,
    locations="Country",
    locationmode="country names",
    color="Count",
    hover_name="Country",
    color_continuous_scale="Reds",
    title="Global Netflix Content Distribution"
)

fig4.update_geos(
    showcoastlines=True,
    coastlinecolor="#555555",
    showland=True,
    landcolor="#252525",
    showocean=True,
    oceancolor="#141414",
    bgcolor="#141414"
)

charts.append(fig4)

# Top 15 countries

fig4b = px.bar(
    countries.head(15),
    x="Count",
    y="Country",
    orientation="h",
    text="Count",
    title="Top 15 Countries by Associated Titles"
)

fig4b.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

charts.append(fig4b)


# ==========================================
# 5. RELEASE-YEAR TRENDS
# ==========================================

release_trends = (
    df.groupby(["release_year", "type"])
    .size()
    .reset_index(name="Count")
    .sort_values("release_year")
)

fig5 = px.line(
    release_trends,
    x="release_year",
    y="Count",
    color="type",
    markers=True,
    title="Content Release-Year Trends",
    labels={
        "release_year": "Release Year",
        "type": "Content Type"
    }
)

charts.append(fig5)


# ==========================================
# 6. NETFLIX CONTENT ADDITION TRENDS
# ==========================================

addition_trends = (
    df.dropna(subset=["year_added"])
    .groupby(["year_added", "type"])
    .size()
    .reset_index(name="Count")
    .sort_values("year_added")
)

fig6 = px.area(
    addition_trends,
    x="year_added",
    y="Count",
    color="type",
    title="Netflix Content Additions by Year",
    labels={
        "year_added": "Year Added",
        "type": "Content Type"
    }
)

fig6.update_layout(
    annotations=[
        dict(
            text="2021 contains partial-year data.",
            x=1,
            y=1.12,
            xref="paper",
            yref="paper",
            showarrow=False
        )
    ]
)

charts.append(fig6)


# ==========================================
# 7. MONTHLY ADDITION HEATMAP
# ==========================================

monthly_data = df.dropna(
    subset=["year_added", "month_number"]
).copy()

monthly_data["year_added"] = (
    monthly_data["year_added"].astype(int)
)

monthly_data["month_number"] = (
    monthly_data["month_number"].astype(int)
)

monthly_counts = monthly_data.pivot_table(
    index="year_added",
    columns="month_number",
    values="show_id",
    aggfunc="count",
    fill_value=0
)

monthly_counts = monthly_counts.reindex(
    columns=range(1, 13),
    fill_value=0
)

# Mask months outside the dataset's observed date range

first_month = df["date_added"].min().to_period("M")
last_month = df["date_added"].max().to_period("M")

for year in monthly_counts.index:
    for month in monthly_counts.columns:
        period = pd.Period(
            year=int(year),
            month=int(month),
            freq="M"
        )

        if period < first_month or period > last_month:
            monthly_counts.loc[year, month] = float("nan")

monthly_counts.columns = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

fig7 = px.imshow(
    monthly_counts,
    color_continuous_scale="Reds",
    aspect="auto",
    title="Netflix Monthly Content Addition Heatmap",
    labels={
        "x": "Month",
        "y": "Year",
        "color": "Titles Added"
    }
)

charts.append(fig7)


# ==========================================
# 8. MOVIE DURATION ANALYSIS
# ==========================================

fig8 = px.histogram(
    movies,
    x="movie_duration",
    nbins=30,
    marginal="box",
    title="Movie Duration Distribution",
    labels={
        "movie_duration": "Duration (Minutes)"
    }
)

fig8.add_vline(
    x=movies["movie_duration"].mean(),
    line_dash="dash",
    line_color="white",
    annotation_text="Average Duration"
)

charts.append(fig8)


# ==========================================
# 9. TV SHOW SEASON ANALYSIS
# ==========================================

seasons = (
    tv_shows["tv_seasons"]
    .value_counts()
    .sort_index()
    .reset_index()
)

seasons.columns = ["Seasons", "Count"]

fig9 = px.bar(
    seasons,
    x="Seasons",
    y="Count",
    text="Count",
    title="TV Show Season Distribution"
)

fig9.update_xaxes(dtick=1)

charts.append(fig9)


# ==========================================
# 10. RELEASE-TO-ADDITION YEAR ANALYSIS
# ==========================================

fig10 = px.histogram(
    df.dropna(subset=["release_to_add_years"]),
    x="release_to_add_years",
    color="type",
    nbins=40,
    barmode="overlay",
    opacity=0.75,
    title="Release-to-Netflix-Addition Year Difference",
    labels={
        "release_to_add_years": "Calendar-Year Difference",
        "type": "Content Type"
    }
)

fig10.add_vline(
    x=0,
    line_dash="dash",
    line_color="white"
)

charts.append(fig10)

# Investigate negative year differences

negative_records = df[
    df["release_to_add_years"] < 0
]

print("\nRecords With Negative Year Differences:")

print(
    negative_records[
        [
            "title",
            "release_year",
            "year_added",
            "release_to_add_years"
        ]
    ].to_string(index=False)
)


# ==========================================
# 11. CAST AND DIRECTOR ANALYSIS
# ==========================================

actors = (
    df["cast"]
    .str.split(",")
    .explode()
    .str.strip()
)

actors = actors[
    actors.notna()
    & actors.ne("Unknown")
    & actors.ne("")
]

actor_counts = (
    actors.value_counts()
    .head(15)
    .reset_index()
)

actor_counts.columns = ["Actor", "Count"]

fig11a = px.bar(
    actor_counts,
    x="Count",
    y="Actor",
    orientation="h",
    text="Count",
    title="Top 15 Most Frequently Listed Actors"
)

fig11a.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

charts.append(fig11a)


directors = (
    df["director"]
    .str.split(",")
    .explode()
    .str.strip()
)

directors = directors[
    directors.notna()
    & directors.ne("Unknown")
    & directors.ne("")
]

director_counts = (
    directors.value_counts()
    .head(15)
    .reset_index()
)

director_counts.columns = ["Director", "Count"]

fig11b = px.bar(
    director_counts,
    x="Count",
    y="Director",
    orientation="h",
    text="Count",
    title="Top 15 Most Frequently Listed Directors"
)

fig11b.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

charts.append(fig11b)


# ==========================================
# 12. RELEASE DECADE ANALYSIS
# ==========================================

decades = (
    df.groupby(["release_decade", "type"])
    .size()
    .reset_index(name="Count")
    .sort_values("release_decade")
)

fig12 = px.bar(
    decades,
    x="release_decade",
    y="Count",
    color="type",
    barmode="stack",
    title="Netflix Content by Release Decade",
    labels={
        "release_decade": "Release Decade",
        "type": "Content Type"
    }
)

charts.append(fig12)


# ==========================================
# 13. SUMMARY STATISTICS
# ==========================================

unique_genres = (
    df["genre_list"].explode().dropna().nunique()
)

unique_countries = (
    df["country_list"].explode().dropna().nunique()
)

print("\n========== ADVANCED EDA SUMMARY ==========")

print("Total Titles:", len(df))
print("Total Movies:", len(movies))
print("Total TV Shows:", len(tv_shows))
print("Unique Genres:", unique_genres)
print("Unique Countries:", unique_countries)

print(
    "Average Movie Duration:",
    round(movies["movie_duration"].mean(), 2),
    "minutes"
)

print(
    "Average TV Show Seasons:",
    round(tv_shows["tv_seasons"].mean(), 2)
)

print("Most Common Genre:", genre_counts.iloc[0]["Genre"])
print("Top Country:", countries.iloc[0]["Country"])
print("Most Common Rating:", ratings.iloc[0]["Rating"])

print(
    "Titles With Missing Addition Date:",
    df["date_added"].isna().sum()
)

print(
    "Titles With Unknown Countries:",
    (df["country_count"] == 0).sum()
)

print(
    "Negative Year Differences:",
    len(negative_records)
)


# ==========================================
# 14. EXPORT INTERACTIVE HTML REPORT
# ==========================================

report_dir = BASE_DIR / "reports"
report_dir.mkdir(exist_ok=True)

report_path = report_dir / "advanced_eda_report.html"

html_parts = [
    """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
        <title>Netflix Insights - Advanced EDA</title>

        <style>
            body {
                background-color: #141414;
                color: white;
                font-family: Arial, sans-serif;
                margin: 0;
                padding: 24px;
            }

            h1 {
                color: #E50914;
                text-align: center;
                font-size: 36px;
            }

            .subtitle {
                text-align: center;
                color: #AAAAAA;
                margin-bottom: 32px;
            }

            .dashboard {
                display: grid;
                grid-template-columns:
                    repeat(auto-fit, minmax(min(450px, 100%), 1fr));
                gap: 20px;
            }

            .chart {
                background: #1c1c1c;
                border: 1px solid #333333;
                border-radius: 12px;
                padding: 12px;
                min-width: 0;
            }
        </style>
    </head>

    <body>
        <h1>NETFLIX INSIGHTS</h1>

        <p class="subtitle">
            Advanced Exploratory Data Analysis
            | Historical Catalog Dataset
            | Through September 2021
        </p>

        <div class="dashboard">
    """
]

for index, fig in enumerate(charts):

    fig.update_layout(
        paper_bgcolor="#1c1c1c",
        plot_bgcolor="#1c1c1c",
        font_color="white",
        autosize=True,
        height=480,
        margin=dict(l=45, r=30, t=75, b=45)
    )

    chart_html = pio.to_html(
        fig,
        full_html=False,
        include_plotlyjs=(index == 0),
        config={
            "responsive": True,
            "displaylogo": False
        }
    )

    html_parts.append(
        f'<section class="chart">{chart_html}</section>'
    )

html_parts.append("</div></body></html>")

report_path.write_text(
    "\n".join(html_parts),
    encoding="utf-8"
)

print("\nAdvanced EDA Completed Successfully!")
print("Total Visualizations Created:", len(charts))
print("Report Saved To:", report_path)

webbrowser.open(report_path.resolve().as_uri())
