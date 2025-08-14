Job Application Tracker

A simple "web application" built with "Flask (Python)", HTML, CSS, and SQLite to help users "track their job applications".  
It allows you to store details like "Company Name", "Role", and "Application Status", along with other preparation tools like a "Preparation Checklist" and "Interview Schedule".

---

 Features
- "Job Tracker" – Add and view job applications with their status.
- "Preparation Checklist" – Track important steps before applying for jobs.
- "Schedule Manager" – Save interview schedules (optional feature).
- "User-friendly UI" – Clean and modern design with custom CSS and background images.
- "Database Support" – Stores all data using SQLite.

---

 Project Structure

 Job-Tracker/
│
├── static/ # Static assets (CSS, images, etc.)
│ ├── styles.css
│ └── backgrounds/ # Background images for pages
│
├── templates/ # HTML templates
│ ├── index.html # Home page
│ ├── job_tracker.html # Job tracker page
│ ├── checklist.html # Preparation checklist page
│ ├── schedule.html # Interview schedule page (if implemented)
│
├── app.py # Main Flask backend
├── jobs.db # SQLite database file (auto-created)
├── requirements.txt # Python dependencies
└── README.md # Project documentation

---

Installation & Setup

1.Clone the Repository

git clone https://github.com/your-username/job-tracker.git
cd job-tracker

2.Install Dependencies
Make sure you have Python 3.x installed, then run:

pip install -r requirements.txt

3.Run the Application

python app.py

The app will start on:
http://127.0.0.1:5000/

---

Requirements

Python 3.x

Flask

SQLite (bundled with Python)

---

Install Flask with:

pip install flask

---

How It Works

Add Job Application – Enter company name, role, and select status.

View Applications – See all tracked jobs on the same page.

Checklist – Keep track of preparation tasks like updating resume, completing skill courses, etc.


