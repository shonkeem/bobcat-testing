# TaskMaster API Documentation

## Overview
REST API for managing tasks.

## Base URL
```
http://localhost:5000
```

## Endpoints

### Get All Tasks
```
GET /tasks
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Task title",
    "description": "Task description",
    "status": "pending",
    "created_at": "2024-01-01T12:00:00"
  }
]
```

### Get Task by ID
```
GET /tasks/<id>
```

### Create Task
```
POST /tasks
```

**Request Body:**
```json
{
  "title": "Task title",
  "description": "Task description",
  "status": "pending"
}
```

### Update Task
```
PUT /tasks/<id>
```

### Delete Task
```
DELETE /tasks/<id>
```

### Search Tasks
```
GET /tasks/search?q=<query>
```

### Get Statistics
```
GET /tasks/stats
```

## Status Values
- `pending`
- `in_progress`
- `completed`
- `cancelled`

<!-- DOCUMENTATION ISSUE: Missing error codes, authentication details, rate limits, examples -->