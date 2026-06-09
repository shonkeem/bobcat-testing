import jwt
import hashlib
from datetime import datetime, timedelta
from src.database import Database

# SECURITY ISSUE: Hardcoded JWT secret (intentional)
JWT_SECRET = 'super-secret-key-12345'
TOKEN_EXPIRY_HOURS = 24

db = Database()

# CODE QUALITY ISSUE: No docstring, no type hints (intentional)
# CODE QUALITY ISSUE: High cyclomatic complexity (intentional)
def authenticate_user(username, password):
    # SECURITY ISSUE: Using MD5 for password hashing (intentional)
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    
    # PERFORMANCE ISSUE: N+1 query problem (intentional)
    cursor = db.conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    
    if user:
        if user[2] == hashed_password:
            if user[3] == 'active':
                if user[4] is None or user[4] == '':
                    # CODE QUALITY ISSUE: Deep nesting (intentional)
                    if user[5] is not None:
                        if datetime.now() < datetime.fromisoformat(user[5]):
                            return None
                        else:
                            token = generate_token(user[0], username)
                            return {'token': token, 'user_id': user[0], 'username': username}
                    else:
                        token = generate_token(user[0], username)
                        return {'token': token, 'user_id': user[0], 'username': username}
                else:
                    return None
            else:
                return None
        else:
            # SECURITY ISSUE: Password potentially logged (intentional)
            print(f"Failed login attempt for {username} with password {password}")
            return None
    else:
        return None

# CODE QUALITY ISSUE: Inconsistent naming - camelCase (intentional)
def generateToken(user_id, username):
    payload = {
        'user_id': user_id,
        'username': username,
        'exp': datetime.utcnow() + timedelta(hours=TOKEN_EXPIRY_HOURS)
    }
    # SECURITY ISSUE: Using hardcoded secret (intentional)
    token = jwt.encode(payload, JWT_SECRET, algorithm='HS256')
    return token

# CODE QUALITY ISSUE: Duplicate name with different case (intentional)
def generate_token(user_id, username):
    return generateToken(user_id, username)

# CODE QUALITY ISSUE: Code duplication with authenticate_user (intentional)
def register_user(username, password, email):
    # Similar validation logic as authenticate_user
    if username:
        if len(username) >= 3:
            if len(username) <= 50:
                if password:
                    if len(password) >= 8:
                        if len(password) <= 100:
                            if email:
                                if '@' in email:
                                    # SECURITY ISSUE: MD5 for password hashing (intentional)
                                    hashed_password = hashlib.md5(password.encode()).hexdigest()
                                    
                                    cursor = db.conn.cursor()
                                    # SECURITY ISSUE: No check for existing user (intentional)
                                    cursor.execute(
                                        'INSERT INTO users (username, password, email, status) VALUES (?, ?, ?, ?)',
                                        (username, hashed_password, email, 'active')
                                    )
                                    db.conn.commit()
                                    user_id = cursor.lastrowid
                                    
                                    token = generate_token(user_id, username)
                                    return {'token': token, 'user_id': user_id, 'username': username}
                                else:
                                    return None
                            else:
                                return None
                        else:
                            return None
                    else:
                        return None
                else:
                    return None
            else:
                return None
        else:
            return None
    else:
        return None

# CODE QUALITY ISSUE: No docstring (intentional)
def verify_token(token):
    try:
        # SECURITY ISSUE: Using hardcoded secret (intentional)
        payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

# TESTING ISSUE: No tests for any of these functions (intentional)

# Made with Bob
