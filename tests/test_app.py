
import pytest
from pathlib import Path
from streamlit.testing.v1 import AppTest


BASE_DIR = Path(__file__).resolve().parents[1]

APP_PATH = str(BASE_DIR / "app.py")


@pytest.fixture
def app():

    application = AppTest.from_file(
        APP_PATH,
        default_timeout=60
    )

    application.run()

    return application


def test_application_startup(app):

    assert len(app.exception) == 0


@pytest.mark.parametrize(
    "page",
    [
        "Overview",
        "Content Analysis",
        "Geographic Insights",
        "Content Explorer",
        "Business Insights",
        "About"
    ]
)
def test_navigation(app, page):

    app.sidebar.radio[0].set_value(page).run()

    assert len(app.exception) == 0


def test_empty_filter_results(app):

    app.sidebar.multiselect(
        key="filter_types"
    ).set_value([]).run()

    assert len(app.exception) == 0

    assert any(
        "No titles match" in warning.value
        for warning in app.warning
    )


def test_reset_filters(app):

    app.sidebar.multiselect(
        key="filter_types"
    ).set_value(["Movie"]).run()

    app.sidebar.button[0].click().run()

    assert set(
        app.sidebar.multiselect(
            key="filter_types"
        ).value
    ) == {"Movie", "TV Show"}

    assert len(app.exception) == 0


def test_explorer_search(app):

    app.sidebar.radio[0].set_value(
        "Content Explorer"
    ).run()

    app.text_input(
        key="explorer_search"
    ).set_value("Kota Factory").run()

    assert len(app.exception) == 0


def test_explorer_no_results(app):

    app.sidebar.radio[0].set_value(
        "Content Explorer"
    ).run()

    app.text_input(
        key="explorer_search"
    ).set_value("zzzz_no_matching_title_zzzz").run()

    assert len(app.exception) == 0

    assert any(
        "No titles match" in message.value
        for message in app.info
    )
