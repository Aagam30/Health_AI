# Medicine Database - Indian Medicines
MEDICINE_DATABASE = {
    "Type 2 Diabetes": {
        "low": [
            {"name": "Metformin 500mg", "dosage": "1 tablet twice daily", "timing": "Before meals", "precautions": "Avoid alcohol, drink plenty of water"},
            {"name": "Januvia (Sitagliptin) 50mg", "dosage": "1 tablet daily", "timing": "With or without food", "precautions": "Monitor kidney function"}
        ],
        "moderate": [
            {"name": "Metformin 1000mg", "dosage": "1 tablet twice daily", "timing": "Before meals", "precautions": "May cause GI upset"},
            {"name": "Glipizide 5mg", "dosage": "1 tablet daily", "timing": "30 mins before breakfast", "precautions": "Risk of low blood sugar"},
            {"name": "Pioglitazone 15mg", "dosage": "1 tablet daily", "timing": "Any time", "precautions": "Monitor weight gain"}
        ],
        "high": [
            {"name": "Metformin 1000mg + Glipizide 10mg", "dosage": "Combination therapy", "timing": "As directed", "precautions": "Regular monitoring required"},
            {"name": "Insulin Glargine 10 units", "dosage": "Once daily", "timing": "At bedtime", "precautions": "Check blood sugar regularly"},
            {"name": "DPP-4 Inhibitors", "dosage": "As per prescription", "timing": "With meals", "precautions": "Avoid in severe kidney disease"}
        ],
        "critical": [
            {"name": "Insulin Therapy (Mixed)", "dosage": "As per endocrinologist", "timing": "Multiple times daily", "precautions": "URGENT - consult doctor immediately"},
            {"name": "GLP-1 Agonists", "dosage": "Weekly injection", "timing": "Once weekly", "precautions": "Monitor for pancreatitis"},
            {"name": "SGLT2 Inhibitors", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Drink plenty of water"}
        ]
    },
    "Heart Disease": {
        "low": [
            {"name": "Aspirin 75mg", "dosage": "1 tablet daily", "timing": "After breakfast", "precautions": "May cause GI bleeding"},
            {"name": "Atorvastatin 10mg", "dosage": "1 tablet daily", "timing": "Evening", "precautions": "Avoid grapefruit juice"}
        ],
        "moderate": [
            {"name": "Aspirin 75mg + Atorvastatin 20mg", "dosage": "Combination", "timing": "As directed", "precautions": "Monitor liver function"},
            {"name": "Amlodipine 5mg", "dosage": "1 tablet daily", "timing": "Any time", "precautions": "Causes swollen ankles"},
            {"name": "Lisinopril 5mg", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Dry cough side effect"}
        ],
        "high": [
            {"name": "Dual antiplatelet therapy", "dosage": "Aspirin + Clopidogrel", "timing": "Daily", "precautions": "Bleeding risk"},
            {"name": "Beta-blockers (Metoprolol)", "dosage": "50mg twice daily", "timing": "With meals", "precautions": "May cause fatigue"},
            {"name": "ACE Inhibitors", "dosage": "As prescribed", "timing": "Morning", "precautions": "Monitor potassium levels"}
        ],
        "critical": [
            {"name": "Nitroglycerin spray", "dosage": "As needed", "timing": "When chest pain occurs", "precautions": "EMERGENCY - call 911"},
            {"name": "Heparin injection", "dosage": "As per cardiologist", "timing": "IV/SC", "precautions": "Hospital admission required"},
            {"name": "Statins + Multiple agents", "dosage": "High intensity therapy", "timing": "As directed", "precautions": "Regular monitoring mandatory"}
        ]
    },
    "Hypertension": {
        "low": [
            {"name": "Lisinopril 5mg", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Dry cough"},
            {"name": "Hydrochlorothiazide 12.5mg", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Increased urination"}
        ],
        "moderate": [
            {"name": "Amlodipine 5mg", "dosage": "1 tablet daily", "timing": "Any time", "precautions": "Ankle swelling"},
            {"name": "Metoprolol 50mg", "dosage": "1-2 tablets daily", "timing": "With food", "precautions": "May cause tiredness"},
            {"name": "Losartan 50mg", "dosage": "1 tablet daily", "timing": "Any time", "precautions": "Dizziness possible"}
        ],
        "high": [
            {"name": "Combination therapy", "dosage": "Multiple agents", "timing": "As directed", "precautions": "Blood pressure monitoring essential"},
            {"name": "Furosemide 40mg", "dosage": "1-2 tablets daily", "timing": "Morning", "precautions": "Dehydration risk"},
            {"name": "Spironolactone 25mg", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Monitor potassium"}
        ],
        "critical": [
            {"name": "Emergency IV medications", "dosage": "As per hospital", "timing": "Immediate", "precautions": "HOSPITALIZATION REQUIRED"},
            {"name": "Labetalol infusion", "dosage": "IV", "timing": "Continuous", "precautions": "ICU monitoring needed"},
            {"name": "Nitroprusside", "dosage": "IV infusion", "timing": "Continuous", "precautions": "Constant monitoring essential"}
        ]
    },
    "Stroke Risk": {
        "low": [
            {"name": "Aspirin 75mg", "dosage": "1 tablet daily", "timing": "After breakfast", "precautions": "May cause bleeding"},
            {"name": "Atorvastatin 20mg", "dosage": "1 tablet daily", "timing": "Evening", "precautions": "Avoid grapefruit"}
        ],
        "moderate": [
            {"name": "Clopidogrel 75mg", "dosage": "1 tablet daily", "timing": "With or without food", "precautions": "Increased bleeding risk"},
            {"name": "Ramipril 5mg", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Dry cough"},
            {"name": "Amlodipine 5mg", "dosage": "1 tablet daily", "timing": "Any time", "precautions": "May cause headache"}
        ],
        "high": [
            {"name": "Dual antiplatelet therapy", "dosage": "Aspirin + Clopidogrel", "timing": "Daily", "precautions": "High bleeding risk"},
            {"name": "Warfarin or DOAC", "dosage": "As per INR levels", "timing": "Daily", "precautions": "Regular INR monitoring"},
            {"name": "Intensive BP control", "dosage": "Multiple agents", "timing": "As directed", "precautions": "BP < 130/80 target"}
        ],
        "critical": [
            {"name": "Thrombolytic therapy", "dosage": "tPA injection", "timing": "Within 4.5 hours of onset", "precautions": "EMERGENCY - hospitalization"},
            {"name": "Anticoagulation therapy", "dosage": "Heparin/Warfarin", "timing": "IV/oral", "precautions": "ICU monitoring required"},
            {"name": "Comprehensive management", "dosage": "Multiple medications", "timing": "As per protocol", "precautions": "Neuro ICU admission essential"}
        ]
    },
    "Obesity": {
        "low": [
            {"name": "Lifestyle modifications", "dosage": "Primary treatment", "timing": "Ongoing", "precautions": "Diet + exercise"},
            {"name": "Vitamin D 2000 IU", "dosage": "1 tablet daily", "timing": "With breakfast", "precautions": "No major side effects"}
        ],
        "moderate": [
            {"name": "Metformin 500mg", "dosage": "1-2 tablets daily", "timing": "With meals", "precautions": "May help weight loss"},
            {"name": "Orlistat 120mg", "dosage": "1 capsule 3x daily", "timing": "With meals", "precautions": "GI side effects"},
            {"name": "Multivitamins", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Supports nutrient balance"}
        ],
        "high": [
            {"name": "Phentermine 37.5mg", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Stimulant effects, avoid at night"},
            {"name": "GLP-1 agonists", "dosage": "Weekly injection", "timing": "Once weekly", "precautions": "May cause nausea"},
            {"name": "Comprehensive monitoring", "dosage": "Multiple interventions", "timing": "Regular", "precautions": "Medical supervision needed"}
        ],
        "critical": [
            {"name": "Bariatric surgery consultation", "dosage": "Surgical intervention", "timing": "As planned", "precautions": "Surgical risks"},
            {"name": "Intensive medication therapy", "dosage": "Multiple drugs", "timing": "As directed", "precautions": "Regular monitoring essential"},
            {"name": "Behavioral therapy", "dosage": "Ongoing sessions", "timing": "Weekly", "precautions": "Professional counseling required"}
        ]
    },
    "Thyroid Disorders": {
        "low": [
            {"name": "Levothyroxine 25-50 mcg", "dosage": "1 tablet daily", "timing": "Morning on empty stomach", "precautions": "Wait 30 mins before eating"},
            {"name": "Regular monitoring", "dosage": "TSH checks every 6 months", "timing": "As per schedule", "precautions": "Consistent dosage important"}
        ],
        "moderate": [
            {"name": "Levothyroxine 75-100 mcg", "dosage": "1 tablet daily", "timing": "Morning before breakfast", "precautions": "Consistent timing important"},
            {"name": "Selenium supplement", "dosage": "200 mcg daily", "timing": "With lunch", "precautions": "Supports thyroid function"},
            {"name": "TSH monitoring", "dosage": "Blood test every 3 months", "timing": "Regular", "precautions": "Dose adjustments needed"}
        ],
        "high": [
            {"name": "Levothyroxine 150+ mcg", "dosage": "Higher doses", "timing": "Morning", "precautions": "Risk of hyperthyroidism"},
            {"name": "PTU or Methimazole", "dosage": "As per endocrinologist", "timing": "Multiple daily doses", "precautions": "If hyperthyroidism present"},
            {"name": "Beta-blockers", "dosage": "For symptom control", "timing": "As directed", "precautions": "Manages heart symptoms"}
        ],
        "critical": [
            {"name": "High-dose hormone therapy", "dosage": "As per specialist", "timing": "Multiple times daily", "precautions": "ICU monitoring if thyroid storm"},
            {"name": "Antithyroid drugs", "dosage": "Intensive therapy", "timing": "Frequent dosing", "precautions": "Risk of agranulocytosis"},
            {"name": "Emergency management", "dosage": "If thyroid crisis", "timing": "Immediate", "precautions": "Hospital admission required"}
        ]
    },
    "PCOS": {
        "low": [
            {"name": "Vitamin D3 2000 IU", "dosage": "1 tablet daily", "timing": "With breakfast", "precautions": "Often deficient in PCOS"},
            {"name": "Inositol supplement", "dosage": "2g twice daily", "timing": "With meals", "precautions": "Natural insulin sensitizer"}
        ],
        "moderate": [
            {"name": "Metformin 500mg", "dosage": "1-2 tablets twice daily", "timing": "With meals", "precautions": "Improves insulin resistance"},
            {"name": "Birth control pills", "dosage": "As per prescription", "timing": "Daily", "precautions": "Regulates periods"},
            {"name": "Spironolactone 50mg", "dosage": "1 tablet daily", "timing": "Morning", "precautions": "Anti-androgen effect"}
        ],
        "high": [
            {"name": "Metformin 1000mg", "dosage": "Twice daily", "timing": "With meals", "precautions": "GI side effects possible"},
            {"name": "Combination oral contraceptives", "dosage": "As directed", "timing": "Daily", "precautions": "Thrombosis risk"},
            {"name": "Gonadotropin therapy", "dosage": "If fertility issues", "timing": "As per protocol", "precautions": "Requires specialist monitoring"}
        ],
        "critical": [
            {"name": "Intensive hormone therapy", "dosage": "Multiple medications", "timing": "As per endocrinologist", "precautions": "Specialist care essential"},
            {"name": "Fertility treatments", "dosage": "IVF/assisted reproduction", "timing": "As planned", "precautions": "High cost, complex procedure"},
            {"name": "Comprehensive management", "dosage": "Multidisciplinary approach", "timing": "Ongoing", "precautions": "Regular monitoring with gynecologist"}
        ]
    },
    "Asthma": {
        "low": [
            {"name": "Salbutamol inhaler (rescue)", "dosage": "2 puffs as needed", "timing": "When breathless", "precautions": "Use only when needed"},
            {"name": "Vitamin D 1000 IU", "dosage": "1 tablet daily", "timing": "With breakfast", "precautions": "Supports immunity"}
        ],
        "moderate": [
            {"name": "Fluticasone propionate inhaler", "dosage": "2 puffs twice daily", "timing": "Morning & evening", "precautions": "Rinse mouth after use"},
            {"name": "Montelukast 10mg", "dosage": "1 tablet daily", "timing": "Evening", "precautions": "Improves breathing"},
            {"name": "Salbutamol rescue inhaler", "dosage": "2 puffs as needed", "timing": "When wheezy", "precautions": "If needed >2x/week, increase regular therapy"}
        ],
        "high": [
            {"name": "ICS + LABA combination", "dosage": "2 puffs twice daily", "timing": "Morning & evening", "precautions": "Regular use essential"},
            {"name": "Theophylline", "dosage": "200-300mg daily", "timing": "Once or twice daily", "precautions": "Monitor blood levels"},
            {"name": "Omalizumab injections", "dosage": "Monthly", "timing": "Subcutaneous", "precautions": "For allergic asthma"}
        ],
        "critical": [
            {"name": "Systemic corticosteroids", "dosage": "Prednisolone 40-60mg", "timing": "Daily", "precautions": "EMERGENCY - severe exacerbation"},
            {"name": "IV magnesium sulphate", "dosage": "2g IV", "timing": "Immediate", "precautions": "Acute attack - hospital"},
            {"name": "Oxygen therapy", "dosage": "As needed", "timing": "Continuous", "precautions": "ICU admission may be needed"}
        ]
    },
    "Fatty Liver Disease": {
        "low": [
            {"name": "Vitamin E 400 IU", "dosage": "1 tablet daily", "timing": "With meals", "precautions": "Antioxidant for liver"},
            {"name": "Silymarin (Milk Thistle)", "dosage": "150mg 3x daily", "timing": "With meals", "precautions": "Natural liver support"}
        ],
        "moderate": [
            {"name": "Pioglitazone 30mg", "dosage": "1 tablet daily", "timing": "Any time", "precautions": "Improves liver inflammation"},
            {"name": "Vitamin E 800 IU", "dosage": "1 tablet daily", "timing": "With meals", "precautions": "May increase bleeding risk"},
            {"name": "Ursodeoxycholic acid", "dosage": "250-500mg daily", "timing": "With meals", "precautions": "Protects liver cells"}
        ],
        "high": [
            {"name": "Combination therapy", "dosage": "Multiple agents", "timing": "As directed", "precautions": "Liver function monitoring needed"},
            {"name": "Pentoxifylline", "dosage": "400mg 3x daily", "timing": "With meals", "precautions": "Anti-inflammatory"},
            {"name": "Metformin 500mg", "dosage": "1-2 tablets daily", "timing": "With meals", "precautions": "If metabolic syndrome present"}
        ],
        "critical": [
            {"name": "Immunosuppressants", "dosage": "If autoimmune hepatitis", "timing": "As per hepatologist", "precautions": "Specialist consultation essential"},
            {"name": "Anti-viral therapy", "dosage": "If viral hepatitis", "timing": "Daily", "precautions": "Direct-acting antivirals"},
            {"name": "Liver transplant evaluation", "dosage": "If cirrhosis", "timing": "Urgent", "precautions": "Life-threatening condition"}
        ]
    }
}

# Drug Interactions to check
DRUG_INTERACTIONS = {
    "Warfarin": ["NSAIDs", "Aspirin", "Antibiotics", "Antifungals"],
    "Metformin": ["Contrast dye", "Alcohol", "Thiazide diuretics"],
    "ACE Inhibitors": ["NSAIDs", "Potassium supplements", "Diuretics"],
    "Statins": ["Grapefruit juice", "Fibrates", "Cyclosporine"]
}
