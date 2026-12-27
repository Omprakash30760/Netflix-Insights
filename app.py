
import streamlit as st
import pandas as pd
import json
from pathlib import Path

from dashboard.styles import apply_styles
from dashboard.filters import apply_filters
from dashboard.explorer import content_explorer

from dashboard.components import (
    show_metrics,
    render_chart,
    show_dynamic_insights
)
from dashboard import charts


# ==========================================
# APPLICATION CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

ASSETS_DIR = BASE_DIR / "assets"

LOGO_PATH = ASSETS_DIR / "netflix_logo.webp"

ICON_PATH = ASSETS_DIR / "netflix_icon.webp"

st.set_page_config(
    page_title="Netflix Insights",
    page_icon=str(ICON_PATH) if ICON_PATH.exists() else "🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_styles()

# ==========================================
# DATA LOADING
# ==========================================

@st.cache_data
def load_data(path, modified_time):

    data = pd.read_csv(path)

    data["date_added"] = pd.to_datetime(
        data["date_added"],
        errors="coerce"
    )

    data["country_list"] = (
        data["country_list"].apply(json.loads)
    )

    data["genre_list"] = (
        data["genre_list"].apply(json.loads)
    )

    return data


data_path = BASE_DIR / "data" / "netflix_engineered.csv"

if not data_path.exists():

    st.error("Engineered dataset not found.")

    st.stop()

try:

    df = load_data(
        str(data_path),
        data_path.stat().st_mtime
    )

except (OSError, ValueError, KeyError) as error:

    st.error(f"Unable to load dataset: {error}")

    st.stop()

if df.empty:

    st.warning("The dataset is empty.")

    st.stop()


# ==========================================
# SIDEBAR
# ==========================================

if LOGO_PATH.exists():

    st.sidebar.image(
        str(LOGO_PATH),
        use_container_width=True
    )

    st.sidebar.markdown("### INSIGHTS")

else:

    st.sidebar.title("Netflix Insights")

st.sidebar.caption(
    "Content Intelligence Dashboard"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Content Analysis",
        "Geographic Insights",
        "Content Explorer",
        "Business Insights",
        "About"
    ]
)

filtered_df = apply_filters(df)

st.sidebar.divider()

st.sidebar.metric(
    "Matching Titles",
    f"{len(filtered_df):,}"
)

st.sidebar.caption(
    "Historical dataset through September 2021"
)

if filtered_df.empty and page not in [
    "About", "Business Insights"
]:

    st.warning(
        "No titles match your filters. "
        "Try selecting different filters."
    )

    st.stop()


# ==========================================
# OVERVIEW
# ==========================================

if page == "Overview":

    st.title("Catalog Overview")

    st.caption(
        f"Analyzing {len(filtered_df):,} of "
        f"{len(df):,} titles"
    )

    show_metrics(filtered_df)
    show_dynamic_insights(filtered_df)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        render_chart(
            charts.content_distribution(filtered_df)
        )

    with col2:

        render_chart(
            charts.addition_trends(filtered_df)
        )

    render_chart(
        charts.release_trends(filtered_df)
    )

    render_chart(
        charts.monthly_heatmap(filtered_df)
    )

    st.caption(
        "2021 is a partial year. "
        "Recorded additions do not measure subscriber growth."
    )
    


# ==========================================
# CONTENT ANALYSIS
# ==========================================

elif page == "Content Analysis":

    st.title("Content Analytics")

    show_metrics(filtered_df)

    st.divider()

    tab1, tab2, tab3 = st.tabs([
        "Genres & Ratings",
        "Duration & Seasons",
        "Cast & Directors"
    ])

    with tab1:

        col1, col2 = st.columns(2)

        with col1:
            render_chart(
                charts.genre_chart(filtered_df)
            )

        with col2:
            render_chart(
                charts.rating_chart(filtered_df)
            )

        render_chart(
            charts.decade_chart(filtered_df)
        )

    with tab2:

        col1, col2 = st.columns(2)

        with col1:
            render_chart(
                charts.duration_chart(filtered_df)
            )

        with col2:
            render_chart(
                charts.season_chart(filtered_df)
            )

        render_chart(
            charts.release_gap_chart(filtered_df)
        )

    with tab3:

        col1, col2 = st.columns(2)

        with col1:
            render_chart(
                charts.actor_chart(filtered_df)
            )

        with col2:
            render_chart(
                charts.director_chart(filtered_df)
            )


# ==========================================
# GEOGRAPHIC INSIGHTS
# ==========================================

elif page == "Geographic Insights":

    st.title("Global Content Insights")

    known_countries = (
        filtered_df["country_count"] > 0
    ).sum()

    multiple_countries = (
        filtered_df["country_count"] > 1
    ).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Known Country Information",
        f"{known_countries:,}"
    )

    col2.metric(
        "Multiple Country Associations",
        f"{multiple_countries:,}"
    )

    col3.metric(
        "Unknown Country",
        f"{len(filtered_df) - known_countries:,}"
    )

    render_chart(
        charts.world_map(filtered_df)
    )

    render_chart(
        charts.country_chart(filtered_df)
    )

    st.caption(
        "Country associations do not indicate "
        "regional viewing availability."
    )


# ==========================================
# CONTENT EXPLORER
# ==========================================

elif page == "Content Explorer":

    content_explorer(filtered_df)


# ==========================================
# BUSINESS INSIGHTS
# ==========================================

elif page == "Business Insights":

    st.title("Business Insights")

    st.info(
        "This report summarizes the complete dataset "
        "and is not affected by sidebar filters."
    )

    report_path = (
        BASE_DIR / "reports" / "business_insights.md"
    )

    if report_path.exists():

        st.markdown(
            report_path.read_text(encoding="utf-8")
        )

    else:

        st.warning(
            "Run business_insights.py to generate "
            "the report."
        )


# ==========================================
# ABOUT
# ==========================================

elif page == "About":

    st.title("About Netflix Insights")

    st.markdown("""
    ### Project Overview

    An independent Data Science portfolio project
    analyzing historical Netflix catalog information.

    ### Technology Stack

    - Python
    - Pandas
    - Plotly
    - Streamlit

    ### Data Pipeline

    Raw Dataset → Data Cleaning →
    Feature Engineering → Advanced EDA →
    Business Insights → Interactive Dashboard

    ### Limitations

    The dataset covers catalog information through
    September 2021. It does not represent current
    Netflix availability, revenue or viewing behavior.

    This project is educational and is not affiliated
    with Netflix.
    """)

    col1, col2 = st.columns(2)

    col1.metric("Total Titles", f"{len(df):,}")

    col2.metric("Dataset Features", len(df.columns))


st.divider()

st.caption(
    "Netflix Insights | Independent Data Science "
    "Portfolio Project"
)
