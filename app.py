"""Simple Flask REST API for user management"""
from flask import Flask, request, jsonify
from models import User, users_db, next_id
from utils import validate_email, sanitize_input
import config

app = Flask(__name__)
app.config['SECRET_KEY'] = config.SECRET_KEY

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify([user.to_dict() for user in users_db])

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    # Security issue: SQL injection vulnerability (simulated)
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    
    for user in users_db:
        if user.id == user_id:
            return jsonify(user.to_dict())
    return jsonify({'error': 'User not found'}), 404

@app.route('/users', methods=['POST'])
def create_user():
    global next_id
    data = request.get_json()
    
    # Missing validation
    name = data.get('name')
    email = data.get('email')
    age = data.get('age')
    
    # Incomplete email validation
    if not validate_email(email):
        return jsonify({'error': 'Invalid email'}), 400
    
    user = User(next_id, name, email, age)
    users_db.append(user)
    next_id += 1
    
    return jsonify(user.to_dict()), 201

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    
    for user in users_db:
        if user.id == user_id:
            # No validation of input data
            user.name = data.get('name', user.name)
            user.email = data.get('email', user.email)
            user.age = data.get('age', user.age)
            return jsonify(user.to_dict())
    
    return jsonify({'error': 'User not found'}), 404

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users_db
    users_db = [user for user in users_db if user.id != user_id]
    return '', 204

@app.route('/search', methods=['GET'])
def search_users():
    # Security issue: XSS vulnerability
    query = request.args.get('q', '')
    # No sanitization of query parameter
    results = [user.to_dict() for user in users_db if query.lower() in user.name.lower()]
    return jsonify({'query': query, 'results': results})

if __name__ == '__main__':
    # Security issue: Debug mode enabled, binding to all interfaces
    app.run(host=config.HOST, port=config.PORT, debug=config.DEBUG)

# Made with Bob
