from web.app import app

def test_plus_one():
    client = app.test_client()
    response = client.get("/plus_one?x=2")
    assert response.json["result"] == 3

def test_plus_two():
    client = app.test_client()
    response = client.get("/plus_two?x=2")
    assert response.json["result"] == 4

def test_square():
    client = app.test_client()
    response = client.get("/square?x=3")
    assert response.json["result"] == 9
