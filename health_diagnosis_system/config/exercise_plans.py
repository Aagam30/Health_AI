# Exercise Plans for Each Disease and Risk Level
EXERCISE_PLANS = {
    "Type 2 Diabetes": {
        "low": {
            "description": "Prevention-focused exercise",
            "target_weekly": "150 minutes moderate activity",
            "aerobic": {
                "type": "Brisk walking, cycling, swimming",
                "duration": "30-40 minutes",
                "frequency": "4-5 days/week",
                "intensity": "Moderate (can talk but not sing)"
            },
            "resistance": {
                "type": "Light weights, resistance bands, bodyweight",
                "duration": "20-30 minutes",
                "frequency": "2 days/week",
                "intensity": "Light (10-12 reps, 2 sets)"
            },
            "flexibility": {
                "type": "Yoga, stretching",
                "duration": "15 minutes",
                "frequency": "Daily",
                "intensity": "Gentle"
            },
            "precautions": "Start slowly, wear proper footwear, stay hydrated"
        },
        "moderate": {
            "description": "Active diabetes management",
            "target_weekly": "150-200 minutes mixed activity",
            "aerobic": {
                "type": "Vigorous walking, jogging, swimming, cycling",
                "duration": "45-60 minutes",
                "frequency": "5 days/week",
                "intensity": "Moderate-vigorous"
            },
            "resistance": {
                "type": "Dumbbells, machines, resistance bands",
                "duration": "30-40 minutes",
                "frequency": "3 days/week",
                "intensity": "Moderate (8-10 reps, 3 sets)"
            },
            "flexibility": {
                "type": "Daily yoga, pilates",
                "duration": "20-30 minutes",
                "frequency": "Daily",
                "intensity": "Moderate"
            },
            "precautions": "Monitor blood sugar before/after exercise, carry glucose tabs"
        },
        "high": {
            "description": "Intensive diabetes reversal program",
            "target_weekly": "200+ minutes daily activity",
            "aerobic": {
                "type": "Brisk walking, running, cycling, swimming",
                "duration": "60+ minutes",
                "frequency": "6-7 days/week",
                "intensity": "Vigorous (high heart rate)"
            },
            "resistance": {
                "type": "Heavy weights, functional training",
                "duration": "45-60 minutes",
                "frequency": "4 days/week",
                "intensity": "High (6-8 reps, 4 sets)"
            },
            "flexibility": {
                "type": "Yoga, stretching, foam rolling",
                "duration": "30 minutes",
                "frequency": "Daily",
                "intensity": "Moderate-high"
            },
            "precautions": "Consult doctor before starting, very close glucose monitoring"
        },
        "critical": {
            "description": "MEDICAL SUPERVISION REQUIRED - Supervised programs only",
            "target_weekly": "As per cardio specialist",
            "aerobic": {
                "type": "Cardiac rehab facility exercise",
                "duration": "Supervised sessions",
                "frequency": "3-5 times/week",
                "intensity": "Medically supervised"
            },
            "resistance": {
                "type": "None until clearance",
                "duration": "N/A",
                "frequency": "N/A",
                "intensity": "N/A"
            },
            "flexibility": {
                "type": "Physical therapy",
                "duration": "As prescribed",
                "frequency": "Daily if possible",
                "intensity": "Gentle"
            },
            "precautions": "URGENT: Attend supervised cardiac rehab, never exercise alone"
        }
    },
    "Heart Disease": {
        "low": {
            "description": "Preventive cardiovascular exercise",
            "target_weekly": "150 minutes moderate-intensity",
            "aerobic": {
                "type": "Brisk walking, leisurely cycling, water aerobics",
                "duration": "30-40 minutes",
                "frequency": "4-5 days/week",
                "intensity": "Moderate (60-70% max heart rate)"
            },
            "resistance": {
                "type": "Light weights, resistance bands",
                "duration": "20 minutes",
                "frequency": "2 days/week",
                "intensity": "Light-moderate"
            },
            "flexibility": {
                "type": "Gentle yoga, tai chi",
                "duration": "20 minutes",
                "frequency": "3-4 days/week",
                "intensity": "Gentle"
            },
            "precautions": "Warm up 5-10 mins, cool down 5-10 mins, stop if chest pain"
        },
        "moderate": {
            "description": "Cardiac rehab exercise program",
            "target_weekly": "150-200 minutes cumulative",
            "aerobic": {
                "type": "Brisk walking, cycling, elliptical, swimming",
                "duration": "45-60 minutes",
                "frequency": "5 days/week",
                "intensity": "Moderate-vigorous (70-80% max HR)"
            },
            "resistance": {
                "type": "Moderate weights, machines",
                "duration": "30 minutes",
                "frequency": "2-3 days/week",
                "intensity": "Moderate (12-15 reps)"
            },
            "flexibility": {
                "type": "Regular yoga, stretching",
                "duration": "30 minutes",
                "frequency": "Daily",
                "intensity": "Moderate"
            },
            "precautions": "Monitor HR, stop if dizziness/chest pain, attend cardiac rehab"
        },
        "high": {
            "description": "Intensive supervised cardiac rehabilitation",
            "target_weekly": "200+ minutes with supervision",
            "aerobic": {
                "type": "Supervised treadmill, elliptical, cycling",
                "duration": "60 minutes",
                "frequency": "5-6 days/week",
                "intensity": "Monitored by professionals"
            },
            "resistance": {
                "type": "Supervised weight training",
                "duration": "45 minutes",
                "frequency": "3 days/week",
                "intensity": "Moderate-high (professional supervised)"
            },
            "flexibility": {
                "type": "Physical therapy, yoga",
                "duration": "30 minutes",
                "frequency": "Daily",
                "intensity": "Professional guidance"
            },
            "precautions": "MUST attend supervised cardiac center, HR/BP monitoring essential"
        },
        "critical": {
            "description": "POST-MI/STENT: Hospital-supervised rehabilitation only",
            "target_weekly": "As per cardiologist only",
            "aerobic": {
                "type": "Cardiac ICU then rehab center exercise",
                "duration": "Gradual, monitored increase",
                "frequency": "As approved by cardiologist",
                "intensity": "Very gentle initially, monitored"
            },
            "resistance": {
                "type": "NO resistance training for 6-8 weeks minimum",
                "duration": "N/A",
                "frequency": "N/A",
                "intensity": "N/A"
            },
            "flexibility": {
                "type": "Supervised physical therapy",
                "duration": "Daily short sessions",
                "frequency": "As prescribed",
                "intensity": "Very gentle"
            },
            "precautions": "LIFE-THREATENING: Only supervised hospital programs, continuous monitoring"
        }
    }
}  # Similar structure for other diseases...

# Add placeholders for other diseases
for disease in ["Hypertension", "Stroke Risk", "Obesity", "Thyroid Disorders", "PCOS", "Asthma", "Fatty Liver Disease"]:
    if disease not in EXERCISE_PLANS:
        EXERCISE_PLANS[disease] = {
            "low": {"description": "Light exercise plan"},
            "moderate": {"description": "Moderate exercise plan"},
            "high": {"description": "Intensive exercise plan"},
            "critical": {"description": "Medical supervision required"}
        }
