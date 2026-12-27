
import streamlit as st


def show_metrics(df):

    movies = df[df["type"] == "Movie"]
    shows = df[df["type"] == "TV Show"]

    countries = (
        df["country_list"]
        .explode()
        .dropna()
        .nunique()
    )

    genres = (
        df["genre_list"]
        .explode()
        .dropna()
        .nunique()
    )

    columns = st.columns(5)

    columns[0].metric(
        "Total Titles", f"{len(df):,}"
    )

    columns[1].metric(
        "Movies", f"{len(movies):,}"
    )

    columns[2].metric(
        "TV Shows", f"{len(shows):,}"
    )

    columns[3].metric(
        "Countries", countries
    )

    columns[4].metric(
        "Genres", genres
    )


def render_chart(fig):

    if fig is None:

        st.info("No data available for this chart.")

    else:

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displaylogo": False}
        )


def show_title_details(record):

    st.subheader(record["title"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Type", record["type"])

    col2.metric(
        "Release Year",
        str(record["release_year"])
    )

    col3.metric("Rating", record["rating"])

    col4.metric("Duration", record["duration"])

    st.markdown("**Description**")
    st.write(record["description"])

    st.markdown("**Director**")
    st.write(record["director"])

    st.markdown("**Cast**")
    st.write(record["cast"])

    st.markdown("**Countries**")
    st.write(record["country"])

    st.markdown("**Genres**")
    st.write(record["listed_in"])

    st.markdown("**Date Added**")
    st.write(
        str(record["date_added"])[:10]
        if str(record["date_added"]) != "NaT"
        else "Unknown"
    )


def show_dynamic_insights(df):

    if df.empty:
        st.info("No insights available.")
        return

    total = len(df)

    movie_count = (df["type"] == "Movie").sum()
    tv_count = (df["type"] == "TV Show").sum()

    genres = (
        df["genre_list"]
        .explode()
        .dropna()
        .value_counts()
    )

    countries = (
        df["country_list"]
        .explode()
        .dropna()
        .value_counts()
    )

    st.subheader("Key Findings")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.caption("MOVIE REPRESENTATION")

            st.markdown(
                f"### {movie_count / total * 100:.1f}%"
            )

            st.caption(f"{movie_count:,} movie titles")

        with st.container(border=True):

            st.caption("TV SHOW REPRESENTATION")

            st.markdown(
                f"### {tv_count / total * 100:.1f}%"
            )

            st.caption(f"{tv_count:,} TV shows")

    with col2:

        with st.container(border=True):

            st.caption("LEADING GENRE")

            st.markdown(
                f"### {genres.index[0]}"
                if not genres.empty
                else "Unknown"
            )

            if not genres.empty:

                st.caption(
                    f"{genres.iloc[0]:,} associated titles"
                )

        with st.container(border=True):

            st.caption("LEADING COUNTRY")

            st.markdown(
                f"### {countries.index[0]}"
                if not countries.empty
                else "Unknown"
            )

            if not countries.empty:

                st.caption(
                    f"{countries.iloc[0]:,} associated titles"
                )

    st.caption(
        "Findings update automatically with active filters."
    )
