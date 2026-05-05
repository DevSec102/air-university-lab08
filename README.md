# Student Management System

A full-stack CRUD web application built with **Flask** and **SQLite**, developed as part of Air University — Lab 08.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-embedded-lightgrey?logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Features

- **Add** new students with roll number, name, department, and email
- **View** all students in a sortable table
- **Edit** existing student records
- **Delete** students with a confirmation prompt
- Auto-seeded with a sample record on first run
- Responsive dark-themed UI with smooth hover interactions

---

## Tech Stack

| Layer    | Technology              |
|----------|-------------------------|
| Backend  | Python 3, Flask         |
| ORM      | Flask-SQLAlchemy        |
| Database | SQLite (via SQLAlchemy) |
| Frontend | Jinja2, HTML/CSS        |
| Fonts    | Google Fonts (DM Mono, Syne) |

---

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/student-management-system.git
   cd student-management-system
   ```

2. **Create and activate a virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in your browser**
   ```
   http://127.0.0.1:5000
   ```

The SQLite database (`students.db`) is created automatically inside the `instance/` folder on first run, along with a sample student record.

---

## Project Structure

```
student-management-system/
├── app.py              # Main Flask application (models, routes, templates)
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

> Templates are rendered inline via `render_template_string` for simplicity — no separate `templates/` folder needed.

---

## Routes

| Method | Route              | Description            |
|--------|--------------------|------------------------|
| GET    | `/`                | List all students      |
| POST   | `/`                | Add a new student      |
| GET    | `/update/<sno>`    | Show edit form         |
| POST   | `/update/<sno>`    | Save edited student    |
| GET    | `/delete/<sno>`    | Delete a student       |

---

## Screenshots

> The app uses a dark theme with a teal/blue accent palette.

- **Dashboard** — Add form + student table in one view  
- **Edit page** — Pre-filled form for updating a record

---

## License

This project is open-source and available under the [MIT License](LICENSE).

---

## Author

**Shaharyar Ayub** — Air University, Cyber Security  
Lab 08 Submission
