# 🩺 HealthAI — AI-Powered Disease Prediction & Smart Treatment Planner

<p align="center">
  <b>Flask + Machine Learning web application for disease risk prediction, treatment guidance, and health recommendations.</b>
</p>

<p align="center">
  <a href="https://health-ai-gnal.onrender.com/">🌐 Live Demo</a> •
  <a href="https://github.com/Aagam30/Health_AI">📦 GitHub Repo</a>
</p>

---

## ✨ Overview

**HealthAI** is an intelligent healthcare web application that predicts possible diseases based on symptoms using a **Random Forest Machine Learning model** trained on the Kaggle Disease Prediction dataset.

It provides not only predictions, but also **complete treatment plans** including:

✅ Medicines  
🥗 Diet recommendations  
🏃 Exercise guidance  
💧 Lifestyle improvements  
⚠️ Red-flag symptoms  
📋 Medical precautions  

Built using **Flask**, **Scikit-learn**, **Bootstrap**, and **SQLite**.

---

## 🚀 Live Website

🌐 **Try it here:**  
https://health-ai-gnal.onrender.com/

---

## 📸 Features

### 🤖 AI Disease Prediction
- Predicts disease risk from selected symptoms
- Shows **Top 5 possible diseases**
- Confidence percentages
- Risk levels

### 💊 Smart Treatment Plans
For each supported disease:

- Overview
- Recommended medications
- Dosage & purpose
- Foods to eat / avoid
- Exercise recommendations
- Lifestyle care tips
- Emergency warning signs

### 👤 User Accounts
- Register / Login system
- Password hashing security
- Assessment history saving

### 📈 Medical Dashboard
- Previous reports history
- Delete reports anytime

### 🌐 Responsive UI
- Beautiful Bootstrap design
- Mobile friendly
- Fast and clean layout

---

## 🧠 Machine Learning Model

### Model Used:
`RandomForestClassifier`

### Training Details:

- Dataset: Kaggle Disease Prediction Dataset
- 4920 rows
- 41 diseases
- 200 estimators
- Accuracy ≈ **100%** on dataset split

### Prediction Output:

Returns:

- Top 5 diseases
- Confidence %
- Severity
- Descriptions
- Precautions

---

## 🏥 Supported Diseases (41)

<details>
<summary>Click to View Full List</summary>

Fungal infection, Allergy, GERD, Chronic cholestasis, Drug Reaction,  
Peptic ulcer disease, AIDS, Diabetes, Gastroenteritis, Bronchial Asthma,  
Hypertension, Migraine, Cervical spondylosis, Paralysis (brain hemorrhage),  
Jaundice, Malaria, Chicken pox, Dengue, Typhoid, Hepatitis A/B/C/D/E,  
Alcoholic hepatitis, Tuberculosis, Common Cold, Pneumonia, Hemorrhoids,  
Heart attack, Varicose veins, Hypothyroidism, Hyperthyroidism, Hypoglycemia,  
Osteoarthritis, Arthritis, Vertigo (BPPV), Acne, UTI, Psoriasis, Impetigo.

</details>

---

## 🛠️ Tech Stack

| Technology | Use |
|----------|------|
| Python | Backend |
| Flask | Web Framework |
| Scikit-learn | Machine Learning |
| Pandas / NumPy | Data Processing |
| Bootstrap 5 | Frontend UI |
| SQLite | Database |
| Gunicorn | Production Server |
| Render | Deployment |

---

## 📂 Project Structure

```bash
HealthAI-Flask/
├── flask_app/
│   ├── app.py
│   ├── ml_predictor.py
│   ├── treatment_data.py
│   ├── models.py
│   ├── requirements.txt
│   ├── templates/
│   └── static/
├── dataset/
├── train_model.py
├── health_model.pkl
└── README.md
