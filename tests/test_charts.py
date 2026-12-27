
import pytest
import plotly.graph_objects as go

from dashboard import charts


CHART_FUNCTIONS = [
    charts.content_distribution,
    charts.genre_chart,
    charts.rating_chart,
    charts.world_map,
    charts.country_chart,
    charts.release_trends,
    charts.addition_trends,
    charts.monthly_heatmap,
    charts.duration_chart,
    charts.season_chart,
    charts.release_gap_chart,
    charts.actor_chart,
    charts.director_chart,
    charts.decade_chart
]


@pytest.mark.parametrize(
    "chart_function",
    CHART_FUNCTIONS
)
def test_chart_generation(dataset, chart_function):

    figure = chart_function(dataset)

    assert isinstance(figure, go.Figure)

    assert len(figure.data) > 0


def test_movie_only_duration(dataset):

    movies = dataset[dataset["type"] == "Movie"]

    assert charts.duration_chart(movies) is not None

    assert charts.season_chart(movies) is None


def test_tv_only_seasons(dataset):

    shows = dataset[dataset["type"] == "TV Show"]

    assert charts.season_chart(shows) is not None

    assert charts.duration_chart(shows) is None


def test_heatmap_missing_dates(dataset):

    subset = dataset[dataset["date_added"].isna()]

    assert charts.monthly_heatmap(subset) is None
