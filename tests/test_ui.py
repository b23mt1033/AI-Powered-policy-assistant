from pathlib import Path

import config


def test_config():

    assert config.TOP_K > 0
    assert config.MODEL_NAME != ""
    assert config.EMBEDDING_MODEL != ""


def test_similarity_threshold():

    assert 0 <= config.SIMILARITY_THRESHOLD <= 1


def test_auth_configuration():

    assert isinstance(
        config.AUTH_ENABLED,
        bool
    )


def test_application_file():

    root = Path(__file__).resolve().parents[1]

    assert (root / "app.py").is_file()


def test_streamlit_application(monkeypatch):

    import auth

    from streamlit.testing.v1 import AppTest

    monkeypatch.setattr(
        auth,
        "AUTH_ENABLED",
        False
    )

    root = Path(__file__).resolve().parents[1]

    app = AppTest.from_file(
        str(root / "app.py"),
        default_timeout=30
    )

    app.run()

    assert len(app.exception) == 0
