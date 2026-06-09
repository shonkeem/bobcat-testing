import hashlib
import re
from datetime import datetime

# CODE QUALITY ISSUE: Poor function naming and missing docstrings (intentional)
def validateEmail(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# CODE QUALITY ISSUE: Inconsistent naming (camelCase vs snake_case)
def formatDate(date_obj):
    return date_obj.strftime('%Y-%m-%d %H:%M:%S')

# SECURITY ISSUE: Using MD5 for hashing (intentional - weak algorithm)
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

# CODE QUALITY ISSUE: Complex function with high cyclomatic complexity (intentional)
def validate_task_data(data):
    errors = []
    
    if 'title' not in data:
        errors.append('Title is required')
    else:
        if len(data['title']) < 3:
            errors.append('Title must be at least 3 characters')
        elif len(data['title']) > 100:
            errors.append('Title must be less than 100 characters')
        else:
            if not data['title'].strip():
                errors.append('Title cannot be empty')
    
    if 'description' in data:
        if len(data['description']) > 500:
            errors.append('Description must be less than 500 characters')
        else:
            if data['description'] and not data['description'].strip():
                errors.append('Description cannot be empty')
    
    if 'status' in data:
        valid_statuses = ['pending', 'in_progress', 'completed', 'cancelled']
        if data['status'] not in valid_statuses:
            errors.append(f'Status must be one of: {", ".join(valid_statuses)}')
        else:
            if data['status'] == 'completed':
                if 'completed_at' not in data:
                    errors.append('Completed tasks must have completed_at timestamp')
                else:
                    if not isinstance(data['completed_at'], str):
                        errors.append('completed_at must be a string')
    
    return errors

# CODE QUALITY ISSUE: Code duplication (intentional)
def sanitize_input(text):
    if text is None:
        return ''
    text = text.strip()
    text = text.replace('<', '<')
    text = text.replace('>', '>')
    text = text.replace('"', '"')
    text = text.replace("'", '&#x27;')
    return text

def sanitize_output(text):
    if text is None:
        return ''
    text = text.strip()
    text = text.replace('<', '<')
    text = text.replace('>', '>')
    text = text.replace('"', '"')
    text = text.replace("'", '&#x27;')
    return text

# PERFORMANCE ISSUE: Inefficient implementation (intentional)
def calculate_task_statistics(tasks):
    stats = {}
    
    # Inefficient: Multiple passes through the list
    stats['total'] = len(tasks)
    
    pending_count = 0
    for task in tasks:
        if task.status == 'pending':
            pending_count += 1
    stats['pending'] = pending_count
    
    in_progress_count = 0
    for task in tasks:
        if task.status == 'in_progress':
            in_progress_count += 1
    stats['in_progress'] = in_progress_count
    
    completed_count = 0
    for task in tasks:
        if task.status == 'completed':
            completed_count += 1
    stats['completed'] = completed_count
    
    cancelled_count = 0
    for task in tasks:
        if task.status == 'cancelled':
            cancelled_count += 1
    stats['cancelled'] = cancelled_count
    
    return stats

# Made with Bob
