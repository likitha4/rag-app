from fastapi.testclient import TestClient
from api import app


client= TestClient(app)


def test_health():
    assert client.get("/health").json()== {"status":"ok"}

def test_empty_question_returns_422():
    assert client.post("/answers",json={"question":""}).status_code==422


def test_out_of_scope_is_refused():
    r=client.post("/answers",json={"question":"how do I center a div"})
    assert r.status_code==200
    assert r.json()["refused"] is True