from pomodoro_app import create_app


def test_get_root_returns_html():
    app = create_app({"TESTING": True})
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Pomodoro Timer" in response.data


def test_get_settings_returns_default_values():
    app = create_app({"TESTING": True})
    client = app.test_client()

    response = client.get("/api/settings")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["work_sec"] == 1500
    assert payload["short_break_sec"] == 300
