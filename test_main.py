from fastapi.testclient import TestClient
from main import app, tasks

client = TestClient(app)


def setup_function():
    tasks.clear()
    # Reset next_id in main module
    import main
    main.next_id = 1


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Student Task API is running"


def test_create_task():
    response = client.post(
        "/tasks",
        json={
            "title": "Finish competency assignment",
            "description": "Write summary and include screenshots"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Finish competency assignment"
    assert data["completed"] is False
    assert data["id"] == 1


def test_get_tasks():
    client.post(
        "/tasks",
        json={"title": "Task 1", "description": "First task"}
    )
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Task 1"


def test_get_task_by_id():
    client.post(
        "/tasks",
        json={"title": "Task 1", "description": "First task"}
    )
    response = client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_complete_task():
    client.post(
        "/tasks",
        json={"title": "Task 1", "description": "First task"}
    )
    response = client.put("/tasks/1/complete")
    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_task_not_found():
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"