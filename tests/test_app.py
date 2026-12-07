from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_hola_mundo():
    resp = client().get("/")
    assert resp.status_code == 200
    assert "Hola Mundo" in resp.get_data(as_text=True)


def test_health():
    resp = client().get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}
