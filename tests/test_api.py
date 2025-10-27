from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_summarize():
    response = client.post("/summarize", json={"commits": ["Fix bug in login", "Improve UI styling"]})
    assert response.status_code == 200
    assert "summary" in response.json()
