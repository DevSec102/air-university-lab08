from flask import Flask, render_template_string, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


# ── Database Model ──────────────────────────────────────────────────────────

class Student(db.Model):
    sno       = db.Column(db.Integer,     primary_key=True)
    roll_no   = db.Column(db.String(20),  nullable=False)
    name      = db.Column(db.String(100), nullable=False)
    dept      = db.Column(db.String(100), nullable=False)
    email     = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime,  default=datetime.utcnow)


# ── Seed DB on first run ────────────────────────────────────────────────────

with app.app_context():
    db.create_all()
    if Student.query.count() == 0:
        db.session.add(Student(
            roll_no="241489",
            name="Shaharyar Ayub",
            dept="Cyber Security",
            email="haider@students.air.edu.pk"
        ))
        db.session.commit()


# ── Shared CSS ──────────────────────────────────────────────────────────────

STYLE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Student Management System</title>
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@700;800&display=swap" rel="stylesheet"/>
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    :root {
      --bg:      #0d0f14;
      --surface: #161920;
      --border:  #2a2e3d;
      --accent:  #00e5a0;
      --accent2: #0088ff;
      --danger:  #ff4757;
      --text:    #e8eaf0;
      --muted:   #6b7280;
      --radius:  10px;
    }

    body {
      background: var(--bg);
      color: var(--text);
      font-family: 'DM Mono', monospace;
      min-height: 100vh;
      padding: 40px 20px;
    }

    /* ── Header ── */
    header {
      text-align: center;
      margin-bottom: 48px;
    }
    header h1 {
      font-family: 'Syne', sans-serif;
      font-size: clamp(1.8rem, 5vw, 3rem);
      font-weight: 800;
      background: linear-gradient(120deg, var(--accent), var(--accent2));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      letter-spacing: -1px;
    }
    header p {
      color: var(--muted);
      font-size: 0.8rem;
      margin-top: 6px;
      letter-spacing: 2px;
      text-transform: uppercase;
    }

    /* ── Layout ── */
    .container { max-width: 1100px; margin: 0 auto; }

    /* ── Cards ── */
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 28px;
      margin-bottom: 28px;
    }
    .card h2 {
      font-family: 'Syne', sans-serif;
      font-size: 1rem;
      color: var(--accent);
      letter-spacing: 2px;
      text-transform: uppercase;
      margin-bottom: 20px;
    }

    /* ── Form ── */
    .form-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 14px;
    }
    input[type="text"], input[type="email"] {
      width: 100%;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      color: var(--text);
      font-family: 'DM Mono', monospace;
      font-size: 0.85rem;
      padding: 12px 14px;
      transition: border-color 0.2s;
      outline: none;
    }
    input:focus { border-color: var(--accent); }
    input::placeholder { color: var(--muted); }

    /* ── Buttons ── */
    .btn {
      display: inline-block;
      padding: 11px 22px;
      border-radius: var(--radius);
      font-family: 'DM Mono', monospace;
      font-size: 0.82rem;
      font-weight: 500;
      cursor: pointer;
      border: none;
      text-decoration: none;
      transition: opacity 0.15s, transform 0.1s;
      letter-spacing: 0.5px;
    }
    .btn:hover  { opacity: 0.85; transform: translateY(-1px); }
    .btn:active { transform: translateY(0); }
    .btn-primary { background: var(--accent);  color: #000; }
    .btn-edit    { background: var(--accent2); color: #fff; }
    .btn-danger  { background: var(--danger);  color: #fff; }
    .btn-submit  { margin-top: 6px; }

    /* ── Table ── */
    .table-wrap { overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
    thead tr {
      background: var(--bg);
      border-bottom: 2px solid var(--border);
    }
    th {
      padding: 12px 16px;
      text-align: left;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 1.5px;
      font-size: 0.72rem;
      white-space: nowrap;
    }
    tbody tr {
      border-bottom: 1px solid var(--border);
      transition: background 0.15s;
    }
    tbody tr:hover { background: rgba(255,255,255,0.03); }
    td { padding: 14px 16px; color: var(--text); }
    td .badge {
      display: inline-block;
      background: rgba(0,229,160,0.1);
      color: var(--accent);
      padding: 3px 10px;
      border-radius: 20px;
      font-size: 0.75rem;
    }
    .actions { display: flex; gap: 8px; }
    .empty {
      text-align: center;
      padding: 40px;
      color: var(--muted);
    }

    /* ── Back link ── */
    .back { margin-bottom: 20px; }
    .back a {
      color: var(--muted);
      text-decoration: none;
      font-size: 0.8rem;
      letter-spacing: 1px;
    }
    .back a:hover { color: var(--accent); }
  </style>
</head>
<body>
<div class="container">
  <header>
    <h1>Student Management</h1>
    <p>Air University &mdash; Lab 08</p>
  </header>
"""

FOOTER = "</div></body></html>"

# ── Index template ──────────────────────────────────────────────────────────

INDEX_TEMPLATE = """
<!-- Add Student -->
<div class="card">
  <h2>// Add Student</h2>
  <form method="POST" action="/">
    <div class="form-grid">
      <input type="text"  name="roll_no" placeholder="Roll Number" required/>
      <input type="text"  name="name"    placeholder="Full Name"    required/>
      <input type="text"  name="dept"    placeholder="Department"   required/>
      <input type="email" name="email"   placeholder="Email Address" required/>
    </div>
    <button type="submit" class="btn btn-primary btn-submit">+ Add Student</button>
  </form>
</div>

<!-- Student List -->
<div class="card">
  <h2>// All Students</h2>
  <div class="table-wrap">
    <table>
      <thead>
        <tr>
          <th>#</th>
          <th>Roll No</th>
          <th>Name</th>
          <th>Department</th>
          <th>Email</th>
          <th>Added</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {% if students %}
          {% for s in students %}
          <tr>
            <td>{{ s.sno }}</td>
            <td><span class="badge">{{ s.roll_no }}</span></td>
            <td>{{ s.name }}</td>
            <td>{{ s.dept }}</td>
            <td>{{ s.email }}</td>
            <td>{{ s.created_at.strftime('%b %d, %Y') }}</td>
            <td>
              <div class="actions">
                <a href="/update/{{ s.sno }}" class="btn btn-edit">Edit</a>
                <a href="/delete/{{ s.sno }}" class="btn btn-danger"
                   onclick="return confirm('Delete {{ s.name }}?')">Delete</a>
              </div>
            </td>
          </tr>
          {% endfor %}
        {% else %}
          <tr><td colspan="7" class="empty">No students found.</td></tr>
        {% endif %}
      </tbody>
    </table>
  </div>
</div>
"""

# ── Update template ─────────────────────────────────────────────────────────

UPDATE_TEMPLATE = """
<div class="back"><a href="/">&larr; Back to list</a></div>
<div class="card">
  <h2>// Edit Student &mdash; {{ s.name }}</h2>
  <form method="POST">
    <div class="form-grid">
      <input type="text"  name="roll_no" value="{{ s.roll_no }}" placeholder="Roll Number"  required/>
      <input type="text"  name="name"    value="{{ s.name }}"    placeholder="Full Name"     required/>
      <input type="text"  name="dept"    value="{{ s.dept }}"    placeholder="Department"    required/>
      <input type="email" name="email"   value="{{ s.email }}"   placeholder="Email Address" required/>
    </div>
    <button type="submit" class="btn btn-primary btn-submit">Save Changes</button>
  </form>
</div>
"""


# ── Routes ──────────────────────────────────────────────────────────────────

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        s = Student(
            roll_no=request.form['roll_no'],
            name=request.form['name'],
            dept=request.form['dept'],
            email=request.form['email']
        )
        db.session.add(s)
        db.session.commit()
        return redirect('/')
    students = Student.query.all()
    return render_template_string(STYLE + INDEX_TEMPLATE + FOOTER, students=students)


@app.route('/delete/<int:sno>')
def delete(sno):
    s = Student.query.get_or_404(sno)
    db.session.delete(s)
    db.session.commit()
    return redirect('/')


@app.route('/update/<int:sno>', methods=['GET', 'POST'])
def update(sno):
    s = Student.query.get_or_404(sno)
    if request.method == 'POST':
        s.roll_no = request.form['roll_no']
        s.name    = request.form['name']
        s.dept    = request.form['dept']
        s.email   = request.form['email']
        db.session.commit()
        return redirect('/')
    return render_template_string(STYLE + UPDATE_TEMPLATE + FOOTER, s=s)


# ── Entry point ─────────────────────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True)
