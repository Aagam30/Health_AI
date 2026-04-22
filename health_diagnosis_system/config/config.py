# Database Configuration
DATABASE_URL = "postgresql://health_user:health_password@localhost:5432/health_diagnosis_db"

# Security
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Model Paths
MODEL_PATHS = {
    "diabetes": "models/diabetes_model.pkl",
    "heart_disease": "models/heart_disease_model.pkl",
    "hypertension": "models/hypertension_model.pkl",
    "stroke": "models/stroke_model.pkl",
    "obesity": "models/obesity_model.pkl",
    "thyroid": "models/thyroid_model.pkl",
    "pcos": "models/pcos_model.pkl",
    "asthma": "models/asthma_model.pkl",
    "fatty_liver": "models/fatty_liver_model.pkl"
}

# Disease List
DISEASES = [
    "Type 2 Diabetes",
    "Heart Disease",
    "Hypertension",
    "Stroke Risk",
    "Obesity",
    "Thyroid Disorders",
    "PCOS",
    "Asthma",
    "Fatty Liver Disease"
]

# Risk Levels
RISK_LEVELS = {
    "low": (0, 30),
    "moderate": (31, 60),
    "high": (61, 80),
    "critical": (81, 100)
}

# Streamlit Config
STREAMLIT_THEME = "light"
