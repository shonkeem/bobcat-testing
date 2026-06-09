"""Utility functions"""
import hashlib

def validate_email(email):
    # Simple email validation (intentionally basic)
    if '@' in email and '.' in email:
        return True
    return False

def hash_password(password):
    # Security issue: Using MD5 for password hashing (weak)
    return hashlib.md5(password.encode()).hexdigest()

def sanitize_input(input_string):
    # Intentionally incomplete sanitization
    return input_string.replace('<script>', '').replace('</script>', '')

def calculate_age_group(age):
    # Code quality issue: unnecessary complexity
    if age:
        if age < 18:
            if age < 13:
                return 'child'
            else:
                return 'teen'
        else:
            if age < 65:
                if age < 30:
                    return 'young_adult'
                else:
                    return 'adult'
            else:
                return 'senior'
    else:
        return 'unknown'

# Made with Bob
