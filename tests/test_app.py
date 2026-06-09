"""Basic tests for the Flask application"""
import sys
sys.path.insert(0, '..')

from app import app
from models import users_db, User

def test_get_users():
    """Test getting all users"""
    client = app.test_client()
    response = client.get('/users')
    assert response.status_code == 200

def test_create_user():
    """Test creating a new user"""
    client = app.test_client()
    response = client.post('/users', json={
        'name': 'John Doe',
        'email': 'john@example.com',
        'age': 30
    })
    assert response.status_code == 201

# Missing tests for:
# - Update user
# - Delete user
# - Get user by ID
# - Search functionality
# - Error cases
# - Edge cases

# Made with Bob
