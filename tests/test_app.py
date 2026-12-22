from app import create_app


def test_root_redirects_to_game():
    response = create_app().test_client().get("/")

    assert response.status_code == 302
    assert response.headers["Location"] == "/fp-game/"
