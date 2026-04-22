"""
Flask front-end for the Health Diagnosis System.
Includes user authentication (register/login/logout), prediction history,
and reuses prediction logic + configs from the existing health_diagnosis_system package.
"""
import json
import os
import sys
from datetime import datetime
from functools import wraps

from flask import (
    Flask, render_template, request, redirect, url_for, session, flash, g,
    send_file, abort
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
HDS_DIR = os.path.join(ROOT_DIR, "health_diagnosis_system")

# Import local models BEFORE adding HDS to sys.path (HDS has its own `models` pkg)
sys.path.insert(0, BASE_DIR)
from models import db, User, History  # noqa: E402

# ML predictor (Random Forest trained on Kaggle symptom dataset)
from ml_predictor import predict_disease, FEATURE_LABELS, DESCRIPTIONS, PRECAUTIONS  # noqa: E402

# Comprehensive treatment plans (medicines + diet + exercise + lifestyle)
from treatment_data import get_treatment  # noqa: E402

# PDF report generator
from pdf_report import build_health_report  # noqa: E402
from io import BytesIO  # noqa: E402

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------
app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static"),
)
app.secret_key = os.environ.get("FLASK_SECRET", "health-diagnosis-dev-secret")

DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
with app.app_context():
    db.create_all()


# ---------------------------------------------------------------------------
# Reference data
# ---------------------------------------------------------------------------
# Symptoms come straight from the trained ML model (Kaggle dataset),
# so the user can only choose symptoms the model knows about.
SYMPTOM_OPTIONS = sorted(FEATURE_LABELS)

LAB_FIELDS = [
    ("HbA1c", "%", "e.g. 5.7"),
    ("FBS", "mg/dL", "Fasting blood sugar"),
    ("PPBS", "mg/dL", "Postprandial blood sugar"),
    ("Total Cholesterol", "mg/dL", "e.g. 180"),
    ("LDL", "mg/dL", "Bad cholesterol"),
    ("HDL", "mg/dL", "Good cholesterol"),
    ("Triglycerides", "mg/dL", "e.g. 120"),
    ("TSH", "mIU/L", "Thyroid stimulating hormone"),
    ("T3", "ng/dL", ""),
    ("T4", "µg/dL", ""),
    ("Creatinine", "mg/dL", "Kidney function"),
]

DISEASE_META = {
    "Type 2 Diabetes": {"icon": "fa-droplet", "color": "#ff7b7b", "key": "Type 2 Diabetes"},
    "Heart Disease":   {"icon": "fa-heart-pulse", "color": "#ff4d6d", "key": "Heart Disease"},
    "Hypertension":    {"icon": "fa-gauge-high", "color": "#ffa94d", "key": "Hypertension"},
    "Obesity":         {"icon": "fa-weight-scale", "color": "#9775fa", "key": "Obesity"},
    "Thyroid Disease": {"icon": "fa-shield-virus", "color": "#4dabf7", "key": "Thyroid Disorders"},
}

FEATURED_DISEASES = [
    {"name": "Type 2 Diabetes", "icon": "fa-droplet",
     "desc": "Detect early signs of insulin resistance and elevated glucose."},
    {"name": "Heart Disease", "icon": "fa-heart-pulse",
     "desc": "Evaluate cardiac risk from symptoms, BP and cholesterol."},
    {"name": "Hypertension", "icon": "fa-gauge-high",
     "desc": "Stage your blood pressure and kidney-function risk."},
    {"name": "Obesity", "icon": "fa-weight-scale",
     "desc": "BMI-driven analysis with metabolic risk markers."},
    {"name": "Thyroid Disorders", "icon": "fa-shield-virus",
     "desc": "Hypo/Hyper thyroid screening from TSH/T3/T4 panels."},
    {"name": "Stroke Risk", "icon": "fa-brain",
     "desc": "Composite risk from BP, glucose and cardiac factors."},
]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _to_float(value, default=None):
    try:
        if value is None or value == "":
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def _to_int(value, default=0):
    try:
        if value is None or value == "":
            return default
        return int(float(value))
    except (TypeError, ValueError):
        return default


