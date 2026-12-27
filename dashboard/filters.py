
import streamlit as st


def reset_filters():

    keys = [
        "filter_types",
        "filter_years",
        "filter_countries",
        "filter_genres",
        "filter_ratings",
        "explorer_page"
    ]

    for key in keys:

        st.session_state.pop(key, None)


def filter_data(
    df,
    content_types=None,
    years=None,
    countries=None,
    genres=None,
    ratings=None
):

    mask = df["show_id"].notna()

    if content_types is not None:

        mask &= df["type"].isin(content_types)

    if years is not None:

        mask &= df["release_year"].between(
            years[0], years[1]
        )

    if countries:

        selected = set(countries)

        mask &= df["country_list"].apply(
            lambda values: bool(
                selected.intersection(values)
            )
        ).astype(bool)

    if genres:

        selected = set(genres)

        mask &= df["genre_list"].apply(
            lambda values: bool(
                selected.intersection(values)
            )
        ).astype(bool)

    if ratings:

        mask &= df["rating"].isin(ratings)

    return df.loc[mask].copy()


def apply_filters(df):

    st.sidebar.divider()
    st.sidebar.subheader("Filters")

    st.sidebar.button(
        "Reset All Filters",
        on_click=reset_filters,
        use_container_width=True
    )

    content_types = sorted(
        df["type"].dropna().unique().tolist()
    )

    selected_types = st.sidebar.multiselect(
        "Content Type",
        content_types,
        default=content_types,
        key="filter_types"
    )

    min_year = int(df["release_year"].min())

    max_year = int(df["release_year"].max())

    selected_years = st.sidebar.slider(
        "Release Year",
        min_year,
        max_year,
        (min_year, max_year),
        key="filter_years"
    )

    countries = sorted(
        df["country_list"]
        .explode()
        .dropna()
        .unique()
        .tolist()
    )

    selected_countries = st.sidebar.multiselect(
        "Country",
        countries,
        key="filter_countries"
    )

    genres = sorted(
        df["genre_list"]
        .explode()
        .dropna()
        .unique()
        .tolist()
    )

    selected_genres = st.sidebar.multiselect(
        "Genre",
        genres,
        key="filter_genres"
    )

    ratings = sorted(
        df["rating"].dropna().unique().tolist()
    )

    selected_ratings = st.sidebar.multiselect(
        "Rating",
        ratings,
        key="filter_ratings"
    )

    return filter_data(
        df,
        content_types=selected_types,
        years=selected_years,
        countries=selected_countries,
        genres=selected_genres,
        ratings=selected_ratings
    )
