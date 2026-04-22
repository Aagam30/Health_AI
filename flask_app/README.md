# HealthAI — Flask Web App

Modern Flask front-end for the Health Diagnosis System with user authentication,
prediction history, and a glassmorphic Bootstrap 5 UI.

## Folder structure

```
project_root/
├── flask_app/                 # ← Flask app (run this)
│   ├── app.py                 # Routes + app entry point
│   ├── models.py              # SQLAlchemy User & History models
│   ├── requirements.txt
│   ├── README.md
│   ├── db.sqlite3             # Auto-created on first run
│   ├── templates/             # Jinja2 templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── assessment.html
│   │   ├── results.html
│   │   ├── treatment.html
│   │   ├── about.html
│   │   ├── contact.html
│   │   ├── signin.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── history.html
│   │   └── 404.html
│   └── static/
│       ├── css/styles.css
│       └── js/main.js
└── health_diagnosis_system/   # Original prediction logic & data (reused)
    ├── utils/combined_assessment.py
    ├── config/medicines.py
    ├── config/diet_plans.py
    └── config/exercise_plans.py
```

## Run locally (VS Code)

```bash
# 1. Create a virtual environment (recommended)
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r flask_app/requirements.txt

# 3. Start the server
python flask_app/app.py
```

Then open http://localhost:5000 in your browser.

## Database

- SQLite file at `flask_app/db.sqlite3`, created automatically on first run.
- Tables:
  - **users**: `id, name, email (unique), password_hash, created_at`
  - **history**: `id, user_id (FK), disease_name, risk_percentage, risk_level, input_data (JSON text), prediction_result (JSON text), date_time`
- Passwords are hashed with `werkzeug.security`.

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page |
| `/about` | GET | About page |
| `/contact` | GET, POST | Contact form |
| `/signin` | GET | Choose login or register |
| `/register` | GET, POST | Create account |
| `/login` | GET, POST | Sign in |
| `/logout` | GET | Sign out |
| `/assessment` | GET, POST | Symptom + lab + vitals form |
| `/results` | GET | Prediction results |
| `/treatment/<disease>` | GET | Medication / diet / exercise plan |
| `/history` | GET | Previous reports (login required) |
| `/history/<id>/delete` | POST | Delete a report (login required) |

## How login works

1. User registers via `/register` — password is hashed and stored.
2. On `/login`, credentials are verified; on success, the user id is saved in the Flask session.
3. The navbar reads `current_user` (injected via context processor). If signed in, the **profile avatar dropdown** appears with “Previous Reports” and “Logout”. Otherwise, a **Sign In** button is shown.
4. Routes can be protected with the `@login_required` decorator (already applied to `/history`).
5. When a logged-in user runs an assessment, the top prediction plus all input/output data is saved to the `history` table.
