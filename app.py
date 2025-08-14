from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DB_FILE = 'job_tracker.db'

# --- Database Setup ---
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    company TEXT,
                    role TEXT,
                    status TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS checklist (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    item TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS schedule (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event TEXT,
                    date TEXT,
                    time TEXT
                )''')
    
    conn.commit()
    conn.close()

init_db()

# --- Home Page ---
@app.route('/')
def home():
    return render_template('index.html')

# --- Job Tracker Page ---
@app.route('/job_tracker', methods=['GET', 'POST'])
def job_tracker():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    if request.method == 'POST':
        company = request.form['company']
        role = request.form['role']
        status = request.form['status']
        c.execute("INSERT INTO jobs (company, role, status) VALUES (?, ?, ?)", (company, role, status))
        conn.commit()

    c.execute("SELECT company, role, status FROM jobs")
    jobs = c.fetchall()
    conn.close()
    return render_template('job_tracker.html', jobs=jobs)

# --- Preparation Checklist Page ---
@app.route('/prepare', methods=['GET', 'POST'])
def prepare():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    if request.method == 'POST':
        items = request.form.getlist('item')
        for item in items:
            c.execute("INSERT INTO checklist (item) VALUES (?)", (item,))
        conn.commit()

    c.execute("SELECT item FROM checklist")
    completed = c.fetchall()
    conn.close()
    return render_template('prepare.html', completed=completed)

# --- Schedule Planner Page ---
@app.route('/schedule', methods=['GET', 'POST'])
def schedule():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    if request.method == 'POST':
        event = request.form['event']
        date = request.form['date']
        time = request.form['time']
        c.execute("INSERT INTO schedule (event, date, time) VALUES (?, ?, ?)", (event, date, time))
        conn.commit()

    c.execute("SELECT event, date, time FROM schedule")
    schedule_items = c.fetchall()
    conn.close()
    return render_template('schedule.html', schedule=schedule_items)

@app.route("/view-schedule")
def view_schedule():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT event, date, time FROM schedule ORDER BY date, time")
    schedules = c.fetchall()
    conn.close()
    return render_template("view_schedule.html", schedules=schedules)

# --- Run App ---
if __name__ == '__main__':
    app.run(debug=True)
