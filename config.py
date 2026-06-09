"""Application configuration"""

# Database configuration (intentionally insecure for testing)
DATABASE_URL = "sqlite:///users.db"
SECRET_KEY = "hardcoded-secret-key-12345"  # Security issue: hardcoded secret
API_KEY = "sk_test_1234567890abcdef"  # Security issue: hardcoded API key

# Application settings
DEBUG = True
HOST = "0.0.0.0"
PORT = 5000

# Session configuration
SESSION_TIMEOUT = 3600
MAX_LOGIN_ATTEMPTS = 5

# Made with Bob
