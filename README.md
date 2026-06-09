# PR-Agent Testing Repository

A simple Python Flask application designed to test and evaluate PR-agent tools like Qodo, Aikido Security, and Code Rabbit.

## Purpose

This repository contains intentional code quality issues, security vulnerabilities, and architectural patterns to comprehensively test PR-agent capabilities across multiple dimensions:

- **Code Quality Analysis**: Complexity, maintainability, documentation
- **Security Detection**: Vulnerabilities, dependency issues, best practices
- **Test Coverage**: Missing tests, test quality suggestions
- **Breaking Changes**: API compatibility, migration guidance
- **Refactoring Suggestions**: Architectural improvements

## Application Overview

A basic REST API for user management with the following endpoints:

- `GET /users` - List all users
- `GET /users/<id>` - Get user by ID
- `POST /users` - Create new user
- `PUT /users/<id>` - Update user
- `DELETE /users/<id>` - Delete user

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py

# Run tests
python -m pytest tests/
```

## Testing PR-Agent Tools

This repository includes three strategic pull requests:

1. **PR #1**: Feature addition with code quality issues
2. **PR #2**: Security vulnerability fixes and dependency updates
3. **PR #3**: Refactoring with breaking changes and improved test coverage

Each PR is designed to test different aspects of PR-agent tools.

## Evaluation Criteria

When testing PR-agent tools, evaluate:

- ✅ Code quality suggestions (complexity, naming, duplication)
- ✅ Security vulnerability detection
- ✅ Test coverage analysis
- ✅ Documentation quality
- ✅ Breaking change identification
- ✅ False positive rate
- ✅ Response time and usability

## License

MIT License - This is a testing repository for educational purposes.