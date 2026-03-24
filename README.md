# Attendance Management System

Attendance Management System is a Flask web application for managing daily attendance, users, sections, courses, leave requests, and reports with role-based dashboards for Admin, Faculty, and Student users.

## Key Features

- Secure authentication for Admin, Faculty, and Student roles
- Role-based dashboards and access control
- Section and course management
- Attendance marking and attendance views
- Leave request submission and review flow
- Basic attendance reporting and export utilities
- Responsive interface with theme support

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- Flask-Migrate
- SQLite
- HTML, CSS, JavaScript


## Quick Start With uv (Recommended)

1. Clone the repository

   git clone https://github.com/manish-12ys/Attendance-Management-System.git
   cd Attendance-Management-System-main

2. Install uv

   Linux or macOS:
   curl -LsSf https://astral.sh/uv/install.sh | sh

   Verify:
   uv --version

3. Sync dependencies

   uv sync

4. Run the app

   uv run app.py

5. Open in browser

   http://127.0.0.1:5000


## pip Fallback

If you prefer virtualenv plus pip:

1. Create and activate a venv

   python3 -m venv .venv
   source .venv/bin/activate

2. Install dependencies

   pip install -r requirements.txt

3. Run app

   python app.py

## Default Admin Account

- Email: admin@example.com
- Password: admin123

Change the default admin password immediately after first login.

## Notes

- Local runtime files and cache files are ignored via .gitignore.
- The local SQLite database is expected under instance/ during runtime.
