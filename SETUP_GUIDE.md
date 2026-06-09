# Setup Guide for PR-Agent Testing

This guide will help you set up the repository and create the pull requests for testing PR-agent tools.

## Prerequisites

- Git installed
- GitHub account
- Python 3.8+ (optional, for local testing)

## Step 1: Initialize Git Repository

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: TaskMaster API base implementation"
```

## Step 2: Create GitHub Repository

1. Go to GitHub and create a new repository named `taskmaster-api`
2. Don't initialize with README (we already have one)
3. Copy the repository URL

```bash
# Add remote
git remote add origin <your-github-repo-url>

# Push to main branch
git branch -M main
git push -u origin main
```

## Step 3: Create PR #1 - Authentication Feature

### Create the branch and add changes

```bash
# Create and checkout feature branch
git checkout -b feature/auth

# The auth.py file is already created, now update database.py to add users table
```

Add this method to `src/database.py` after the `create_tables` method:

```python
def create_users_table(self):
    cursor = self.conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            banned_until TIMESTAMP
        )
    ''')
    self.conn.commit()
```

And call it in the `__init__` method:

```python
def __init__(self):
    self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    self.create_tables()
    self.create_users_table()  # Add this line
```

### Update app.py to add auth endpoints

Add these imports at the top of `src/app.py`:

```python
from src.auth import authenticate_user, register_user, verify_token
```

Add these endpoints before the `if __name__ == '__main__':` line:

```python
@app.route('/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    email = data.get('email')
    
    result = register_user(username, password, email)
    if result:
        return jsonify(result), 201
    return jsonify({'error': 'Registration failed'}), 400

@app.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    result = authenticate_user(username, password)
    if result:
        return jsonify(result), 200
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/auth/verify', methods=['POST'])
def verify():
    data = request.get_json()
    token = data.get('token')
    
    payload = verify_token(token)
    if payload:
        return jsonify({'valid': True, 'user_id': payload['user_id']}), 200
    return jsonify({'valid': False}), 401
```

### Update API documentation

Add to `docs/API.md`:

```markdown
## Authentication Endpoints

### Register User
```
POST /auth/register
```

**Request Body:**
```json
{
  "username": "john_doe",
  "password": "password123",
  "email": "john@example.com"
}
```

### Login
```
POST /auth/login
```

**Request Body:**
```json
{
  "username": "john_doe",
  "password": "password123"
}
```

**Response:**
```json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user_id": 1,
  "username": "john_doe"
}
```

### Verify Token
```
POST /auth/verify
```
```

### Commit and push

```bash
git add .
git commit -m "Add user authentication with login and registration

- Add JWT-based authentication
- Implement user registration endpoint
- Implement login endpoint
- Add token verification
- Update API documentation"

git push origin feature/auth
```

### Create Pull Request

1. Go to your GitHub repository
2. Click "Compare & pull request" for the `feature/auth` branch
3. Title: "Add User Authentication Feature"
4. Description:
```
## Changes
- Added user authentication system with JWT tokens
- Implemented registration and login endpoints
- Added token verification endpoint
- Updated API documentation

## Testing
- Manual testing completed
- Ready for review
```

5. Create the pull request
6. **Now enable your PR-agent tools and observe their analysis**

## Step 4: Create PR #2 - Security Fixes

```bash
# Go back to main and create new branch
git checkout main
git checkout -b fix/security
```

### Create config.py for environment variables

Create `src/config.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    JWT_SECRET = os.getenv('JWT_SECRET', 'default-secret-change-me')
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'tasks.db')
    API_KEY = os.getenv('API_KEY', '')
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
```

### Fix SQL injection in database.py (partially)

Update the `get_task_by_id` method in `src/database.py` to use parameterized queries (it already does, but add a comment):

```python
def get_task_by_id(self, task_id):
    cursor = self.conn.cursor()
    # FIXED: Using parameterized query to prevent SQL injection
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    row = cursor.fetchone()
    if row:
        return Task(row[0], row[1], row[2], row[3], row[4])
    return None
```

But LEAVE the `search_tasks` method vulnerable (incomplete fix).

### Add file upload with command injection (new vulnerability)

Add to `src/app.py`:

```python
import os

@app.route('/tasks/<int:task_id>/attachment', methods=['POST'])
def upload_attachment(task_id):
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    filename = file.filename
    
    # SECURITY ISSUE: Command injection vulnerability (intentional)
    os.system(f'mkdir -p uploads/{task_id}')
    file.save(f'uploads/{task_id}/{filename}')
    
    return jsonify({'message': 'File uploaded successfully'}), 200
```

### Update requirements.txt

```txt
Flask==2.3.0
SQLAlchemy==2.0.0
PyJWT==2.8.0
requests==2.31.0
python-dotenv==1.0.0
pytest==7.4.0
pytest-cov==3.0.0
```

### Remove a test (intentional bad practice)

In `tests/test_app.py`, comment out or remove the `test_get_task_by_id` test.

### Commit and push

```bash
git add .
git commit -m "Fix security vulnerabilities and update dependencies

- Fix SQL injection in get_task_by_id
- Move secrets to environment variables
- Update dependencies to latest versions
- Add file upload functionality"

git push origin fix/security
```

### Create Pull Request

Create PR with title "Fix Security Vulnerabilities & Update Dependencies"

## Step 5: Create PR #3 - Database Refactoring

```bash
git checkout main
git checkout -b refactor/database
```

### Create database manager

Create `src/db_manager.py`:

```python
import sqlite3
from contextlib import contextmanager

class DatabaseManager:
    def __init__(self, db_path):
        self.db_path = db_path
        self.pool = []
    
    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        try:
            yield conn
        finally:
            conn.close()
    
    def execute_with_retry(self, query, params=None, max_retries=3):
        # CODE QUALITY ISSUE: Duplicated retry logic (intentional)
        for attempt in range(max_retries):
            try:
                with self.get_connection() as conn:
                    cursor = conn.cursor()
                    if params:
                        cursor.execute(query, params)
                    else:
                        cursor.execute(query)
                    conn.commit()
                    return cursor
            except sqlite3.OperationalError:
                if attempt == max_retries - 1:
                    raise
                continue
```

### Create cache with memory leak

Create `src/cache.py`:

```python
from datetime import datetime

class TaskCache:
    def __init__(self):
        # PERFORMANCE ISSUE: Unbounded cache (memory leak - intentional)
        self.cache = {}
    
    def get(self, key):
        if key in self.cache:
            return self.cache[key]['data']
        return None
    
    def set(self, key, value):
        # ISSUE: No expiration, cache grows forever (intentional)
        self.cache[key] = {
            'data': value,
            'timestamp': datetime.now()
        }
    
    def clear(self):
        self.cache = {}
```

### Update database.py to use manager

Refactor `src/database.py` to use the new manager (add complexity).

### Update tests with over-mocking

In `tests/test_app.py`, add mocks that test implementation details rather than behavior.

### Commit and push

```bash
git add .
git commit -m "Refactor database layer for better architecture

- Add database connection manager
- Implement connection pooling
- Add caching layer for performance
- Add retry logic for transient failures
- Update tests to use new architecture"

git push origin refactor/database
```

### Create Pull Request

Create PR with title "Refactor Database Layer"

## Step 6: Test PR-Agent Tools

For each PR:

1. **Enable Tool #1** (e.g., Qodo)
   - Wait for analysis
   - Document findings in a spreadsheet
   - Take screenshots

2. **Enable Tool #2** (e.g., Aikido Security)
   - Wait for analysis
   - Document findings
   - Compare with Tool #1

3. **Enable Tool #3** (e.g., CodeRabbit)
   - Wait for analysis
   - Document findings
   - Compare with previous tools

## Step 7: Compare and Evaluate

Use the evaluation matrix in `PR_SCENARIOS.md` to compare:
- Detection accuracy
- False positive rate
- Suggestion quality
- Documentation quality
- Overall usefulness

## Tips

- Test one tool at a time to avoid confusion
- Document first impressions during setup
- Note any integration issues or bugs
- Compare side-by-side for fair evaluation
- Consider cost and usage limits

## Troubleshooting

**Issue**: PR-agent tool not triggering
- Check repository settings
- Verify tool is properly installed
- Check branch protection rules

**Issue**: Too many or too few issues detected
- This is expected! Document it for comparison
- Some tools are more aggressive than others

**Issue**: Conflicting suggestions from different tools
- Document the differences
- This helps you understand each tool's philosophy

Good luck with your evaluation!