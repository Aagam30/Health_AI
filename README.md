# HealthAI

An educational Flask application exploring symptom-based disease classification with a scikit-learn Random Forest model. It presents the five highest-ranked predictions and stores prior assessments in SQLite.

[Application demo](https://health-ai-gnal.onrender.com/) · [Portfolio](https://aagamportfolio.vercel.app/)

## Features

- Symptom selection and ranked model predictions
- User accounts and assessment history
- Reference information associated with supported classifications
- Responsive Bootstrap interface

## Model and dataset

The project uses a Kaggle disease-prediction dataset with 4,920 rows and 41 classes. The training code uses a Random Forest classifier with 200 estimators. Dataset-split performance is an educational benchmark and has not been clinically validated. The application is for learning purposes only and should not be used for diagnosis or treatment decisions.

## Source

- [Flask application](flask_app/)
- [Training code](train_model.py)
- [Dataset](dataset/)
- [Serialized model](health_model.pkl)

## Run locally

```bash
cd flask_app
pip install -r requirements.txt
python app.py
```
