# MediCore — Hospital Management System

A full-stack Hospital Management System built with **Flask + MySQL**, deployable on **Render**.

## Features

| Module | Capabilities |
|---|---|
| **Auth** | Login, role-based access (Admin / Doctor / Receptionist) |
| **Patients** | Register, search, edit, view full history |
| **Doctors** | Add, manage, deactivate doctors |
| **Appointments** | Book, filter by status, update status via modal |
| **Prescriptions** | Issue with dynamic medicine rows, printable view |
| **Dashboard** | Live stats: patients, doctors, today's appointments |

## Tech Stack

- **Backend**: Python 3.11, Flask 3.x, Flask-SQLAlchemy, Flask-Login, Flask-Migrate
- **Database**: MySQL (via PyMySQL driver)
- **Frontend**: Bootstrap 5.3, Bootstrap Icons
- **Deployment**: Gunicorn + Render

---

## Local Setup

### 1. Clone & install
```bash
git clone https://github.com/YOUR_USERNAME/hospital-mgmt.git
cd hospital-mgmt
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env with your MySQL credentials
```

### 3. Set up the database
```bash
# Create the MySQL database first:
# CREATE DATABASE hospital_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

flask db init
flask db migrate -m "initial migration"
flask db upgrade

# Seed with sample data (optional)
python seed.py
```

### 4. Run locally
```bash
flask run
# Visit: http://localhost:5000
# Login: admin / Admin@1234
```

---

## Deploy on Render

### Step 1 — MySQL database
Use an external MySQL host (Render's native DB is PostgreSQL):
- **Recommended free options**: [Aiven](https://aiven.io) · [PlanetScale](https://planetscale.com) · [Railway](https://railway.app)
- Copy the connection string: `mysql+pymysql://user:pass@host:port/dbname`

### Step 2 — Push to GitHub
```bash
git init
git add .
git commit -m "initial commit"
git remote add origin https://github.com/YOUR_USERNAME/hospital-mgmt.git
git push -u origin main
```

### Step 3 — Create Render Web Service
1. Go to [render.com](https://render.com) → **New Web Service**
2. Connect your GitHub repo
3. Set these:
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn run:app`

### Step 4 — Set Environment Variables in Render
| Key | Value |
|---|---|
| `SECRET_KEY` | (any long random string) |
| `DATABASE_URL` | `mysql+pymysql://user:pass@host:port/hospital_db` |
| `FLASK_ENV` | `production` |

### Step 5 — Initialize the DB on Render
In Render → your service → **Shell**:
```bash
flask db upgrade
python seed.py
```

---

## Project Structure

```
hospital_mgmt/
├── app/
│   ├── __init__.py          # App factory
│   ├── models.py            # SQLAlchemy models
│   ├── routes/
│   │   ├── auth.py
│   │   ├── dashboard.py
│   │   ├── patients.py
│   │   ├── doctors.py
│   │   ├── appointments.py
│   │   └── prescriptions.py
│   └── templates/
│       ├── base.html
│       ├── auth/
│       ├── dashboard/
│       ├── patients/
│       ├── doctors/
│       ├── appointments/
│       └── prescriptions/
├── migrations/              # Flask-Migrate files
├── run.py                   # Entry point
├── seed.py                  # Sample data seeder
├── requirements.txt
├── render.yaml
└── .env.example
```

## Default Credentials (after seeding)
| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `Admin@1234` |
| Receptionist | `receptionist` | `Rec@1234` |

> ⚠️ Change all passwords immediately after first login in production.

## License
MIT
