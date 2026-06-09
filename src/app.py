from flask import Flask, request, jsonify
from src.database import Database
from src.utils import validate_task_data, sanitize_input, calculate_task_statistics

app = Flask(__name__)
db = Database()

# DOCUMENTATION ISSUE: Missing docstrings (intentional)
@app.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = db.get_all_tasks()
    return jsonify([task.to_dict() for task in tasks])

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = db.get_task_by_id(task_id)
    if task:
        return jsonify(task.to_dict())
    return jsonify({'error': 'Task not found'}), 404

# DOCUMENTATION ISSUE: No input validation documentation
@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    
    # Validate input
    errors = validate_task_data(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    # Sanitize input
    title = sanitize_input(data['title'])
    description = sanitize_input(data.get('description', ''))
    status = data.get('status', 'pending')
    
    task_id = db.create_task(title, description, status)
    task = db.get_task_by_id(task_id)
    
    return jsonify(task.to_dict()), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.get_json()
    
    # Check if task exists
    task = db.get_task_by_id(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    # Validate input
    errors = validate_task_data(data)
    if errors:
        return jsonify({'errors': errors}), 400
    
    # Update task
    title = sanitize_input(data.get('title')) if 'title' in data else None
    description = sanitize_input(data.get('description')) if 'description' in data else None
    status = data.get('status')
    
    db.update_task(task_id, title, description, status)
    updated_task = db.get_task_by_id(task_id)
    
    return jsonify(updated_task.to_dict())

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    success = db.delete_task(task_id)
    if success:
        return jsonify({'message': 'Task deleted successfully'})
    return jsonify({'error': 'Task not found'}), 404

# SECURITY ISSUE: No input sanitization on search query (intentional)
@app.route('/tasks/search', methods=['GET'])
def search_tasks():
    query = request.args.get('q', '')
    tasks = db.search_tasks(query)
    return jsonify([task.to_dict() for task in tasks])

# Additional endpoint for statistics
@app.route('/tasks/stats', methods=['GET'])
def get_statistics():
    tasks = db.get_all_tasks()
    stats = calculate_task_statistics(tasks)
    return jsonify(stats)

# ERROR HANDLING ISSUE: Generic error handler without logging (intentional)
@app.errorhandler(Exception)
def handle_error(error):
    return jsonify({'error': 'An error occurred'}), 500

if __name__ == '__main__':
    # SECURITY ISSUE: Debug mode enabled in production code (intentional)
    app.run(debug=True, host='0.0.0.0', port=5000)

# Made with Bob
