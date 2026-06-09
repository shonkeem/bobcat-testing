# TaskMaster API

A simple REST API for task management built with Flask. This is a test repository designed to evaluate various PR-agent tools (Qodo, Aikido Security, CodeRabbit, etc.).

## Purpose

This repository contains intentional code quality, security, and documentation issues to help test and compare different PR-agent tools. It includes:
- Base implementation with various issues
- Multiple pull requests showcasing different scenarios
- Evaluation criteria for comparing tools

## Setup

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd taskmaster-api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python src/app.py
```

## API Endpoints

- `GET /tasks` - List all tasks
- `POST /tasks` - Create a new task
- `GET /tasks/<id>` - Get a specific task
- `PUT /tasks/<id>` - Update a task
- `DELETE /tasks/<id>` - Delete a task
- `GET /tasks/search?q=<query>` - Search tasks

## Testing

```bash
pytest tests/
```

## Project Structure

```
taskmaster-api/
├── src/
│   ├── app.py          # Main Flask application
│   ├── models.py       # Data models
│   ├── database.py     # Database operations
│   └── utils.py        # Helper functions
├── tests/
│   └── test_app.py     # Unit tests
└── docs/
    └── API.md          # API documentation
```

## Testing PR-Agent Tools

This repository is designed to test PR-agent tools. See the open pull requests for various scenarios:

1. **PR #1: Add User Authentication** - Tests security, code quality, and documentation detection
2. **PR #2: Fix Security Vulnerabilities** - Tests security scanning and incomplete fix detection
3. **PR #3: Refactor Database Layer** - Tests refactoring analysis and architectural suggestions

## Evaluation Criteria

When testing PR-agent tools on this repository, evaluate:
- Security vulnerability detection
- Code quality issue identification
- Documentation gap detection
- Test coverage suggestions
- Performance issue detection
- Breaking change identification
- Suggestion quality and actionability

## License

MIT License - This is a test repository for educational purposes.