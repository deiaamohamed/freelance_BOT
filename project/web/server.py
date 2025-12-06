from flask import Flask, render_template, jsonify
from flask_cors import CORS
import sqlite3
import os
from config import DB_PATH

app = Flask(__name__)
CORS(app)

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/jobs')
def get_jobs():
    conn = get_db_connection()
    jobs = conn.execute('SELECT * FROM jobs ORDER BY sent_at DESC LIMIT 50').fetchall()
    conn.close()
    
    # Convert Row objects to dict
    jobs_list = [dict(job) for job in jobs]
    return jsonify(jobs_list)

def run_server():
    app.run(host='0.0.0.0', port=5000)
