from fastapi.testclient import TestClient
from main import app
import io

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Rohin! Your API is alive."}


def test_upload_valid_csv():
    file_content = b"name,age\nRohin,25"
    response = client.post(
        "/upload",
        files={"file": ("test.csv", io.BytesIO(file_content), "text/csv")}
    )
    assert response.status_code == 200
    assert response.json()["filename"] == "test.csv"
    assert response.json()["status"] == "uploaded successfully"
    assert "upload_id" in response.json()
    assert response.json()["size_bytes"] == len(file_content)


def test_upload_invalid_extension():
    file_content = b"not a real file"
    response = client.post(
        "/upload",
        files={"file": ("test.exe", io.BytesIO(file_content), "application/octet-stream")}
    )
    assert response.status_code == 400
