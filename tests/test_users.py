import os
os.environ["DATABASE_URL"] = "sqlite:///./test_users.db"
from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine

Base.metadata.create_all(bind=engine)
client = TestClient(app)

def test_user_crud():
    payload = {
        "first_name": "Pranjali",
        "last_name": "Student",
        "email": "pranjali.student@example.com",
        "phone": "9876543210"
    }
    created = client.post("/users/", json=payload)
    assert created.status_code == 201
    user_id = created.json()["id"]
    assert client.get(f"/users/{user_id}").status_code == 200
    updated = client.put(f"/users/{user_id}", json={"phone": "9123456780"})
    assert updated.status_code == 200
    assert updated.json()["phone"] == "9123456780"
    assert client.delete(f"/users/{user_id}").status_code == 200
    assert client.get(f"/users/{user_id}").status_code == 404
