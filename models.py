"""Data models for the application"""

class User:
    def __init__(self, id, name, email, age=None):
        self.id = id
        self.name = name
        self.email = email
        self.age = age
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'age': self.age
        }

# In-memory storage
users_db = []
next_id = 1

# Made with Bob
