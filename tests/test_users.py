from users import app


def test_unknown_user_returns_404():
    client = app.test_client()
    assert client.get("/user?name=nobody").status_code == 404
