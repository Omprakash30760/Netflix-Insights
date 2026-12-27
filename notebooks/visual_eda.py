import plotly.express as px
import pandas as pd

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    BASE_DIR / "data" / "netflix_titles.csv"
)

type_counts = df["type"].value_counts().reset_index()

type_counts.columns = ["Content Type", "Count"]

# print(type_counts)

country_counts = (
    df["country"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
    .reset_index()
)



country_counts.columns = ["Country", "Number of Titles"]

# print(country_counts)


fig=px.pie(
    type_counts,
    names="Content Type",
    values="Count",
    title="Netflix Content Distribution",

)

fig.update_traces(
    textinfo="label+percent",
    hovertemplate="%{label}: %{value}<extra></extra>"
)


fig.update_layout(
    template="plotly_dark",
    title_x=0.5
)

fig.show()

fig=px.bar(
    country_counts.sort_values("Number of Titles"),
    x="Number of Titles",
    y="Country",
    orientation="h",
    title="Top 10 Countries by Netflix Content",
    text="Number of Titles"
)
fig.update_layout(
    template="plotly_dark",
    title_x=0.5,
    xaxis_title="Number of Titles",
    yaxis_title="Country"
)

fig.update_traces(  
    textposition="outside"
)
fig.show()

year_counts = (
    df["release_year"]
    .value_counts()
    .sort_index()
    .reset_index()
)

year_counts.columns = ["Release Year", "Number of Titles"]

fig=px.line(
    year_counts,
    x="Release Year",
    y="Number of Titles",
    title="Netflix Content Release Trends",
    markers=True
)

fig.update_layout(
    template="plotly_dark",
    title_x=0.5,
    xaxis_title="Release Year",
    yaxis_title="Number of Titles"
)

fig.show()