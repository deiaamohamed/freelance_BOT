import sqlite3
import datetime
import os
from config import DB_PATH

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website TEXT,
            job_id TEXT UNIQUE,
            title TEXT,
            url TEXT,
            sent_at TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def job_exists(job_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT 1 FROM jobs WHERE job_id = ?', (job_id,))
    exists = cursor.fetchone() is not None
    conn.close()
    return exists

def save_job(job_data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO jobs (website, job_id, title, url, sent_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            job_data['website'],
            job_data['id'],
            job_data['title'],
            job_data['url'],
            datetime.datetime.now()
        ))
        conn.commit()
    except sqlite3.IntegrityError:
        pass # Already exists
    finally:
        conn.close()
