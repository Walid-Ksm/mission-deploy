from app import create_app


def test_home():
    app = create_app({"TEAM_NAME": "Orbit"})
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Orbit" in response.data
    assert b"Launch locked" in response.data


def test_health():
    app = create_app({"TEAM_NAME": "Orbit"})
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}
