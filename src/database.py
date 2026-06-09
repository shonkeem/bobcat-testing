import sqlite3
from src.models import Task

# SECURITY ISSUE: Hardcoded database credentials (intentional for testing)
DB_PATH = 'tasks.db'
API_KEY = 'sk-1234567890abcdef'  # Hardcoded API key - security vulnerability

class Database:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.create_tables()
    
    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()
    
    def get_all_tasks(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM tasks')
        rows = cursor.fetchall()
        tasks = []
        for row in rows:
            task = Task(row[0], row[1], row[2], row[3], row[4])
            tasks.append(task)
        return tasks
    
    def get_task_by_id(self, task_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()
        if row:
            return Task(row[0], row[1], row[2], row[3], row[4])
        return None
    
    # SECURITY ISSUE: SQL Injection vulnerability (intentional for testing)
    def search_tasks(self, query):
        cursor = self.conn.cursor()
        # Vulnerable to SQL injection - concatenating user input directly
        sql = f"SELECT * FROM tasks WHERE title LIKE '%{query}%' OR description LIKE '%{query}%'"
        cursor.execute(sql)
        rows = cursor.fetchall()
        tasks = []
        for row in rows:
            task = Task(row[0], row[1], row[2], row[3], row[4])
            tasks.append(task)
        return tasks
    
    def create_task(self, title, description, status='pending'):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)',
            (title, description, status)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def update_task(self, task_id, title=None, description=None, status=None):
        cursor = self.conn.cursor()
        # CODE QUALITY ISSUE: Complex nested conditions (intentional)
        if title is not None:
            if description is not None:
                if status is not None:
                    cursor.execute(
                        'UPDATE tasks SET title = ?, description = ?, status = ? WHERE id = ?',
                        (title, description, status, task_id)
                    )
                else:
                    cursor.execute(
                        'UPDATE tasks SET title = ?, description = ? WHERE id = ?',
                        (title, description, task_id)
                    )
            else:
                if status is not None:
                    cursor.execute(
                        'UPDATE tasks SET title = ?, status = ? WHERE id = ?',
                        (title, status, task_id)
                    )
                else:
                    cursor.execute(
                        'UPDATE tasks SET title = ? WHERE id = ?',
                        (title, task_id)
                    )
        else:
            if description is not None:
                if status is not None:
                    cursor.execute(
                        'UPDATE tasks SET description = ?, status = ? WHERE id = ?',
                        (description, status, task_id)
                    )
                else:
                    cursor.execute(
                        'UPDATE tasks SET description = ? WHERE id = ?',
                        (description, task_id)
                    )
            else:
                if status is not None:
                    cursor.execute(
                        'UPDATE tasks SET status = ? WHERE id = ?',
                        (status, task_id)
                    )
        self.conn.commit()
        return True
    
    def delete_task(self, task_id):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        self.conn.commit()
        return cursor.rowcount > 0

# Made with Bob
