
import pandas as pd
import plotly.express as px
import streamlit as st

RED = "#E50914"
GRAY = "#808080"

px.defaults.template = "plotly_dark"
px.defaults.color_discrete_sequence = [RED, GRAY]

TYPE_COLORS = {
    "Movie": RED,
    "TV Show": GRAY
}


def style_chart(fig):

    fig.update_layout(
        paper_bgcolor="#191919",
        plot_bgcolor="#191919",
        font=dict(
            family="Arial, sans-serif",
            color="#C5C5C5",
            size=12
        ),
        title=dict(
            font=dict(
                size=18,
                color="#FFFFFF"
            ),
            x=0.03
        ),
        height=380,
        margin=dict(
            l=30,
            r=25,
            t=65,
            b=35
        ),
        hoverlabel=dict(
            bgcolor="#252525",
            font_color="#FFFFFF",
            bordercolor="#E50914"
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    fig.update_xaxes(
        gridcolor="#292929",
        zerolinecolor="#353535",
        automargin=True
    )

    fig.update_yaxes(
        gridcolor="#292929",
        zerolinecolor="#353535",
        automargin=True
    )

    return fig

# 1. Content distribution
@st.cache_data(show_spinner=False, max_entries=16)
def content_distribution(df):

    counts = df["type"].value_counts().reset_index()
    counts.columns = ["Type", "Count"]

    fig = px.pie(
        counts,
        names="Type",
        values="Count",
        hole=0.65,
        title="Content Distribution",
        color="Type",
        color_discrete_map=TYPE_COLORS
    )

    fig.update_traces(
        textinfo="percent",
        textfont_color="white"
    )

    fig.add_annotation(
        text=f"{len(df):,}",
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(size=24)
    )

    return style_chart(fig)


# 2. Genre analysis
@st.cache_data(show_spinner=False, max_entries=16)
def genre_chart(df):

    counts = (
        df["genre_list"]
        .explode()
        .dropna()
        .value_counts()
        .head(15)
        .reset_index()
    )

    counts.columns = ["Genre", "Count"]

    fig = px.bar(
        counts,
        x="Count",
        y="Genre",
        orientation="h",
        title="Top 15 Genres"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    return style_chart(fig)


# 3. Rating distribution
@st.cache_data(show_spinner=False, max_entries=16)
def rating_chart(df):

    counts = df["rating"].value_counts().reset_index()
    counts.columns = ["Rating", "Count"]

    fig = px.bar(
        counts,
        x="Rating",
        y="Count",
        title="Rating Distribution"
    )

    return style_chart(fig)


# 4. Global world map
@st.cache_data(show_spinner=False, max_entries=16)
def world_map(df):

    counts = (
        df["country_list"]
        .explode()
        .dropna()
        .value_counts()
        .reset_index()
    )

    counts.columns = ["Country", "Count"]

    fig = px.choropleth(
        counts,
        locations="Country",
        locationmode="country names",
        color="Count",
        hover_name="Country",
        color_continuous_scale="Reds",
        title="Global Content Associations"
    )

    fig.update_geos(
        showland=True,
        landcolor="#333333",
        showocean=True,
        oceancolor="#141414",
        showframe=False,
        bgcolor="#202020"
    )

    return style_chart(fig)


# 5. Top countries
@st.cache_data(show_spinner=False, max_entries=16)
def country_chart(df):

    counts = (
        df["country_list"]
        .explode()
        .dropna()
        .value_counts()
        .head(15)
        .reset_index()
    )

    counts.columns = ["Country", "Count"]

    fig = px.bar(
        counts,
        x="Count",
        y="Country",
        orientation="h",
        title="Top 15 Countries"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    return style_chart(fig)


# 6. Release trends
@st.cache_data(show_spinner=False, max_entries=16)
def release_trends(df):

    counts = (
        df.groupby(["release_year", "type"])
        .size()
        .reset_index(name="Count")
        .sort_values("release_year")
    )

    fig = px.line(
        counts,
        x="release_year",
        y="Count",
        color="type",
        color_discrete_map=TYPE_COLORS,
        title="Content Release Trends",
        labels={"release_year": "Release Year"}
    )

    return style_chart(fig)


# 7. Addition trends
@st.cache_data(show_spinner=False, max_entries=16)
def addition_trends(df):

    counts = (
        df.dropna(subset=["year_added"])
        .groupby(["year_added", "type"])
        .size()
        .reset_index(name="Count")
        .sort_values("year_added")
    )

    fig = px.area(
        counts,
        x="year_added",
        y="Count",
        color="type",
        color_discrete_map=TYPE_COLORS,
        title="Catalog Addition Trends",
        labels={"year_added": "Year Added"}
    )

    return style_chart(fig)


# 8. Monthly heatmap
@st.cache_data(show_spinner=False, max_entries=16)
def monthly_heatmap(df):

    valid = df.dropna(
        subset=["year_added", "month_number"]
    )

    if valid.empty:
        return None

    heatmap = valid.pivot_table(
        index="year_added",
        columns="month_number",
        values="show_id",
        aggfunc="count",
        fill_value=0
    )

    heatmap = heatmap.reindex(
        columns=range(1, 13),
        fill_value=0
    )

    # Mask months outside the source dataset's coverage.

    for year in heatmap.index:
        for month in heatmap.columns:

            if int(year) > 2021 or (
                int(year) == 2021 and month > 9
            ):
                heatmap.loc[year, month] = float("nan")

    heatmap.index = heatmap.index.astype(int)

    heatmap.columns = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]

    fig = px.imshow(
        heatmap,
        aspect="auto",
        color_continuous_scale="Reds",
        title="Monthly Content Addition Heatmap",
        labels={
            "x": "Month",
            "y": "Year",
            "color": "Titles"
        }
    )

    return style_chart(fig)


# 9. Movie duration
@st.cache_data(show_spinner=False, max_entries=16)
def duration_chart(df):

    movies = df[df["type"] == "Movie"]

    if movies.empty:
        return None

    fig = px.histogram(
        movies,
        x="movie_duration",
        nbins=25,
        marginal="box",
        title="Movie Duration Distribution",
        labels={"movie_duration": "Minutes"}
    )

    return style_chart(fig)


# 10. TV show seasons
@st.cache_data(show_spinner=False, max_entries=16)
def season_chart(df):

    shows = df[df["type"] == "TV Show"]

    if shows.empty:
        return None

    counts = (
        shows["tv_seasons"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    counts.columns = ["Seasons", "Count"]

    fig = px.bar(
        counts,
        x="Seasons",
        y="Count",
        title="TV Show Season Distribution"
    )

    fig.update_xaxes(dtick=1)

    return style_chart(fig)


# 11. Release-to-addition differences
@st.cache_data(show_spinner=False, max_entries=16)
def release_gap_chart(df):

    fig = px.histogram(
        df.dropna(subset=["release_to_add_years"]),
        x="release_to_add_years",
        color="type",
        barmode="overlay",
        opacity=0.75,
        color_discrete_map=TYPE_COLORS,
        title="Release-to-Addition Year Differences",
        labels={"release_to_add_years": "Year Difference"}
    )

    fig.add_vline(
        x=0,
        line_dash="dash",
        line_color="white"
    )

    return style_chart(fig)


# 12. Actor analysis
@st.cache_data(show_spinner=False, max_entries=16)
def actor_chart(df):

    names = (
        df["cast"]
        .str.split(",")
        .explode()
        .str.strip()
    )

    names = names.dropna()

    names = names[
        ~names.isin(["Unknown", ""])
    ]

    counts = (
        names.value_counts()
        .head(15)
        .reset_index()
    )

    counts.columns = ["Actor", "Count"]

    fig = px.bar(
        counts,
        x="Count",
        y="Actor",
        orientation="h",
        title="Most Frequently Listed Actors"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    return style_chart(fig)


# 13. Director analysis
@st.cache_data(show_spinner=False, max_entries=16)
def director_chart(df):

    names = (
        df["director"]
        .str.split(",")
        .explode()
        .str.strip()
    )

    names = names.dropna()

    names = names[
        ~names.isin(["Unknown", ""])
    ]

    counts = (
        names.value_counts()
        .head(15)
        .reset_index()
    )

    counts.columns = ["Director", "Count"]

    fig = px.bar(
        counts,
        x="Count",
        y="Director",
        orientation="h",
        title="Most Frequently Listed Directors"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    return style_chart(fig)


# 14. Release decade analysis
@st.cache_data(show_spinner=False, max_entries=16)
def decade_chart(df):

    counts = (
        df.groupby(["release_decade", "type"])
        .size()
        .reset_index(name="Count")
        .sort_values("release_decade")
    )

    fig = px.bar(
        counts,
        x="release_decade",
        y="Count",
        color="type",
        barmode="stack",
        color_discrete_map=TYPE_COLORS,
        title="Content by Release Decade"
    )

    return style_chart(fig)
