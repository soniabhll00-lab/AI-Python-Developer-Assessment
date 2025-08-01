from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_upload_and_correct(monkeypatch):
    def fake_chat(*args, **kwargs):
        class C: choices = [type("X",(object,),{"message":type("M",(object,),{"content": '{"violations": [{"sentence":"Bad grammar","issue":"grammar","suggestion":"Better"}]}'})})]
        return C()
    monkeypatch.setattr('openai.ChatCompletion.create', fake_chat)

    response = client.post("/upload", files={"file":("test.docx", b"Bad grammar", "application/pdf")}, data={"guidelines":"Use good grammar"})
    assert response.status_code == 200
    viol = response.json()['violations'][0]
    assert viol['issue'] == "grammar"
