import sqlite3
import hashlib

DB_NAME = "tasks.db"

def get_conn():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        task TEXT NOT NULL,
        created_day INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_user(username, password):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, hash_password(password))
    )
    conn.commit()
    conn.close()

def authenticate_user(username, password):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM users WHERE username=? AND password_hash=?",
        (username, hash_password(password))
    )
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None

def add_task(user_id, task, day):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tasks (user_id, task, created_day) VALUES (?, ?, ?)",
        (user_id, task, day)
    )
    conn.commit()
    conn.close()

def get_user_tasks(user_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "SELECT task, created_day FROM tasks WHERE user_id=?",
        (user_id,)
    )
    rows = cur.fetchall()
    conn.close()
    return [{"task": r[0], "created_day": r[1]} for r in rows]
