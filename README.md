# DevTrack — Student Developer Hub 🚀

A Django-based personal student management platform designed to eliminate academic chaos.
DevTrack helps university students organize their subjects, track daily study tasks, and manage their coding progress — all in one place.

## Project Goal

As a CSE student, managing multiple courses, CTs, mid exams, lab tasks, and assignment deadlines can be overwhelming. DevTrack was built to solve this problem by providing a single dashboard where students can keep everything organized and stay on top of their academic responsibilities.

## Features

### ✅ Currently Working
- **User Authentication** — Register, Login, Logout with secure session management
- **Personal Dashboard** — View total subjects, pending tasks, and quick overview
- **Subject Management** — Add, view, and delete academic subjects (name, course code, credits)
- **Study Planner** — Create, edit, delete, and mark study tasks as complete with priority levels (Low / Medium / High)
- **User Data Isolation** — Each user sees only their own data (subjects, tasks)

### 🔮 Planned Features (Roadmap)
- **Topic Progress Tracker** — Track completion percentage of topics under each subject
- **Coding Practice Tracker** — Log solved problems from LeetCode, Codeforces, HackerRank
- **Project Portfolio Manager** — Showcase personal development projects with tech stack and GitHub links
- **Developer Profile** — Personal portfolio page with skills, university info, and social links
- **Dashboard Analytics** — Real-time progress charts and study hour tracking
- **Dark Mode** — Theme toggle for comfortable usage

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend language |
| Django 6.1.4 | Web framework |
| SQLite | Database (development) |
| Bootstrap 5 | Frontend styling |
| Font Awesome | Icons |

## Project Structure
devtrack/
├── manage.py
├── devtrack/
│   ├── init.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/
│   ├── init.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   ├── forms.py
│   └── migrations/
│       └── init.py
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── signup.html
│   ├── subjects.html
│   ├── subject_form.html
│   ├── tasks.html
│   ├── task_form.html
│   └── task_confirm_delete.html
├── requirements.txt
├── .gitignore
└── README.md


## How to Run Locally

### Prerequisites
- Python 3.10+
- pip

### Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/badboyrifat/devtrack-student-hub.git
   cd devtrack-student-hub
Create a virtual environment:


python -m venv venv
Windows: venv\Scripts\activate
Mac/Linux: source venv/bin/activate
Install dependencies:


pip install -r requirements.txt
Run migrations:


python manage.py makemigrations
python manage.py migrate
Create a superuser (admin):


python manage.py createsuperuser
Start the development server:


python manage.py runserver
Open in browser:

Main app: http://127.0.0.1:8000/
Admin panel: http://127.0.0.1:8000/admin/
How to Add Subjects
Go to http://127.0.0.1:8000/admin/
Login with your superuser credentials
Click on Subjects → Add Subject
Fill in the subject name, course code, credits, and select your user
Save — the subject will appear on your dashboard
Security Notes
SECRET_KEY is currently hard-coded for development. For any real deployment, move it to an environment variable.
DEBUG = True is set for development only. Set it to False before deploying to production.
ALLOWED_HOSTS is empty. Add your domain before deployment.
The db.sqlite3 database file is excluded via .gitignore. Anyone cloning this project must run migrate to create their own database.
Limitations
Currently, subjects are added via the Django admin panel. A web-based subject creation form on the dashboard is planned.
Dashboard statistics for "Completed Topics", "Study Hours", and "Active Projects" are not yet dynamic — they will be connected once the Topic Tracker and Project Portfolio features are built.
Most sidebar links (Coding Practice, My Projects, Developer Profile, Topic Tracker) are placeholders for upcoming features.
Author
badboyrifat
GitHub: github.com/badboyrifat

License
This project is open source and available for learning and personal use.