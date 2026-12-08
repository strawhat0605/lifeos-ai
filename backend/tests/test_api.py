import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from app.main import app, _tasks

client = TestClient(app)

def setup_function():
    _tasks.clear()

def test_health():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'

def test_create_and_list_task():
    created = client.post('/api/v1/tasks', json={'title':'Pay electricity bill','priority':'high'})
    assert created.status_code == 201
    assert created.json()['title'] == 'Pay electricity bill'
    assert len(client.get('/api/v1/tasks').json()) == 1

def test_reject_blank_title():
    assert client.post('/api/v1/tasks', json={'title':'   '}).status_code == 422

def test_update_completion():
    task = client.post('/api/v1/tasks', json={'title':'Book appointment'}).json()
    updated = client.patch(f"/api/v1/tasks/{task['id']}", json={'completed':True})
    assert updated.status_code == 200
    assert updated.json()['completed'] is True

def test_missing_task_returns_404():
    assert client.patch('/api/v1/tasks/not-real', json={'completed':True}).status_code == 404

def test_delete_task():
    task = client.post('/api/v1/tasks', json={'title':'Delete me'}).json()
    assert client.delete(f"/api/v1/tasks/{task['id']}").status_code == 204
    assert client.get('/api/v1/tasks').json() == []

def test_currency_preference_shape():
    response = client.put('/api/v1/preferences/currency', json={'currency':'INR','locale':'en-IN'})
    assert response.status_code == 200
    assert response.json()['currency'] == 'INR'
