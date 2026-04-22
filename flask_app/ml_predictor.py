"""
ml_predictor.py
===============
Loads the trained Random Forest model (`health_model.pkl`) and exposes
`predict_disease(input_data)` for the Flask app.

If the model file does not exist on first import, the trainer is invoked
automatically so the app can start cleanly on a fresh checkout.
"""
import os
import sys
import numpy as np
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
MODEL_PATH = os.path.join(ROOT_DIR, "health_model.pkl")


def _ensure_model():
    """Train the model on the fly if the .pkl is missing."""
    if os.path.exists(MODEL_PATH):
        return
    print("[ml_predictor] health_model.pkl not found — training now...")
    sys.path.insert(0, ROOT_DIR)
    from train_model import train_and_save  # noqa: E402
    train_and_save()


_ensure_model()
_BUNDLE = joblib.load(MODEL_PATH)

MODEL = _BUNDLE["model"]
FEATURE_NAMES = _BUNDLE["feature_names"]          # canonical symptom keys
FEATURE_LABELS = _BUNDLE["feature_labels"]        # human-readable labels
SEVERITY_MAP = _BUNDLE["severity_map"]
DESCRIPTIONS = _BUNDLE["descriptions"]
PRECAUTIONS = _BUNDLE["precautions"]
CLASSES = list(_BUNDLE["classes"])

# Map "Skin rash" -> "skin_rash" so we can accept either form from the UI
_LABEL_TO_KEY = {label: key for label, key in zip(FEATURE_LABELS, FEATURE_NAMES)}
_FEATURE_INDEX = {key: i for i, key in enumerate(FEATURE_NAMES)}


def _normalize(symptom: str) -> str:
    """Accept either 'skin_rash' or 'Skin rash' and map to canonical key."""
    if not symptom:
        return ""
    if symptom in _FEATURE_INDEX:
        return symptom
    if symptom in _LABEL_TO_KEY:
        return _LABEL_TO_KEY[symptom]
    # fallback: lowercase + underscores
    s = symptom.strip().lower().replace(" ", "_")
    return s if s in _FEATURE_INDEX else ""


def _risk_level_from_pct(pct: float) -> str:
    if pct >= 75:
        return "critical"
    if pct >= 50:
        return "high"
    if pct >= 25:
        return "moderate"
    return "low"


def predict_disease(input_data: dict, top_n: int = 5):
    """
    Run the trained Random Forest on a patient's selected symptoms.

    Parameters
    ----------
    input_data : dict
        Expected keys:
            - "symptoms": list[str]   (canonical keys or human labels)
            - other vitals/lab fields are accepted but ignored by the model
    top_n : int
        Number of top probable diseases to return.

    Returns
    -------
    list[dict] — each item:
        {
            "disease":          str,
            "confidence":       float (0..1),
            "risk_percentage":  float (0..100),
            "risk_level":       "low"|"moderate"|"high"|"critical",
            "factors":          list[str],
            "description":      str,
            "precautions":      list[str],
        }
    """
    symptoms = [s for s in (input_data.get("symptoms") or []) if s]
    keys = [k for k in (_normalize(s) for s in symptoms) if k]

    # Build feature row
    x = np.zeros((1, len(FEATURE_NAMES)), dtype=np.float32)
    for k in keys:
        x[0, _FEATURE_INDEX[k]] = SEVERITY_MAP.get(k, 1)

    # If the user picked nothing, return an empty result list
    if not keys:
        return []

    proba = MODEL.predict_proba(x)[0]
    order = np.argsort(proba)[::-1][:top_n]

    factors = [s.replace("_", " ").capitalize() for s in keys]
    results = []
    for idx in order:
        disease = CLASSES[idx]
        conf = float(proba[idx])
        pct = round(conf * 100, 1)
        results.append({
            "disease": disease,
            "confidence": conf,
            "risk_percentage": pct,
            "risk_level": _risk_level_from_pct(pct),
            "factors": factors,
            "description": DESCRIPTIONS.get(disease, ""),
            "precautions": PRECAUTIONS.get(disease, []),
        })
    return results
