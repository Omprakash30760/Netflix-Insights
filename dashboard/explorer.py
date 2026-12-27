
import streamlit as st
import math
import json

from dashboard.components import show_title_details



@st.cache_data(max_entries=16)
def convert_to_csv(data):

    export = data.copy()

    for column in ["country_list", "genre_list"]:

        if column in export.columns:

            export[column] = export[column].apply(
                json.dumps
            )

    def sanitize(value):

        if isinstance(value, str):

            if (
                value.lstrip().startswith(
                    ("=", "+", "-", "@")
                )
                or value.startswith(
                    ("\t", "\r", "\n")
                )
            ):

                return "'" + value

        return value

    for column in export.select_dtypes(
        include=["object", "string"]
    ).columns:

        export[column] = export[column].map(
            sanitize
        )

    return export.to_csv(
        index=False
    ).encode("utf-8-sig")



def reset_page():

    st.session_state["explorer_page"] = 1


def content_explorer(df):

    st.title("Content Explorer")

    st.caption(
        "Search and explore individual movies and TV shows."
    )

    # ======================================
    # SEARCH AND SORT CONTROLS
    # ======================================

    col1, col2 = st.columns([2, 1])

    with col1:

        search = st.text_input(
            "Search content",
            placeholder="Search title, actor or director...",
            key="explorer_search",
            on_change=reset_page
        )

    with col2:

        search_by = st.selectbox(
            "Search By",
            [
                "All Fields",
                "Title",
                "Actor",
                "Director",
                "Description"
            ],
            key="explorer_search_by",
            on_change=reset_page
        )

    results = df.copy()

    if search.strip():

        query = search.strip()

        search_columns = {
            "Title": ["title"],
            "Actor": ["cast"],
            "Director": ["director"],
            "Description": ["description"],
            "All Fields": [
                "title",
                "cast",
                "director",
                "description"
            ]
        }

        mask = results[
            search_columns[search_by]
        ].apply(
            lambda column: column.astype(str).str.contains(
                query,
                case=False,
                regex=False,
                na=False
            )
        ).any(axis=1)

        results = results.loc[mask].copy()

    # ======================================
    # SORTING
    # ======================================

    sort_col, order_col, size_col = st.columns(3)

    with sort_col:

        sort_by = st.selectbox(
            "Sort By",
            [
                "Title",
                "Release Year",
                "Date Added",
                "Content Type",
                "Rating"
            ],
            key="explorer_sort",
            on_change=reset_page
        )

    with order_col:

        order = st.selectbox(
            "Sort Order",
            ["Ascending", "Descending"],
            key="explorer_order",
            on_change=reset_page
        )

    with size_col:

        page_size = st.selectbox(
            "Titles Per Page",
            [10, 25, 50, 100],
            index=1,
            key="explorer_page_size",
            on_change=reset_page
        )

    sort_columns = {
        "Title": "title",
        "Release Year": "release_year",
        "Date Added": "date_added",
        "Content Type": "type",
        "Rating": "rating"
    }

    results = results.sort_values(
        sort_columns[sort_by],
        ascending=(order == "Ascending"),
        na_position="last"
    )

    total_results = len(results)

    st.metric(
        "Matching Titles",
        f"{total_results:,}"
    )

    if results.empty:

        st.info("No titles match your search.")

        return

    # ======================================
    # DOWNLOAD FILTERED DATASET
    # ======================================

    st.download_button(
        "Download Matching Titles (CSV)",
        data=convert_to_csv(results),
        file_name="netflix_filtered_titles.csv",
        mime="text/csv"
    )

    # ======================================
    # PAGINATION
    # ======================================

    total_pages = max(
        1,
        math.ceil(total_results / page_size)
    )

    current_page = st.session_state.get(
        "explorer_page", 1
    )

    st.session_state["explorer_page"] = max(
        1,
        min(current_page, total_pages)
    )

    if total_pages > 1:

        page = st.number_input(
            "Page",
            min_value=1,
            max_value=total_pages,
            step=1,
            key="explorer_page"
        )

    else:

        page = 1

    start = (page - 1) * page_size

    end = min(
        start + page_size,
        total_results
    )

    page_data = results.iloc[start:end]

    st.caption(
        f"Showing titles {start + 1}–{end} "
        f"of {total_results:,} | "
        f"Page {page} of {total_pages}"
    )

    st.dataframe(
        page_data[
            [
                "title",
                "type",
                "release_year",
                "rating",
                "duration",
                "country"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )

    # ======================================
    # INDIVIDUAL TITLE DETAILS
    # ======================================

    st.divider()

    st.subheader("Explore Individual Title")

    options = {
        row.show_id: (
            f"{row.title} ({row.release_year})"
        )
        for row in page_data.itertuples()
    }

    selected_id = st.selectbox(
        "Select a title from this page",
        options=list(options),
        format_func=options.get
    )

    selected_record = results[
        results["show_id"] == selected_id
    ]

    record = selected_record.iloc[0]

    show_title_details(record)

    # Download individual title

    st.download_button(
        "Download Title Details",
        data=convert_to_csv(selected_record),
        file_name=f"netflix_{selected_id}.csv",
        mime="text/csv"
    )