def _risk_band(level):
    return {
        "low": ("Low", "#22c55e"),
        "moderate": ("Moderate", "#eab308"),
        "high": ("High", "#f97316"),
        "critical": ("Critical", "#ef4444"),
    }.get(level, ("Unknown", "#94a3b8"))


def current_user():
    uid = session.get("user_id")
    if not uid:
        return None
    return db.session.get(User, uid)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please sign in to view that page.", "info")
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)
    return wrapped


@app.before_request
def _load_user():
    g.user = current_user()


@app.context_processor
def _inject_user():
    return {"current_user": g.get("user")}


# ---------------------------------------------------------------------------
# Public routes
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html", diseases=FEATURED_DISEASES)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        flash("Thanks! Your message has been received.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html")


# ---------------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------------
@app.route("/signin")
def signin():
    """Landing page that lets the user pick Register or Login."""
    return render_template("signin.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if g.user:
        return redirect(url_for("index"))
    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""

        if not name or not email or not password:
            flash("All fields are required.", "info")
        elif "@" not in email or "." not in email:
            flash("Please enter a valid email address.", "info")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.", "info")
        elif User.query.filter_by(email=email).first():
            flash("An account with that email already exists.", "info")
        else:
            user = User(name=name, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            session["user_id"] = user.id
            flash(f"Welcome, {user.name}! Your account is ready.", "success")
            return redirect(url_for("index"))
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if g.user:
        return redirect(url_for("index"))
    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            session.clear()
            session["user_id"] = user.id
            flash(f"Welcome back, {user.name}!", "success")
            next_url = request.args.get("next") or url_for("index")
            return redirect(next_url)
        flash("Invalid email or password.", "info")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been signed out.", "success")
    return redirect(url_for("index"))


# ---------------------------------------------------------------------------
# Assessment + prediction
# ---------------------------------------------------------------------------
@app.route("/assessment", methods=["GET", "POST"])
def assessment():
    if request.method == "POST":
        symptoms = request.form.getlist("symptoms")
        age = _to_int(request.form.get("age"), 30)
        weight = _to_float(request.form.get("weight"), 70.0)
        height = _to_float(request.form.get("height"), 170.0)
        bp_sys = _to_int(request.form.get("bp_systolic"), 120)
        bp_dia = _to_int(request.form.get("bp_diastolic"), 80)
        blood_sugar = _to_int(request.form.get("blood_sugar"), 100)

        lab_values = {}
        for field, _, _ in LAB_FIELDS:
            lab_values[field] = _to_float(request.form.get(f"lab_{field}"), None)

        bmi = round(weight / ((height / 100) ** 2), 1) if height else 0
        vitals = {
            "age": age, "weight": weight, "height": height, "bmi": bmi,
            "bp_systolic": bp_sys, "bp_diastolic": bp_dia,
            "blood_sugar": blood_sugar,
        }
        input_data = {"vitals": vitals, "symptoms": symptoms, "lab_values": lab_values}

        # ----- ML prediction (RandomForestClassifier) -----
        predictions = predict_disease(input_data, top_n=5)

        session["assessment"] = {
            "vitals": vitals,
            "symptoms": symptoms,
            "lab_values": lab_values,
            "predictions": predictions,
        }

        # Save to history if logged in
        if g.user and predictions:
            top = predictions[0]
            entry = History(
                user_id=g.user.id,
                disease_name=top["disease"],
                risk_percentage=float(top.get("risk_percentage", 0)),
                risk_level=top.get("risk_level", "low"),
                input_data=json.dumps(input_data, default=str),
                prediction_result=json.dumps(predictions, default=str),
            )
            db.session.add(entry)
            db.session.commit()

        return redirect(url_for("results"))

    return render_template(
        "assessment.html",
        symptoms=SYMPTOM_OPTIONS,
        lab_fields=LAB_FIELDS,
    )


@app.route("/results")
def results():
    data = session.get("assessment")
    if not data:
        flash("Please complete an assessment first.", "info")
        return redirect(url_for("assessment"))

    enriched = []
    for p in data["predictions"]:
        label, color = _risk_band(p["risk_level"])
        meta = DISEASE_META.get(p["disease"], {"icon": "fa-stethoscope"})
        enriched.append({**p, "risk_label": label, "risk_color": color,
                         "icon": meta.get("icon", "fa-stethoscope")})

    return render_template("results.html", data=data, predictions=enriched)


@app.route("/report/pdf")
@app.route("/report/pdf/<path:disease>")
def report_pdf(disease=None):
    """
    Build and return a downloadable PDF of the user's most recent assessment.
    Optionally focus the treatment-plan section on a specific disease.
    """
    data = session.get("assessment")
    if not data:
        flash("Please complete an assessment before downloading the report.",
              "info")
        return redirect(url_for("assessment"))

    predictions = data.get("predictions", [])
    if not predictions:
        flash("No prediction available for the report.", "info")
        return redirect(url_for("results"))

    # Pick the disease to detail (URL param or top prediction)
    target = disease or predictions[0]["disease"]
    plan = get_treatment(target)
    description = DESCRIPTIONS.get(target) or plan["overview"]
    precautions = PRECAUTIONS.get(target, [])

    user = g.user
    patient = {
        "name":  user.name if user else "Guest",
        "email": user.email if user else "—",
    }

    pdf_bytes = build_health_report(
        patient=patient,
        vitals=data.get("vitals", {}),
        symptoms=data.get("symptoms", []),
        predictions=predictions,
        treatment_plan=plan,
        treatment_disease=target,
        description=description,
        precautions=precautions,
    )

    safe_disease = "".join(c for c in target if c.isalnum() or c in "-_") or "report"
    filename = f"HealthAI_Report_{safe_disease}_{datetime.now():%Y%m%d_%H%M}.pdf"
    return send_file(BytesIO(pdf_bytes),
                     mimetype="application/pdf",
                     as_attachment=True,
                     download_name=filename)


@app.route("/treatment/<path:disease>")
def treatment(disease):
    """Comprehensive treatment plan for any disease the model can predict."""
    data = session.get("assessment", {})
    risk_level = "moderate"
    confidence = None
    for p in data.get("predictions", []):
        if p["disease"] == disease:
            risk_level = p["risk_level"]
            confidence = p.get("risk_percentage")
            break

    plan = get_treatment(disease)
    description = DESCRIPTIONS.get(disease) or plan["overview"]
    precautions = PRECAUTIONS.get(disease, [])

    label, color = _risk_band(risk_level)
    meta = DISEASE_META.get(disease, {})

    return render_template(
        "treatment.html",
        disease=disease,
        description=description,
        precautions=precautions,
        plan=plan,
        risk_level=risk_level,
        risk_label=label,
        risk_color=color,
        confidence=confidence,
        icon=meta.get("icon", "fa-stethoscope"),
    )


# ---------------------------------------------------------------------------
# History
# ---------------------------------------------------------------------------
@app.route("/history")
@login_required
def history():
    rows = (
        History.query.filter_by(user_id=g.user.id)
        .order_by(History.date_time.desc())
        .all()
    )
    items = []
    for r in rows:
        try:
            input_obj = json.loads(r.input_data)
        except Exception:
            input_obj = {}
        try:
            preds = json.loads(r.prediction_result)
        except Exception:
            preds = []
        label, color = _risk_band(r.risk_level)
        meta = DISEASE_META.get(r.disease_name, {})
        items.append({
            "id": r.id,
            "disease_name": r.disease_name,
            "risk_percentage": r.risk_percentage,
            "risk_level": r.risk_level,
            "risk_label": label,
            "risk_color": color,
            "icon": meta.get("icon", "fa-stethoscope"),
            "date_time": r.date_time,
            "vitals": input_obj.get("vitals", {}),
            "symptoms": input_obj.get("symptoms", []),
            "predictions": preds,
        })
    return render_template("history.html", items=items)


@app.route("/history/<int:item_id>/delete", methods=["POST"])
@login_required
def history_delete(item_id):
    row = History.query.filter_by(id=item_id, user_id=g.user.id).first()
    if row:
        db.session.delete(row)
        db.session.commit()
        flash("Report deleted.", "success")
    return redirect(url_for("history"))


# ---------------------------------------------------------------------------
@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


@app.template_filter("dt")
def _format_dt(value):
    if isinstance(value, datetime):
        return value.strftime("%b %d, %Y · %H:%M")
    return value or ""


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
