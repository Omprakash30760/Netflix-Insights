
from dashboard.filters import filter_data


def test_no_filters(dataset):

    result = filter_data(dataset)

    assert len(result) == len(dataset)


def test_movie_filter(dataset):

    result = filter_data(
        dataset,
        content_types=["Movie"]
    )

    assert len(result) == 6131

    assert (result["type"] == "Movie").all()


def test_tv_show_filter(dataset):

    result = filter_data(
        dataset,
        content_types=["TV Show"]
    )

    assert len(result) == 2676

    assert (result["type"] == "TV Show").all()


def test_year_filter(dataset):

    result = filter_data(
        dataset,
        years=(2000, 2010)
    )

    assert not result.empty

    assert result["release_year"].between(
        2000, 2010
    ).all()


def test_country_filter(dataset):

    result = filter_data(
        dataset,
        countries=["India"]
    )

    assert not result.empty

    assert result["country_list"].apply(
        lambda values: "India" in values
    ).all()


def test_genre_filter(dataset):

    result = filter_data(
        dataset,
        genres=["Comedies"]
    )

    assert not result.empty

    assert result["genre_list"].apply(
        lambda values: "Comedies" in values
    ).all()


def test_rating_filter(dataset):

    result = filter_data(
        dataset,
        ratings=["TV-MA"]
    )

    assert not result.empty

    assert (result["rating"] == "TV-MA").all()


def test_combined_filters(dataset):

    result = filter_data(
        dataset,
        content_types=["Movie"],
        years=(2000, 2021),
        countries=["India"],
        genres=["Comedies"],
        ratings=["TV-14"]
    )

    assert list(result.columns) == list(dataset.columns)

    assert (result["type"] == "Movie").all()

    assert result["release_year"].between(
        2000, 2021
    ).all()

    assert result["country_list"].apply(
        lambda values: "India" in values
    ).all()

    assert result["genre_list"].apply(
        lambda values: "Comedies" in values
    ).all()

    assert (result["rating"] == "TV-14").all()


def test_zero_results(dataset):

    result = filter_data(
        dataset,
        years=(1800, 1801),
        countries=["India"],
        genres=["Comedies"],
        ratings=["TV-MA"]
    )

    assert result.empty

    assert result.shape[1] == 32

    assert "rating" in result.columns


def test_no_content_types(dataset):

    result = filter_data(
        dataset,
        content_types=[]
    )

    assert result.empty

    assert result.shape[1] == 32


def test_original_dataset_unchanged(dataset):

    original = dataset.copy(deep=True)

    filter_data(
        dataset,
        content_types=["Movie"]
    )

    assert dataset.equals(original)
