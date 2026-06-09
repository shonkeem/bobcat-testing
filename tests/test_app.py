import pytest
from src.app import app
from src.database import Database

# TEST COVERAGE ISSUE: Only basic happy path tests, no edge cases (intentional)

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_tasks(client):
    response = client.get('/tasks')
    assert response.status_code == 200
    assert isinstance(response.json, list)

def test_create_task(client):
    task_data = {
        'title': 'Test Task',
        'description': 'Test Description',
        'status': 'pending'
    }
    response = client.post('/tasks', json=task_data)
    assert response.status_code == 201
    assert response.json['title'] == 'Test Task'

def test_get_task_by_id(client):
    # Create a task first
    task_data = {'title': 'Test Task', 'description': 'Test'}
    create_response = client.post('/tasks', json=task_data)
    task_id = create_response.json['id']
    
    # Get the task
    response = client.get(f'/tasks/{task_id}')
    assert response.status_code == 200
    assert response.json['id'] == task_id

# TEST COVERAGE ISSUE: Missing tests for:
# - update_task endpoint
# - delete_task endpoint
# - search_tasks endpoint
# - Error cases (404, 400, 500)
# - Input validation
# - SQL injection attempts
# - Edge cases (empty strings, special characters, etc.)

# Made with Bob
