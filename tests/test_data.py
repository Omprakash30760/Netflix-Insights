
import pandas as pd


def test_dataset_shape(dataset):

    assert dataset.shape == (8807, 32)


def test_unique_show_ids(dataset):

    assert dataset["show_id"].is_unique


def test_missing_show_ids(dataset):

    assert dataset["show_id"].notna().all()


def test_missing_titles(dataset):

    assert dataset["title"].notna().all()


def test_content_types(dataset):

    assert set(dataset["type"].unique()) == {
        "Movie", "TV Show"
    }


def test_movie_count(dataset):

    assert (dataset["type"] == "Movie").sum() == 6131


def test_tv_show_count(dataset):

    assert (dataset["type"] == "TV Show").sum() == 2676


def test_date_column(dataset):

    assert pd.api.types.is_datetime64_any_dtype(
        dataset["date_added"]
    )


def test_missing_dates(dataset):

    assert dataset["date_added"].isna().sum() == 10


def test_movie_duration(dataset):

    movies = dataset[dataset["type"] == "Movie"]

    assert movies["movie_duration"].notna().all()

    assert (movies["movie_duration"] > 0).all()


def test_tv_seasons(dataset):

    shows = dataset[dataset["type"] == "TV Show"]

    assert shows["tv_seasons"].notna().all()

    assert (shows["tv_seasons"] > 0).all()


def test_duration_separation(dataset):

    movies = dataset[dataset["type"] == "Movie"]

    shows = dataset[dataset["type"] == "TV Show"]

    assert movies["tv_seasons"].isna().all()

    assert shows["movie_duration"].isna().all()


def test_country_lists(dataset):

    assert dataset["country_list"].apply(
        lambda value: isinstance(value, list)
    ).all()


def test_genre_lists(dataset):

    assert dataset["genre_list"].apply(
        lambda value: isinstance(value, list)
    ).all()


def test_country_counts(dataset):

    assert (
        dataset["country_list"].apply(len)
        == dataset["country_count"]
    ).all()


def test_genre_counts(dataset):

    assert (
        dataset["genre_list"].apply(len)
        == dataset["genre_count"]
    ).all()


def test_unknown_countries(dataset):

    assert (dataset["country_count"] == 0).sum() == 831


def test_empty_genres(dataset):

    assert (dataset["genre_count"] == 0).sum() == 0


def test_missing_ratings(dataset):

    assert dataset["rating"].notna().all()


def test_release_gap_anomalies(dataset):

    assert (
        dataset["release_to_add_years"] < 0
    ).sum() == 14
