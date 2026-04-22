"""
train_model.py
==============
Train a Random Forest disease-prediction model from the Kaggle
"Disease Prediction" symptom dataset and save it as `health_model.pkl`.

Dataset files expected in the `dataset/` folder:
    - dataset.csv               (Disease + Symptom_1 .. Symptom_17)
    - Symptom-severity.csv      (Symptom, weight)
    - symptom_Description.csv   (Disease, Description)
    - symptom_precaution.csv    (Disease, Precaution_1..4)

Run:
    python train_model.py

Produces:
    health_model.pkl
"""
import os
import re
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
MODEL_PATH = os.path.join(BASE_DIR, "health_model.pkl")


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _clean(symptom: str) -> str:
    """Normalize a symptom string (lowercase, single underscores, trimmed)."""
    if symptom is None:
        return ""
    s = str(symptom).strip().lower()
    s = re.sub(r"\s+", "_", s)
    s = re.sub(r"_+", "_", s)
    return s.strip("_")


def humanize(symptom: str) -> str:
    """Convert 'skin_rash' -> 'Skin rash' for the UI."""
    return symptom.replace("_", " ").strip().capitalize()


# ---------------------------------------------------------------------------
# Data loading & preprocessing
# ---------------------------------------------------------------------------
def load_dataset():
    """Load and clean the four CSV files."""
    df = pd.read_csv(os.path.join(DATASET_DIR, "dataset.csv"))
    severity = pd.read_csv(os.path.join(DATASET_DIR, "Symptom-severity.csv"))
    descriptions = pd.read_csv(os.path.join(DATASET_DIR, "symptom_Description.csv"))
    precautions = pd.read_csv(os.path.join(DATASET_DIR, "symptom_precaution.csv"))

    # Clean symptom names everywhere
    severity["Symptom"] = severity["Symptom"].map(_clean)
    severity_map = dict(zip(severity["Symptom"], severity["weight"].astype(int)))

    # Replace NaN with "" and clean every symptom cell
    sym_cols = [c for c in df.columns if c.startswith("Symptom_")]
    for c in sym_cols:
        df[c] = df[c].fillna("").map(_clean)
    df["Disease"] = df["Disease"].astype(str).str.strip()

    descriptions["Disease"] = descriptions["Disease"].astype(str).str.strip()
    descriptions_map = dict(zip(descriptions["Disease"], descriptions["Description"]))

    precautions["Disease"] = precautions["Disease"].astype(str).str.strip()
    precaution_cols = [c for c in precautions.columns if c.startswith("Precaution_")]
    precaution_map = {
        row["Disease"]: [str(row[c]) for c in precaution_cols
                         if pd.notna(row[c]) and str(row[c]).strip()]
        for _, row in precautions.iterrows()
    }

    return df, severity_map, descriptions_map, precaution_map, sym_cols


def build_feature_matrix(df, severity_map, sym_cols):
    """
    Build feature matrix X where each column is a known symptom and each
    cell holds that symptom's severity weight if the patient reports it
    (0 otherwise). Target y is the disease name.
    """
    # Master vocabulary = all symptoms that appear anywhere + all severity symptoms
    vocab = set(severity_map.keys())
    for c in sym_cols:
        vocab.update(s for s in df[c].unique() if s)
    vocab.discard("")
    feature_names = sorted(vocab)
    feature_idx = {s: i for i, s in enumerate(feature_names)}

    n_rows = len(df)
    n_cols = len(feature_names)
    X = np.zeros((n_rows, n_cols), dtype=np.float32)

    for r, (_, row) in enumerate(df.iterrows()):
        for c in sym_cols:
            sym = row[c]
            if not sym:
                continue
            j = feature_idx.get(sym)
            if j is None:
                continue
            X[r, j] = severity_map.get(sym, 1)  # default weight 1 if unknown

    y = np.asarray(df["Disease"].astype(str).tolist())
    return X, y, feature_names


# ---------------------------------------------------------------------------
# Training
# ---------------------------------------------------------------------------
def train_and_save():
    print("[train_model] Loading dataset...")
    df, severity_map, descriptions, precautions, sym_cols = load_dataset()
    print(f"[train_model] Rows: {len(df)} | Diseases: {df['Disease'].nunique()}")

    X, y, feature_names = build_feature_matrix(df, severity_map, sym_cols)
    print(f"[train_model] Feature matrix shape: {X.shape}")

    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("[train_model] Training RandomForestClassifier...")
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=None,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_tr, y_tr)

    train_acc = accuracy_score(y_tr, model.predict(X_tr))
    test_acc = accuracy_score(y_te, model.predict(X_te))
    print(f"[train_model] Train accuracy: {train_acc:.4f}")
    print(f"[train_model] Test accuracy:  {test_acc:.4f}")

    bundle = {
        "model": model,
        "feature_names": feature_names,             # list of clean symptom keys
        "feature_labels": [humanize(s) for s in feature_names],  # for UI
        "severity_map": severity_map,
        "descriptions": descriptions,
        "precautions": precautions,
        "classes": list(model.classes_),
        "metrics": {"train_accuracy": train_acc, "test_accuracy": test_acc},
    }

    joblib.dump(bundle, MODEL_PATH)
    print(f"[train_model] Saved model -> {MODEL_PATH}")
    return bundle


if __name__ == "__main__":
    train_and_save()
