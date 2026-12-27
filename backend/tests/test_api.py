from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "PhishAware API"
    }


def test_suspicious_url_endpoint():
    response = client.post(
        "/api/v1/analyze/url",
        json={"url": "http://192.168.1.10/account/verify"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["analysis_type"] == "url"
    assert data["status"] == "suspicious"
    assert len(data["findings"]) == 3
    assert len(data["recommendations"]) > 0


def test_normal_url_endpoint():
    response = client.post(
        "/api/v1/analyze/url",
        json={"url": "https://example.com/about"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["analysis_type"] == "url"
    assert data["status"] == "no_obvious_threat_detected"
    assert data["findings"] == []


def test_invalid_url_endpoint():
    response = client.post(
        "/api/v1/analyze/url",
        json={"url": "not-a-valid-url"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "unable_to_determine"
    assert data["findings"] == []


def test_empty_url_request():
    response = client.post(
        "/api/v1/analyze/url",
        json={"url": ""}
    )

    assert response.status_code == 422
def test_missing_url_field():
    response = client.post(
        "/api/v1/analyze/url",
        json={}
    )

    assert response.status_code == 422


def test_url_exceeding_maximum_length():
    response = client.post(
        "/api/v1/analyze/url",
        json={"url": "https://example.com/" + ("a" * 2048)}
    )

    assert response.status_code == 422