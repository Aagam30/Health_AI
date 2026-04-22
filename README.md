# HealthAI — Flask Web App with ML Disease Prediction & Treatment Plans

Flask web app that predicts disease risk from symptoms using a
**Random Forest classifier** trained on the Kaggle disease dataset, and shows
a comprehensive treatment plan (medicines, diet, exercise, lifestyle, red
flags) for each of the 41 supported diseases.

## What's inside
```
HealthAI-Flask/
├── flask_app/
│   ├── app.py                 # Flask routes + entry point
│   ├── ml_predictor.py        # Loads health_model.pkl, predict_disease()
│   ├── treatment_data.py      # Treatment plans for all 41 diseases
│   ├── models.py              # SQLAlchemy User + History models
│   ├── requirements.txt
│   ├── templates/             # Jinja2 templates (Bootstrap 5)
│   └── static/                # CSS + JS
├── train_model.py             # Trains RandomForest -> health_model.pkl
├── dataset/                   # Kaggle dataset (4 CSVs)
├── health_model.pkl           # Pre-trained model (ready to use)
└── health_diagnosis_system/   # Reference data (legacy configs)
```

## Run in VS Code

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate

pip install -r flask_app/requirements.txt

# (optional — model is already pre-trained and bundled)
python train_model.py

python flask_app/app.py
```

Open http://localhost:5000.

If `health_model.pkl` is missing, the app auto-trains it on startup.

## Diseases supported (41)

Fungal infection, Allergy, GERD, Chronic cholestasis, Drug Reaction,
Peptic ulcer disease, AIDS, Diabetes, Gastroenteritis, Bronchial Asthma,
Hypertension, Migraine, Cervical spondylosis, Paralysis (brain hemorrhage),
Jaundice, Malaria, Chicken pox, Dengue, Typhoid, Hepatitis A/B/C/D/E,
Alcoholic hepatitis, Tuberculosis, Common Cold, Pneumonia, Hemorrhoids (piles),
Heart attack, Varicose veins, Hypothyroidism, Hyperthyroidism, Hypoglycemia,
Osteoarthritis, Arthritis, Vertigo (BPPV), Acne, Urinary tract infection,
Psoriasis, Impetigo.

Each treatment page shows:

- **Overview** of the condition
- **Medications** with dose & purpose
- **Diet plan** — recommended foods + foods to avoid
- **Exercise & physical activity** recommendations
- **Lifestyle & home care** tips
- **Precautions** (from the Kaggle dataset)
- **When to see a doctor** — red-flag symptoms

## Routes

| Route | Description |
|-------|-------------|
| `/` | Home |
| `/about`, `/contact` | Static pages |
| `/signin`, `/register`, `/login`, `/logout` | Authentication |
| `/assessment` | Symptom + vitals form (calls ML) |
| `/results` | Top-5 ML predictions |
| `/treatment/<disease>` | Full treatment plan for any of 41 diseases |
| `/history`, `/history/<id>/delete` | Past reports (auth required) |

## ML pipeline

1. **Dataset** – Kaggle "Disease Prediction": 4920 rows, 41 diseases.
2. **Preprocessing** – clean symptom strings, build feature matrix where each
   column is a symptom and the value is its severity weight.
3. **Model** – `RandomForestClassifier(n_estimators=200, n_jobs=-1)` saved with
   `joblib`. Test accuracy ≈ 1.0 on this dataset.
4. **Inference** – `predict_disease(input_data)` returns the top-5 diseases
   with confidence percentages, risk levels, descriptions and precautions.

## Database
SQLite at `flask_app/db.sqlite3` (auto-created). Tables `users` (werkzeug-hashed
passwords) and `history` (one row per assessment).
