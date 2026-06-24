from app import app

def test_app_exists():
    assert app is not None

def test_app_has_layout():
    assert app.layout is not None

def test_app_title():
    assert isinstance(app.title, str)