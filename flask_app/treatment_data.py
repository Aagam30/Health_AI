"""
treatment_data.py
=================
Curated treatment, medication, diet, exercise, lifestyle and red-flag data for
every disease the ML model can predict (41 conditions from the Kaggle
"Disease Prediction" dataset).

Information is general and educational only — never a substitute for a
qualified clinician. Dosages reflect typical adult OTC / first-line ranges and
should always be verified with a doctor or pharmacist.

Disease keys MUST exactly match the model's class labels.
"""

# A small helper so the same generic advice doesn't have to be repeated.
_GENERIC_LIFESTYLE = [
    "Stay well hydrated (2–3 L of water per day unless restricted).",
    "Get 7–8 hours of sleep nightly.",
    "Avoid smoking and limit alcohol intake.",
    "Manage stress with meditation or breathing exercises.",
]

_GENERIC_RED_FLAGS = [
    "Symptoms get worse or persist beyond 7 days.",
    "High fever (>39 °C / 102 °F) that does not come down with medication.",
    "Severe pain, breathlessness, confusion or fainting.",
]


TREATMENT_DATA = {
    # ------------------------------------------------------------------ Skin
    "Fungal infection": {
        "overview": "A skin infection caused by fungi such as dermatophytes, yeasts or moulds. Usually presents with itching, rash, scaly patches and discoloration.",
        "medicines": [
            {"name": "Clotrimazole 1% cream", "dose": "Apply to affected area twice daily for 2–4 weeks", "purpose": "Topical antifungal"},
            {"name": "Terbinafine 1% cream", "dose": "Apply once daily for 1–2 weeks", "purpose": "Topical antifungal"},
            {"name": "Fluconazole 150 mg", "dose": "1 tablet once weekly for 2–4 weeks (oral, doctor's advice)", "purpose": "Systemic antifungal for resistant cases"},
            {"name": "Ketoconazole shampoo 2%", "dose": "Use 2× per week on scalp / body fold areas", "purpose": "Reduces fungal load"},
        ],
        "diet": {
            "recommended": ["Yogurt with live cultures", "Garlic, ginger, turmeric", "Leafy greens", "Lean proteins", "Plenty of water"],
            "avoid": ["Refined sugar and sweets", "White bread / refined carbs", "Alcohol", "Mouldy or fermented foods"],
        },
        "exercise": ["Light cardio 20–30 min/day", "Avoid heavy sweating until rash heals", "Shower immediately after workouts and dry skin folds well"],
        "lifestyle": ["Wear loose, breathable cotton clothing", "Keep skin folds clean and dry", "Don't share towels, combs or footwear", "Wash bedding in hot water"],
        "when_to_see_doctor": ["Rash spreads rapidly or oozes pus", "No improvement after 2 weeks of OTC treatment", "Fever along with the rash"],
    },
    "Acne": {
        "overview": "Inflammatory skin condition caused by clogged hair follicles, bacteria (P. acnes), excess sebum and hormonal fluctuations.",
        "medicines": [
            {"name": "Benzoyl peroxide 2.5–5% gel", "dose": "Apply once daily at night", "purpose": "Kills bacteria, unclogs pores"},
            {"name": "Adapalene 0.1% gel", "dose": "Apply pea-sized at night", "purpose": "Topical retinoid – cell turnover"},
            {"name": "Clindamycin 1% lotion", "dose": "Apply twice daily", "purpose": "Topical antibiotic"},
            {"name": "Doxycycline 100 mg", "dose": "Once daily for 6–12 weeks (prescription)", "purpose": "Oral antibiotic for moderate-severe acne"},
        ],
        "diet": {
            "recommended": ["Whole grains", "Fruits and vegetables", "Omega-3 rich fish", "Green tea", "Zinc-rich foods (pumpkin seeds, lentils)"],
            "avoid": ["High-glycemic foods (white bread, sweets)", "Skim milk and dairy in excess", "Fried / oily fast food", "Whey protein"],
        },
        "exercise": ["Daily 30 min cardio improves circulation", "Wash face immediately after sweating"],
        "lifestyle": ["Wash face twice daily with a gentle cleanser", "Don't pick or squeeze pimples", "Use non-comedogenic, oil-free moisturizer + SPF 30+", "Change pillowcases weekly"],
        "when_to_see_doctor": ["Painful cystic acne", "Acne leaving scars", "No improvement after 8 weeks of consistent OTC care"],
    },
    "Psoriasis": {
        "overview": "Chronic autoimmune disease causing rapid skin-cell buildup, leading to red, scaly plaques – commonly on elbows, knees and scalp.",
        "medicines": [
            {"name": "Calcipotriol 0.005% ointment", "dose": "Apply twice daily", "purpose": "Vitamin D analog – slows skin growth"},
            {"name": "Betamethasone 0.05% cream", "dose": "Apply twice daily up to 2 weeks", "purpose": "Topical steroid – reduces inflammation"},
            {"name": "Coal tar shampoo", "dose": "2–3 times per week for scalp", "purpose": "Reduces scaling"},
            {"name": "Methotrexate 7.5–25 mg/week", "dose": "Once weekly oral (prescription only)", "purpose": "Systemic immunomodulator"},
        ],
        "diet": {
            "recommended": ["Fatty fish (salmon, sardines)", "Olive oil", "Leafy greens", "Berries", "Nuts and seeds"],
            "avoid": ["Red and processed meat", "Refined sugar", "Alcohol", "Gluten if sensitive"],
        },
        "exercise": ["Low-impact yoga or swimming", "30 min daily walking helps weight control"],
        "lifestyle": ["Moisturize daily with thick emollient", "Short lukewarm showers (not hot)", "Get 10–15 min controlled sun exposure", "Quit smoking"],
        "when_to_see_doctor": ["Joint pain (possible psoriatic arthritis)", "Plaques covering >10% of body", "Severe itching or signs of infection"],
    },
    "Impetigo": {
        "overview": "Highly contagious bacterial skin infection (mostly Staph. aureus or Strep. pyogenes) producing honey-coloured crusts, common in children.",
        "medicines": [
            {"name": "Mupirocin 2% ointment", "dose": "Apply 3× daily for 5–7 days", "purpose": "Topical antibiotic"},
            {"name": "Fusidic acid 2% cream", "dose": "Apply 3× daily for 7 days", "purpose": "Topical antibiotic"},
            {"name": "Cephalexin 500 mg", "dose": "4× daily for 7 days (oral, prescription)", "purpose": "Systemic antibiotic for widespread cases"},
        ],
        "diet": {
            "recommended": ["Vitamin C (citrus, peppers)", "Zinc (nuts, seeds)", "Garlic, ginger", "Yogurt"],
            "avoid": ["Sugary snacks that lower immunity"],
        },
        "exercise": ["Rest and avoid contact sports until lesions are crusted over"],
        "lifestyle": ["Wash hands frequently", "Trim nails short", "Don't share towels, clothes or razors", "Cover lesions with a loose dressing"],
        "when_to_see_doctor": ["Spreading rapidly or fever develops", "Lesions deeper than skin (red streaks)", "No improvement after 3 days of treatment"],
    },
    "Drug Reaction": {
        "overview": "Adverse skin / systemic reaction to a medication, ranging from mild rash to life-threatening conditions like Stevens-Johnson syndrome.",
        "medicines": [
            {"name": "Stop the suspected drug immediately", "dose": "—", "purpose": "Most important step"},
            {"name": "Cetirizine 10 mg", "dose": "1 tablet once daily", "purpose": "Antihistamine for itching"},
            {"name": "Hydrocortisone 1% cream", "dose": "Apply twice daily for localized rash", "purpose": "Reduces inflammation"},
            {"name": "Prednisolone 0.5–1 mg/kg/day", "dose": "Tapering oral course (prescription)", "purpose": "Severe systemic reactions"},
        ],
        "diet": {
            "recommended": ["Plenty of water", "Plain, easy-to-digest foods", "Anti-inflammatory foods (turmeric, ginger)"],
            "avoid": ["Any new foods until reaction settles", "Alcohol"],
        },
        "exercise": ["Rest until symptoms subside"],
        "lifestyle": ["Maintain a list of drugs causing reactions", "Wear a medical alert bracelet for severe allergies", "Always inform new doctors about your drug history"],
        "when_to_see_doctor": ["Difficulty breathing or facial swelling — call emergency", "Blistering of skin or mouth ulcers", "Fever with widespread rash"],
    },
    "Chicken pox": {
        "overview": "Highly contagious viral infection (varicella-zoster) causing an itchy, blister-like rash, fever and tiredness.",
        "medicines": [
            {"name": "Calamine lotion", "dose": "Apply 3–4× daily", "purpose": "Soothes itching"},
            {"name": "Cetirizine 10 mg", "dose": "Once daily", "purpose": "Antihistamine for itching"},
            {"name": "Paracetamol 500 mg", "dose": "Every 6 hours as needed (avoid aspirin)", "purpose": "Fever and pain"},
            {"name": "Acyclovir 800 mg", "dose": "5× daily for 7 days (within 24 h of rash, doctor's advice)", "purpose": "Antiviral for adults / high-risk patients"},
        ],
        "diet": {
            "recommended": ["Cool soft foods (yogurt, smoothies)", "Coconut water and ORS", "Fruits and vegetables for vitamin C"],
            "avoid": ["Spicy, salty or acidic foods (mouth sores)", "Hot beverages"],
        },
        "exercise": ["Rest at home until all blisters crust over"],
        "lifestyle": ["Cool oatmeal baths help itching", "Keep nails short to prevent scarring", "Stay isolated until lesions crust", "Wash bedding daily"],
        "when_to_see_doctor": ["Difficulty breathing or persistent vomiting", "Rash near eyes", "Fever above 39 °C lasting >4 days"],
    },
    # ----------------------------------------------------------- Allergy etc.
    "Allergy": {
        "overview": "Immune over-reaction to a normally harmless substance (pollen, dust, food, pet dander) causing sneezing, itching, watery eyes or rashes.",
        "medicines": [
            {"name": "Cetirizine 10 mg", "dose": "1 tablet once daily", "purpose": "Non-drowsy antihistamine"},
            {"name": "Loratadine 10 mg", "dose": "1 tablet once daily", "purpose": "Antihistamine"},
            {"name": "Fluticasone nasal spray 50 µg", "dose": "1–2 sprays per nostril daily", "purpose": "Allergic rhinitis"},
            {"name": "Montelukast 10 mg", "dose": "Once at bedtime (prescription)", "purpose": "Leukotriene receptor antagonist"},
        ],
        "diet": {
            "recommended": ["Vitamin-C rich fruits", "Quercetin (apples, onions)", "Local raw honey", "Green tea"],
            "avoid": ["Known trigger foods", "Alcohol (worsens histamine response)"],
        },
        "exercise": ["Indoor cardio when pollen is high", "Yoga and breathing exercises (pranayama)"],
        "lifestyle": ["Use HEPA filters at home", "Wash bedsheets weekly in hot water", "Shower after coming home to remove pollen", "Keep windows closed during high-pollen days"],
        "when_to_see_doctor": ["Throat tightness or difficulty breathing — emergency", "Allergies disrupt sleep or daily life", "OTC antihistamines don't help"],
    },
    "GERD": {
        "overview": "Gastro-oesophageal reflux disease – stomach acid leaks into the oesophagus, causing heartburn, regurgitation and chest discomfort.",
        "medicines": [
            {"name": "Pantoprazole 40 mg", "dose": "Once daily before breakfast for 4–8 weeks", "purpose": "Proton pump inhibitor (PPI)"},
            {"name": "Omeprazole 20 mg", "dose": "Once daily for 4–8 weeks", "purpose": "PPI"},
            {"name": "Ranitidine 150 mg / Famotidine 20 mg", "dose": "Twice daily", "purpose": "H2 blocker"},
            {"name": "Antacid (Magaldrate / Gaviscon)", "dose": "10 ml after meals and at bedtime", "purpose": "Quick symptom relief"},
        ],
        "diet": {
            "recommended": ["Oatmeal, bananas, melons", "Lean proteins", "Ginger tea", "Vegetables (non-acidic)", "Smaller, frequent meals"],
            "avoid": ["Spicy / fried food", "Coffee, chocolate, mint", "Citrus and tomato sauces", "Carbonated drinks", "Alcohol"],
        },
        "exercise": ["Walking 30 min after meals", "Avoid heavy lifting just after eating"],
        "lifestyle": ["Don't lie down for 2–3 hours after meals", "Raise head of bed by 6–8 inches", "Maintain healthy weight", "Quit smoking"],
        "when_to_see_doctor": ["Difficulty / pain when swallowing", "Vomiting blood or black stools", "Symptoms persist >2 weeks despite medication"],
    },
    "Chronic cholestasis": {
        "overview": "Reduced bile flow from the liver causing jaundice, dark urine, pale stools and intense itching.",
        "medicines": [
            {"name": "Ursodeoxycholic acid 13–15 mg/kg/day", "dose": "Divided doses (prescription)", "purpose": "Improves bile flow"},
            {"name": "Cholestyramine 4 g", "dose": "1–2× daily before meals", "purpose": "Relieves itching"},
            {"name": "Vitamin K, A, D, E supplements", "dose": "As prescribed", "purpose": "Replace fat-soluble vitamins lost due to malabsorption"},
            {"name": "Antihistamines (Hydroxyzine 25 mg)", "dose": "At night", "purpose": "Itch relief"},
        ],
        "diet": {
            "recommended": ["Low-fat foods", "Lean proteins (chicken, fish)", "Whole grains", "Plenty of fluids", "Steamed vegetables"],
            "avoid": ["Fried, fatty foods", "Alcohol (strict)", "Excess salt", "Raw shellfish"],
        },
        "exercise": ["Light walking, yoga"],
        "lifestyle": ["Cool baths for itching", "Avoid hepatotoxic drugs (paracetamol high doses, herbal supplements)", "Regular liver function monitoring"],
        "when_to_see_doctor": ["Worsening jaundice", "Severe abdominal pain", "Confusion or drowsiness"],
    },
    "Peptic ulcer diseae": {
        "overview": "Open sores on the lining of the stomach (gastric) or upper small intestine (duodenal), often caused by H. pylori infection or NSAIDs.",
        "medicines": [
            {"name": "Pantoprazole 40 mg", "dose": "Once daily for 4–8 weeks", "purpose": "PPI"},
            {"name": "Amoxicillin 1 g + Clarithromycin 500 mg", "dose": "Twice daily for 14 days (with PPI)", "purpose": "H. pylori eradication"},
            {"name": "Metronidazole 400 mg", "dose": "Twice daily 14 days (alternative)", "purpose": "H. pylori"},
            {"name": "Sucralfate 1 g", "dose": "4× daily before meals & bedtime", "purpose": "Coats and protects ulcer"},
        ],
        "diet": {
            "recommended": ["Bananas, apples, berries", "Yogurt and probiotics", "Oats and whole grains", "Lean proteins", "Cabbage juice"],
            "avoid": ["Spicy, fried foods", "Coffee, tea, alcohol", "NSAIDs (ibuprofen)", "Smoking"],
        },
        "exercise": ["Gentle walking; avoid intense exercise during acute pain"],
        "lifestyle": ["Eat small frequent meals", "Don't skip meals", "Manage stress", "Quit smoking"],
        "when_to_see_doctor": ["Vomiting blood or 'coffee-ground' material", "Black tarry stools", "Severe abdominal pain"],
    },
    "AIDS": {
        "overview": "Acquired Immunodeficiency Syndrome – advanced HIV infection that severely weakens the immune system.",
        "medicines": [
            {"name": "Antiretroviral therapy (ART) – Tenofovir + Lamivudine + Efavirenz", "dose": "Lifelong, daily (prescription)", "purpose": "Suppresses HIV replication"},
            {"name": "Co-trimoxazole DS", "dose": "1 tablet daily", "purpose": "Prophylaxis against opportunistic infections"},
            {"name": "Multivitamins, B-complex", "dose": "Daily", "purpose": "Nutritional support"},
        ],
        "diet": {
            "recommended": ["High-calorie, high-protein meals", "Fruits and vegetables", "Whole grains", "Lean meats / lentils", "Probiotics (yogurt)"],
            "avoid": ["Raw / undercooked meat & eggs", "Unpasteurised dairy", "Tap water in unsafe areas", "Alcohol"],
        },
        "exercise": ["Moderate aerobic exercise 30 min, 3–5×/week", "Resistance training 2×/week to maintain muscle"],
        "lifestyle": ["Strict adherence to ART", "Practice safe sex (condoms)", "Never share needles / razors", "Get vaccinated (flu, pneumococcal, HBV)"],
        "when_to_see_doctor": ["Persistent fever, weight loss, night sweats", "New skin lesions or oral thrush", "Diarrhoea lasting >2 weeks"],
    },
    "Diabetes": {
        "overview": "Chronic condition where blood sugar levels are persistently high due to inadequate insulin production or insulin resistance.",
        "medicines": [
            {"name": "Metformin 500–1000 mg", "dose": "Twice daily with meals", "purpose": "First-line oral hypoglycaemic"},
            {"name": "Glimepiride 1–4 mg", "dose": "Once daily before breakfast", "purpose": "Sulfonylurea – stimulates insulin"},
            {"name": "Sitagliptin 100 mg", "dose": "Once daily", "purpose": "DPP-4 inhibitor"},
            {"name": "Insulin (Glargine / NovoMix)", "dose": "Subcutaneous, doctor-prescribed dose", "purpose": "When oral agents are insufficient"},
        ],
        "diet": {
            "recommended": ["Whole grains (oats, brown rice, millets)", "Leafy greens, broccoli", "Beans, lentils", "Nuts, seeds", "Berries, apples"],
            "avoid": ["Sugary drinks, sweets", "White rice, white bread", "Fried food", "Alcohol", "Processed snacks"],
        },
        "exercise": ["30 min brisk walk daily", "Strength training 2–3×/week", "Yoga – Vajrasana, Suryanamaskar"],
        "lifestyle": ["Check blood sugar regularly", "Inspect feet daily for wounds", "Annual eye and kidney checks", "Maintain healthy weight"],
        "when_to_see_doctor": ["Fasting sugar consistently >180 mg/dL", "Frequent infections / slow-healing wounds", "Vision changes, numbness in feet", "Fruity breath or vomiting (DKA emergency)"],
    },
    "Gastroenteritis": {
        "overview": "Inflammation of the stomach and intestines, usually due to viral, bacterial or parasitic infection — causing diarrhoea, vomiting and cramps.",
        "medicines": [
            {"name": "Oral Rehydration Solution (ORS)", "dose": "After each loose stool", "purpose": "Fluid + electrolyte replacement"},
            {"name": "Loperamide 2 mg", "dose": "After each loose stool, max 8 mg/day (avoid in bloody diarrhoea)", "purpose": "Anti-diarrheal"},
            {"name": "Ondansetron 4–8 mg", "dose": "Every 8 h for vomiting", "purpose": "Anti-emetic"},
            {"name": "Ofloxacin 200 mg or Azithromycin 500 mg", "dose": "Twice / once daily 3 days (prescription if bacterial)", "purpose": "Antibiotic"},
            {"name": "Probiotics (Saccharomyces / Lactobacillus)", "dose": "Twice daily", "purpose": "Restores gut flora"},
        ],
        "diet": {
            "recommended": ["BRAT diet – Banana, Rice, Apple sauce, Toast", "Clear soups, coconut water", "Boiled potatoes", "Yogurt"],
            "avoid": ["Dairy (other than yogurt) for 1–2 days", "Fatty / fried food", "Caffeine, alcohol", "Spicy food"],
        },
        "exercise": ["Rest until fully recovered"],
        "lifestyle": ["Wash hands often", "Drink only boiled / bottled water when travelling", "Avoid raw / street food during outbreaks"],
        "when_to_see_doctor": ["Signs of dehydration (dizziness, very dark urine)", "Blood in stools", "Symptoms >3 days or high fever"],
    },
    "Bronchial Asthma": {
        "overview": "Chronic airway inflammation causing wheezing, shortness of breath, chest tightness and cough — triggered by allergens, exercise or cold air.",
        "medicines": [
            {"name": "Salbutamol inhaler 100 µg", "dose": "1–2 puffs as needed (rescue)", "purpose": "Short-acting bronchodilator"},
            {"name": "Budesonide inhaler 200 µg", "dose": "1–2 puffs twice daily", "purpose": "Inhaled corticosteroid (controller)"},
            {"name": "Formoterol + Budesonide (Symbicort)", "dose": "1–2 puffs twice daily", "purpose": "Long-acting bronchodilator + steroid"},
            {"name": "Montelukast 10 mg", "dose": "Once at bedtime", "purpose": "Leukotriene antagonist"},
        ],
        "diet": {
            "recommended": ["Omega-3 rich fish", "Fruits & vegetables (vit. C, E)", "Nuts and seeds (magnesium)", "Ginger, turmeric"],
            "avoid": ["Sulfite-rich foods (wine, dried fruits)", "Cold drinks", "Known food allergens"],
        },
        "exercise": ["Swimming, walking, yoga (good for asthmatics)", "Use inhaler 15 min before exercise if needed"],
        "lifestyle": ["Avoid smoke, pollution and known triggers", "Use mattress / pillow covers for dust mites", "Get annual flu vaccine", "Carry rescue inhaler at all times"],
        "when_to_see_doctor": ["Inhaler not relieving symptoms", "Speaking in single words / blue lips — emergency", "Night-time attacks > once a week"],
    },
    # ------------------------------------------------ Hypertension / Cardiac
    "Hypertension": {
        "overview": "Persistently elevated blood pressure (≥140/90 mmHg) — a major risk factor for heart attack, stroke and kidney disease.",
        "medicines": [
            {"name": "Amlodipine 5–10 mg", "dose": "Once daily", "purpose": "Calcium channel blocker"},
            {"name": "Telmisartan 40–80 mg", "dose": "Once daily", "purpose": "ARB"},
            {"name": "Hydrochlorothiazide 12.5 mg", "dose": "Once in the morning", "purpose": "Diuretic"},
            {"name": "Metoprolol 25–100 mg", "dose": "Twice daily", "purpose": "Beta-blocker"},
        ],
        "diet": {
            "recommended": ["DASH diet — fruits, vegetables, whole grains", "Low-fat dairy", "Fish (salmon, mackerel)", "Beans, nuts, seeds", "Potassium-rich foods (banana, spinach)"],
            "avoid": ["Salt > 5 g/day", "Pickles, papad, processed meats", "Fried & junk food", "Alcohol > 2 drinks/day", "Caffeine excess"],
        },
        "exercise": ["Brisk walking 30 min × 5 days/week", "Cycling, swimming", "Yoga – Shavasana, Anulom-Vilom"],
        "lifestyle": ["Home BP monitoring", "Maintain BMI 18.5–24.9", "Stop smoking", "Limit alcohol", "Manage stress"],
        "when_to_see_doctor": ["BP > 180/120 mmHg — emergency", "Severe headache, chest pain or vision changes", "Numbness, weakness on one side"],
    },
    "Heart attack": {
        "overview": "Myocardial infarction — blockage of blood flow to the heart muscle. A medical emergency requiring immediate hospital care.",
        "medicines": [
            {"name": "Aspirin 300 mg", "dose": "Chew immediately at first sign", "purpose": "Antiplatelet — emergency"},
            {"name": "Clopidogrel 75 mg", "dose": "Loading dose then once daily", "purpose": "Antiplatelet"},
            {"name": "Atorvastatin 40–80 mg", "dose": "Once at night", "purpose": "Lowers cholesterol"},
            {"name": "Metoprolol / Bisoprolol", "dose": "As prescribed", "purpose": "Beta-blocker reduces cardiac workload"},
            {"name": "Ramipril / Enalapril", "dose": "Once daily", "purpose": "ACE inhibitor — protects heart"},
            {"name": "Sublingual GTN 0.5 mg", "dose": "Under tongue when chest pain starts", "purpose": "Relieves angina"},
        ],
        "diet": {
            "recommended": ["Mediterranean diet", "Oats, whole grains", "Fatty fish (salmon, sardines)", "Olive oil, nuts", "Fruits & vegetables"],
            "avoid": ["Trans fats / fried food", "Red & processed meat", "Sugary drinks", "Excess salt", "Alcohol > 1 drink/day"],
        },
        "exercise": ["Cardiac rehabilitation program (supervised)", "After clearance: walk 30 min daily, gradually progress"],
        "lifestyle": ["Stop smoking immediately", "Take all medications lifelong", "Control BP, sugar and cholesterol", "Stress management"],
        "when_to_see_doctor": ["Chest pain / pressure lasting >5 min — call emergency immediately", "Shortness of breath at rest", "Cold sweats, nausea, jaw / arm pain"],
    },
    "Hypoglycemia": {
        "overview": "Low blood glucose (<70 mg/dL), usually a complication of diabetes treatment — causing trembling, sweating, hunger and confusion.",
        "medicines": [
            {"name": "15 g fast carbohydrate (3 glucose tablets / 4 oz juice / 1 tbsp honey)", "dose": "Take immediately, recheck sugar in 15 min, repeat if still low", "purpose": "Immediate sugar correction (15-15 rule)"},
            {"name": "Glucagon 1 mg IM", "dose": "Emergency injection if unconscious", "purpose": "Severe hypoglycaemia"},
            {"name": "Adjust diabetes medication doses", "dose": "Per doctor", "purpose": "Prevent recurrence"},
        ],
        "diet": {
            "recommended": ["Regular small meals every 3–4 h", "Complex carbs + protein at each meal", "Carry glucose / juice always"],
            "avoid": ["Skipping meals", "Excess alcohol on empty stomach"],
        },
        "exercise": ["Check sugar before, during and after exercise", "Carry quick sugar source"],
        "lifestyle": ["Wear medical ID bracelet", "Educate family on glucagon use", "Keep glucose at bedside if night-time hypos"],
        "when_to_see_doctor": ["Frequent hypos (>2/week)", "Unconsciousness or seizures", "Hypos without warning symptoms"],
    },
    # --------------------------------------------------- Neuro & Locomotor
    "Migraine": {
        "overview": "Recurrent throbbing headache, often one-sided, with nausea, vomiting and sensitivity to light or sound.",
        "medicines": [
            {"name": "Paracetamol 1000 mg or Ibuprofen 400 mg", "dose": "At onset of headache", "purpose": "Mild–moderate attacks"},
            {"name": "Sumatriptan 50–100 mg", "dose": "At onset, may repeat after 2 h", "purpose": "Triptan – moderate–severe attacks"},
            {"name": "Domperidone 10 mg", "dose": "Before triptan / NSAID", "purpose": "Anti-emetic, improves absorption"},
            {"name": "Propranolol 40–80 mg", "dose": "Daily preventive (if >4 attacks/month)", "purpose": "Beta-blocker prophylaxis"},
            {"name": "Topiramate 25–100 mg", "dose": "Daily preventive", "purpose": "Reduces frequency"},
        ],
        "diet": {
            "recommended": ["Magnesium-rich foods (spinach, almonds)", "Plenty of water", "Regular meals", "Riboflavin (B2) – eggs, dairy"],
            "avoid": ["Aged cheese, processed meats", "MSG, artificial sweeteners", "Red wine, chocolate", "Caffeine excess and withdrawal"],
        },
        "exercise": ["Regular moderate aerobic exercise 30 min × 3–5/week", "Yoga and meditation"],
        "lifestyle": ["Keep a headache diary to identify triggers", "Maintain consistent sleep schedule", "Manage stress", "Avoid skipping meals"],
        "when_to_see_doctor": ["Sudden worst-ever headache — emergency", "Headache with fever, stiff neck or rash", "New onset after age 50", "Weakness, vision loss or difficulty speaking"],
    },
    "Cervical spondylosis": {
        "overview": "Age-related wear and tear of cervical (neck) spine causing pain, stiffness and sometimes nerve compression.",
        "medicines": [
            {"name": "Diclofenac 50 mg", "dose": "Twice daily after meals (short term)", "purpose": "NSAID for pain & inflammation"},
            {"name": "Paracetamol 650 mg", "dose": "3× daily", "purpose": "Pain relief"},
            {"name": "Tizanidine 2 mg / Thiocolchicoside 4 mg", "dose": "Twice daily for 5 days", "purpose": "Muscle relaxant"},
            {"name": "Methylcobalamin 1500 µg", "dose": "Once daily", "purpose": "Nerve support"},
            {"name": "Capsaicin 0.025% gel", "dose": "Apply to neck 3–4× daily", "purpose": "Topical analgesic"},
        ],
        "diet": {
            "recommended": ["Calcium (milk, ragi)", "Vitamin D (eggs, sunlight)", "Magnesium (nuts)", "Omega-3 fish oils", "Plenty of water"],
            "avoid": ["Excess caffeine", "Smoking (delays disc healing)"],
        },
        "exercise": ["Neck isometric exercises", "Chin tucks, shoulder rolls", "Yoga – Bhujangasana, Marjarasana", "Avoid heavy weights overhead"],
        "lifestyle": ["Maintain good posture, keep screens at eye level", "Use a thin firm pillow", "Take breaks from desk work every 30 min", "Apply hot fomentation / cold packs"],
        "when_to_see_doctor": ["Numbness or weakness in arms / hands", "Loss of bladder / bowel control — emergency", "Severe unrelenting pain"],
    },
    "Paralysis (brain hemorrhage)": {
        "overview": "Bleeding inside or around the brain that damages tissue, often resulting in weakness, paralysis, speech difficulty or coma. A neurological emergency.",
        "medicines": [
            {"name": "Hospital admission – stabilise BP, ICP and breathing", "dose": "Acute care", "purpose": "Life-saving"},
            {"name": "Mannitol 20%", "dose": "IV as prescribed", "purpose": "Reduces brain swelling"},
            {"name": "Phenytoin / Levetiracetam", "dose": "Per neurologist", "purpose": "Seizure prophylaxis"},
            {"name": "Antihypertensives (Labetalol IV)", "dose": "Tightly controlled", "purpose": "BP control"},
            {"name": "Physiotherapy + speech / occupational therapy", "dose": "Long-term rehabilitation", "purpose": "Functional recovery"},
        ],
        "diet": {
            "recommended": ["Soft, easy-to-swallow foods", "Adequate protein for healing", "Fruits, vegetables, whole grains", "Low salt"],
            "avoid": ["High salt and saturated fats", "Alcohol", "Smoking"],
        },
        "exercise": ["Supervised physiotherapy daily", "Range-of-motion exercises", "Gradual mobilisation as advised"],
        "lifestyle": ["Strict BP control lifelong", "Treat diabetes and cholesterol aggressively", "No tobacco or excess alcohol"],
        "when_to_see_doctor": ["Sudden weakness on one side, drooping face, slurred speech (FAST) — call emergency"],
    },
    "(vertigo) Paroymsal  Positional Vertigo": {
        "overview": "Benign Paroxysmal Positional Vertigo (BPPV) — brief episodes of intense dizziness triggered by head position changes, due to displaced inner-ear crystals.",
        "medicines": [
            {"name": "Betahistine 16 mg", "dose": "3× daily for 2–4 weeks", "purpose": "Improves inner-ear circulation"},
            {"name": "Cinnarizine 25 mg", "dose": "3× daily", "purpose": "Vestibular sedative"},
            {"name": "Prochlorperazine 5 mg", "dose": "Up to 3× daily for severe nausea", "purpose": "Anti-emetic"},
        ],
        "diet": {
            "recommended": ["Plenty of water", "Low-salt diet (especially if Meniere's)", "Ginger tea for nausea"],
            "avoid": ["Excess caffeine and alcohol", "Smoking"],
        },
        "exercise": ["Epley manoeuvre (under physio guidance)", "Brandt-Daroff exercises 2–3 sets daily", "Vestibular rehabilitation"],
        "lifestyle": ["Sit up slowly from bed", "Avoid sudden head movements", "Sleep slightly propped up", "Use night light to prevent falls"],
        "when_to_see_doctor": ["Vertigo with severe headache, weakness or vision loss", "Hearing loss in one ear", "Episodes lasting >24 h"],
    },
    "Osteoarthristis": {
        "overview": "Degenerative joint disease — cartilage wears away causing pain, stiffness and reduced mobility, especially in knees, hips and hands.",
        "medicines": [
            {"name": "Paracetamol 1 g", "dose": "Up to 3× daily", "purpose": "First-line analgesic"},
            {"name": "Diclofenac 50 mg / Etoricoxib 60 mg", "dose": "Twice / once daily after meals", "purpose": "NSAID — short-term flares"},
            {"name": "Glucosamine + Chondroitin", "dose": "1500 / 1200 mg daily", "purpose": "Cartilage support (modest evidence)"},
            {"name": "Diclofenac 1% gel", "dose": "Apply 3–4× daily", "purpose": "Topical pain relief"},
            {"name": "Intra-articular hyaluronic acid / steroid", "dose": "By orthopaedist", "purpose": "Severe joint pain"},
        ],
        "diet": {
            "recommended": ["Anti-inflammatory foods (turmeric, ginger, olive oil)", "Fatty fish", "Berries", "Nuts and seeds", "Plenty of water"],
            "avoid": ["Refined sugar", "Trans fats", "Excess red meat", "Alcohol"],
        },
        "exercise": ["Low-impact: swimming, cycling, walking", "Quadriceps strengthening for knee OA", "Tai chi, yoga"],
        "lifestyle": ["Maintain healthy weight (each kg lost = 4 kg less knee load)", "Use supportive footwear", "Hot/cold packs for stiffness", "Use walking aids if needed"],
        "when_to_see_doctor": ["Joint locks or gives way", "Severe pain not relieved by medication", "Marked deformity"],
    },
    "Arthritis": {
        "overview": "General term for joint inflammation — includes rheumatoid, osteo and gouty arthritis. Symptoms: pain, swelling, warmth and stiffness in joints.",
        "medicines": [
            {"name": "Ibuprofen 400 mg / Naproxen 500 mg", "dose": "Twice daily after meals", "purpose": "NSAID"},
            {"name": "Methotrexate 7.5–25 mg/week", "dose": "Oral / SC weekly (rheumatologist)", "purpose": "DMARD for rheumatoid arthritis"},
            {"name": "Hydroxychloroquine 200–400 mg", "dose": "Once daily", "purpose": "DMARD"},
            {"name": "Prednisolone 5–10 mg", "dose": "Short course in flares", "purpose": "Steroid"},
            {"name": "Folic acid 5 mg", "dose": "Weekly with methotrexate", "purpose": "Reduces side effects"},
        ],
        "diet": {
            "recommended": ["Mediterranean diet", "Omega-3 fish, flaxseed", "Turmeric, ginger", "Berries, leafy greens"],
            "avoid": ["Red meat in excess", "Refined sugar", "Alcohol", "Processed food"],
        },
        "exercise": ["Range-of-motion exercises daily", "Swimming, water aerobics", "Strength training 2×/week", "Yoga, tai chi"],
        "lifestyle": ["Maintain healthy weight", "Heat for stiffness, ice for swelling", "Joint protection techniques", "Adequate rest"],
        "when_to_see_doctor": ["Severe swelling, redness or fever in a joint", "Sudden inability to move joint", "Joint deformity progressing"],
    },
    # ------------------------------------------------------- Liver / Hepatitis
    "Jaundice": {
        "overview": "Yellow discolouration of skin and eyes due to elevated bilirubin — usually a sign of liver, bile duct or red blood cell disorders.",
        "medicines": [
            {"name": "Treat the underlying cause (viral hepatitis, gallstones, haemolysis)", "dose": "Per diagnosis", "purpose": "Specific treatment"},
            {"name": "Ursodeoxycholic acid 300 mg", "dose": "2–3× daily", "purpose": "If cholestatic"},
            {"name": "Vitamin K 10 mg", "dose": "Once daily for 3 days (if deficiency)", "purpose": "Bleeding risk"},
        ],
        "diet": {
            "recommended": ["Plenty of fluids (8–10 glasses/day)", "Fresh fruits (papaya, sugarcane juice)", "Whole grains", "Lean proteins (boiled chicken, fish, dal)"],
            "avoid": ["Alcohol (strict)", "Fried & oily food", "Raw shellfish", "OTC paracetamol in high doses"],
        },
        "exercise": ["Rest during acute phase", "Gentle walking once recovering"],
        "lifestyle": ["Avoid hepatotoxic drugs and herbs", "Get vaccinated against Hepatitis A & B", "Practice safe sex and don't share needles"],
        "when_to_see_doctor": ["Bleeding gums, easy bruising", "Confusion or drowsiness", "Severe abdominal pain"],
    },
    "hepatitis A": {
        "overview": "Viral liver infection spread through contaminated food and water. Usually self-limited within 4–6 weeks.",
        "medicines": [
            {"name": "Supportive care – no specific antiviral", "dose": "—", "purpose": "Most cases resolve on their own"},
            {"name": "Paracetamol (limited dose)", "dose": "≤2 g/day", "purpose": "Fever – AVOID NSAIDs"},
            {"name": "Anti-emetics (Ondansetron 4 mg)", "dose": "As needed", "purpose": "Nausea"},
            {"name": "Hepatitis A vaccine (post-exposure)", "dose": "Single dose", "purpose": "Contacts within 14 days"},
        ],
        "diet": {
            "recommended": ["High calorie, high carbohydrate", "Rice, dal, khichdi, fruits", "Coconut water, lots of fluids", "Lean proteins"],
            "avoid": ["Alcohol absolutely", "Fried, oily, spicy food", "Raw seafood"],
        },
        "exercise": ["Bed rest until liver enzymes normalise", "Gradual return to activity"],
        "lifestyle": ["Strict hand hygiene", "Drink boiled / bottled water", "Avoid shared utensils until non-infectious"],
        "when_to_see_doctor": ["Persistent vomiting, severe weakness", "Bleeding tendencies", "Drowsiness or confusion (acute liver failure)"],
    },
    "Hepatitis B": {
        "overview": "Viral liver infection (HBV) transmitted via blood, sex and mother-to-child. Can become chronic and lead to cirrhosis or liver cancer.",
        "medicines": [
            {"name": "Tenofovir 300 mg", "dose": "Once daily (chronic HBV)", "purpose": "First-line antiviral"},
            {"name": "Entecavir 0.5 mg", "dose": "Once daily on empty stomach", "purpose": "Antiviral"},
            {"name": "Pegylated interferon-alpha", "dose": "Weekly subcutaneous (selected patients)", "purpose": "Immune modulation"},
            {"name": "HBV vaccine (3-dose schedule)", "dose": "0, 1, 6 months", "purpose": "Prevention"},
        ],
        "diet": {
            "recommended": ["Balanced diet, adequate protein", "Plenty of water", "Fruits and vegetables", "Whole grains"],
            "avoid": ["Alcohol", "Hepatotoxic drugs / herbal supplements", "Raw shellfish"],
        },
        "exercise": ["Regular moderate exercise unless decompensated"],
        "lifestyle": ["Don't share needles, razors or toothbrushes", "Practice safe sex", "Inform sexual contacts and household for vaccination", "6-monthly liver scans + AFP if chronic"],
        "when_to_see_doctor": ["Worsening jaundice", "Abdominal swelling", "Vomiting blood"],
    },
    "Hepatitis C": {
        "overview": "Blood-borne viral infection (HCV). Often asymptomatic but can lead to chronic hepatitis, cirrhosis and hepatocellular carcinoma. Now curable in most cases.",
        "medicines": [
            {"name": "Sofosbuvir + Velpatasvir 400/100 mg", "dose": "Once daily for 12 weeks (DAA)", "purpose": "Pan-genotypic cure (>95%)"},
            {"name": "Sofosbuvir + Daclatasvir", "dose": "Once daily for 12 weeks", "purpose": "Alternative DAA"},
            {"name": "Ribavirin", "dose": "Weight-based, in selected cases", "purpose": "Adjunctive"},
        ],
        "diet": {
            "recommended": ["Mediterranean / liver-friendly diet", "Plenty of water", "Lean proteins", "Whole grains"],
            "avoid": ["Alcohol (strict)", "Iron supplements unless prescribed", "High-fat & sugary foods"],
        },
        "exercise": ["Regular moderate exercise"],
        "lifestyle": ["Don't share needles or razors", "Get HAV / HBV vaccination", "Tested partners and household"],
        "when_to_see_doctor": ["Signs of advanced liver disease (ascites, jaundice, confusion)"],
    },
    "Hepatitis D": {
        "overview": "Hepatitis D virus only infects people already infected with Hepatitis B. Causes more severe and rapidly progressive liver disease.",
        "medicines": [
            {"name": "Pegylated interferon-alpha 180 µg", "dose": "Weekly SC for 48 weeks", "purpose": "Only proven therapy"},
            {"name": "Bulevirtide 2 mg", "dose": "Daily SC (where available)", "purpose": "New entry inhibitor"},
            {"name": "Treat coexisting HBV (Tenofovir / Entecavir)", "dose": "Per HBV protocol", "purpose": "Suppress HBV"},
        ],
        "diet": {
            "recommended": ["Balanced low-fat diet", "Plenty of fluids", "Adequate protein"],
            "avoid": ["Alcohol", "Hepatotoxic drugs", "Raw shellfish"],
        },
        "exercise": ["Light to moderate exercise as tolerated"],
        "lifestyle": ["HBV vaccination prevents HDV (since HDV needs HBV)", "Avoid needle sharing", "Safe sex practices"],
        "when_to_see_doctor": ["Worsening jaundice or ascites", "Confusion (encephalopathy)"],
    },
    "Hepatitis E": {
        "overview": "Waterborne viral hepatitis, similar to HAV. Usually self-limited but very dangerous in pregnancy.",
        "medicines": [
            {"name": "Supportive care", "dose": "—", "purpose": "Self-limited in most"},
            {"name": "Ribavirin (chronic / immunocompromised)", "dose": "Per specialist", "purpose": "Reduces viral load"},
            {"name": "Anti-emetics, IV fluids", "dose": "As needed", "purpose": "Symptomatic"},
        ],
        "diet": {
            "recommended": ["High-calorie, high-carb meals", "Plenty of fluids", "Easily digestible foods"],
            "avoid": ["Alcohol", "Raw / undercooked pork & shellfish", "Untreated water"],
        },
        "exercise": ["Rest until recovery"],
        "lifestyle": ["Drink only boiled / bottled water", "Wash hands carefully", "Pregnant women must avoid travel to endemic areas"],
        "when_to_see_doctor": ["Pregnant women with HEV — urgent care", "Signs of liver failure (drowsiness, bleeding)"],
    },
    "Alcoholic hepatitis": {
        "overview": "Liver inflammation caused by excessive alcohol intake. Symptoms include jaundice, fever, abdominal pain and tender liver.",
        "medicines": [
            {"name": "Stop alcohol immediately and permanently", "dose": "—", "purpose": "Single most important step"},
            {"name": "Prednisolone 40 mg/day for 28 days", "dose": "If severe (Maddrey ≥32)", "purpose": "Reduces mortality"},
            {"name": "Pentoxifylline 400 mg", "dose": "3× daily for 4 weeks", "purpose": "Alternative when steroids contraindicated"},
            {"name": "Thiamine 100 mg + multivitamins", "dose": "Daily", "purpose": "Prevent Wernicke encephalopathy"},
            {"name": "N-acetylcysteine", "dose": "IV as adjunct", "purpose": "May improve survival"},
        ],
        "diet": {
            "recommended": ["High-protein, high-calorie meals", "Frequent small meals + bedtime snack", "Multivitamin & B-complex", "Plenty of fluids"],
            "avoid": ["Alcohol — absolute and lifelong", "High-salt food (if ascites)", "Raw shellfish"],
        },
        "exercise": ["Moderate exercise once stable"],
        "lifestyle": ["Join an alcohol cessation / support program", "Get HAV / HBV vaccination", "Regular liver follow-ups"],
        "when_to_see_doctor": ["Vomiting blood / black stools", "Confusion or extreme drowsiness", "Worsening jaundice or swelling"],
    },
    # -------------------------------------------------------- Infectious
    "Tuberculosis": {
        "overview": "Bacterial infection by Mycobacterium tuberculosis, primarily affecting lungs. Spread via airborne droplets. Curable with strict 6-month therapy.",
        "medicines": [
            {"name": "Intensive phase (2 months): Isoniazid + Rifampicin + Pyrazinamide + Ethambutol (HRZE)", "dose": "Weight-based, daily", "purpose": "Kill active bacteria"},
            {"name": "Continuation phase (4 months): Isoniazid + Rifampicin (HR)", "dose": "Daily", "purpose": "Eliminate persisters"},
            {"name": "Pyridoxine (Vit B6) 10 mg", "dose": "Daily with INH", "purpose": "Prevent neuropathy"},
            {"name": "Directly Observed Therapy (DOTS)", "dose": "Through public health system", "purpose": "Adherence"},
        ],
        "diet": {
            "recommended": ["High-calorie, high-protein diet", "Eggs, milk, paneer, lean meats, dal", "Fruits and vegetables", "Plenty of fluids"],
            "avoid": ["Alcohol (with anti-TB drugs)", "Smoking", "Junk food"],
        },
        "exercise": ["Rest during initial intensive phase", "Gradual return to normal activity"],
        "lifestyle": ["Cover mouth when coughing, use mask in early weeks", "Open ventilation at home", "Screen close contacts", "Complete the FULL 6-month course even if better"],
        "when_to_see_doctor": ["Coughing blood (haemoptysis)", "Severe weight loss or breathlessness", "Drug side effects: yellow eyes, vision changes, tingling"],
    },
    "Pneumonia": {
        "overview": "Infection of lung tissue (bacterial, viral or fungal) causing fever, cough with sputum, chest pain and breathlessness.",
        "medicines": [
            {"name": "Amoxicillin 500–1000 mg", "dose": "3× daily for 5–7 days (mild CAP)", "purpose": "First-line antibiotic"},
            {"name": "Azithromycin 500 mg", "dose": "Once daily for 3–5 days", "purpose": "Atypical organisms"},
            {"name": "Levofloxacin 750 mg", "dose": "Once daily for 5 days", "purpose": "Severe CAP / penicillin allergy"},
            {"name": "Paracetamol 650 mg", "dose": "3–4× daily", "purpose": "Fever & pain"},
            {"name": "Salbutamol nebuliser", "dose": "As needed for wheeze", "purpose": "Bronchospasm"},
        ],
        "diet": {
            "recommended": ["Plenty of warm fluids", "Soups and broths", "Fruits high in vitamin C", "Easy-to-digest meals"],
            "avoid": ["Cold drinks", "Smoking", "Alcohol"],
        },
        "exercise": ["Bed rest in acute phase", "Deep breathing & incentive spirometry", "Gradual mobilisation"],
        "lifestyle": ["Annual flu and pneumococcal vaccines (especially >65 y, chronic illness)", "Quit smoking", "Maintain hand hygiene"],
        "when_to_see_doctor": ["Severe breathlessness / blue lips — emergency", "Confusion or low BP", "High fever not improving in 48–72 h"],
    },
    "Common Cold": {
        "overview": "Mild viral upper respiratory infection causing sneezing, runny nose, sore throat and cough. Usually self-limited within a week.",
        "medicines": [
            {"name": "Paracetamol 500–1000 mg", "dose": "Every 6 h as needed", "purpose": "Fever / aches"},
            {"name": "Cetirizine 10 mg or Chlorpheniramine 4 mg", "dose": "Once at bedtime", "purpose": "Runny nose / sneezing"},
            {"name": "Xylometazoline nasal spray 0.1%", "dose": "1–2 sprays per nostril, max 3 days", "purpose": "Nasal decongestant"},
            {"name": "Dextromethorphan / Ambroxol syrup", "dose": "10 ml 3× daily", "purpose": "Cough"},
            {"name": "Vitamin C + Zinc lozenges", "dose": "As per pack", "purpose": "May shorten illness"},
        ],
        "diet": {
            "recommended": ["Warm fluids – soup, herbal tea, ginger water", "Honey + lemon", "Citrus fruits", "Light easily-digested food"],
            "avoid": ["Cold drinks", "Fried / heavy food", "Alcohol", "Smoking"],
        },
        "exercise": ["Rest; resume light activity once symptoms improve"],
        "lifestyle": ["Steam inhalation 2–3× daily", "Saline gargles for sore throat", "Wash hands often", "Cover mouth when sneezing"],
        "when_to_see_doctor": ["Symptoms >10 days or worsening", "High fever, ear pain, sinus pain", "Shortness of breath or wheezing"],
    },
    "Malaria": {
        "overview": "Mosquito-borne parasitic infection (Plasmodium spp.) causing high fever with chills, sweats, headache and body aches.",
        "medicines": [
            {"name": "Artemisinin Combination Therapy (Artemether-Lumefantrine)", "dose": "Per kg, twice daily for 3 days", "purpose": "First-line for P. falciparum"},
            {"name": "Chloroquine 600 mg base", "dose": "Day 1, then 300 mg on day 2 & 3 (if sensitive)", "purpose": "P. vivax / P. ovale"},
            {"name": "Primaquine 15 mg", "dose": "Daily for 14 days (after G6PD test)", "purpose": "Eliminate hypnozoites in P. vivax/ovale"},
            {"name": "Paracetamol", "dose": "650 mg every 6 h", "purpose": "Fever"},
        ],
        "diet": {
            "recommended": ["Plenty of fluids and ORS", "Boiled rice, dal, khichdi", "Fruits like papaya, banana", "Easily digestible warm meals"],
            "avoid": ["Oily, spicy foods", "Alcohol", "Raw foods until recovered"],
        },
        "exercise": ["Rest during acute phase, gradual return to activity"],
        "lifestyle": ["Sleep under insecticide-treated nets", "Use mosquito repellents (DEET 20–30%)", "Wear long sleeves at dawn / dusk", "Eliminate stagnant water around home"],
        "when_to_see_doctor": ["Severe headache, confusion, jaundice or low urine output — admit", "Convulsions or breathlessness", "Persistent vomiting"],
    },
    "Dengue": {
        "overview": "Mosquito-borne viral infection (Aedes aegypti) causing high fever, severe body / joint pain (\"breakbone fever\"), rash and bleeding tendency in severe cases.",
        "medicines": [
            {"name": "Paracetamol 500–1000 mg", "dose": "Every 6 h as needed (max 4 g/day)", "purpose": "Fever & pain — only paracetamol"},
            {"name": "Oral Rehydration Solution (ORS)", "dose": "Frequent sips", "purpose": "Prevent dehydration"},
            {"name": "IV fluids (Ringer lactate)", "dose": "If unable to drink or warning signs", "purpose": "Plasma leak"},
            {"name": "Platelet transfusion", "dose": "If <10,000/µL or bleeding", "purpose": "Severe thrombocytopenia"},
        ],
        "diet": {
            "recommended": ["Plenty of fluids – coconut water, ORS, soups", "Papaya leaf juice (traditional)", "Fresh fruits, light meals", "Pomegranate, kiwi (folate)"],
            "avoid": ["Aspirin / NSAIDs (bleeding risk)", "Oily, fried food", "Red / brown coloured drinks (mask GI bleed)"],
        },
        "exercise": ["Strict bed rest during fever and recovery"],
        "lifestyle": ["Eliminate stagnant water (flowerpots, tyres)", "Use mosquito nets and repellents", "Wear long sleeves and trousers"],
        "when_to_see_doctor": ["Bleeding from nose/gums, vomiting blood", "Severe abdominal pain, restlessness, cold extremities", "Decreasing urine output", "Falling platelet count"],
    },
    "Typhoid": {
        "overview": "Systemic bacterial infection (Salmonella typhi) acquired through contaminated food / water — causes prolonged fever, abdominal pain and weakness.",
        "medicines": [
            {"name": "Azithromycin 500 mg", "dose": "Once daily for 7 days", "purpose": "First-line antibiotic"},
            {"name": "Ceftriaxone 2 g IV", "dose": "Once daily for 10–14 days (severe)", "purpose": "Hospital therapy"},
            {"name": "Cefixime 200 mg", "dose": "Twice daily for 7–14 days", "purpose": "Oral alternative"},
            {"name": "Paracetamol 650 mg", "dose": "Every 6 h", "purpose": "Fever"},
        ],
        "diet": {
            "recommended": ["Easily digestible, high-calorie meals", "Boiled rice, dal, khichdi, curd", "Bananas, apples", "Plenty of fluids and ORS"],
            "avoid": ["Spicy / fried food", "Raw vegetables and salads", "Street food", "Alcohol"],
        },
        "exercise": ["Bed rest until fever resolves; avoid heavy work for 2 weeks after"],
        "lifestyle": ["Drink only boiled / bottled water", "Wash hands before eating and after toilet", "Get typhoid vaccination if travelling to endemic areas", "Don't prepare food for others until cleared"],
        "when_to_see_doctor": ["Severe abdominal pain (intestinal perforation risk)", "Blood in stools", "Confusion, persistent high fever despite antibiotics"],
    },
    "Urinary tract infection": {
        "overview": "Bacterial infection (commonly E. coli) of bladder, urethra or kidneys — burning urination, frequency, pelvic pain, sometimes fever.",
        "medicines": [
            {"name": "Nitrofurantoin 100 mg", "dose": "Twice daily for 5 days", "purpose": "First-line for cystitis"},
            {"name": "Trimethoprim-Sulfamethoxazole DS", "dose": "Twice daily for 3 days", "purpose": "Alternative"},
            {"name": "Ciprofloxacin 500 mg", "dose": "Twice daily for 3–7 days (complicated)", "purpose": "Broad spectrum"},
            {"name": "Phenazopyridine 100 mg", "dose": "3× daily for 2 days", "purpose": "Urinary analgesic"},
        ],
        "diet": {
            "recommended": ["Plenty of water (2–3 L/day)", "Cranberry juice (unsweetened)", "Vitamin-C rich fruits", "Probiotics"],
            "avoid": ["Coffee, alcohol, spicy food", "Sugary drinks", "Holding urine for long periods"],
        },
        "exercise": ["Continue normal activity unless severe; pelvic floor exercises long term"],
        "lifestyle": ["Wipe front to back", "Urinate after intercourse", "Wear cotton underwear", "Don't use scented hygiene products"],
        "when_to_see_doctor": ["Fever, flank pain (kidney involvement)", "Blood in urine", "Symptoms persist after 48 h of antibiotics", "Pregnancy with UTI"],
    },
    # ----------------------------------------------------------- Other
    "Hyperthyroidism": {
        "overview": "Overactive thyroid producing too much T3/T4 — causes weight loss, palpitations, anxiety, heat intolerance and tremor.",
        "medicines": [
            {"name": "Carbimazole 10–40 mg or Methimazole 10–30 mg", "dose": "Daily, then taper", "purpose": "Anti-thyroid drug"},
            {"name": "Propylthiouracil (PTU) 50–150 mg", "dose": "3× daily (especially in pregnancy 1st trimester)", "purpose": "Alternative"},
            {"name": "Propranolol 20–40 mg", "dose": "3–4× daily until controlled", "purpose": "Symptom relief – tremor, palpitations"},
            {"name": "Radioactive iodine (I-131)", "dose": "Single dose by endocrinologist", "purpose": "Definitive treatment"},
        ],
        "diet": {
            "recommended": ["High-calorie, high-protein meals (weight loss)", "Cruciferous vegetables (broccoli, cauliflower)", "Berries, nuts", "Dairy"],
            "avoid": ["Iodine-rich foods (seaweed, iodised salt excess)", "Caffeine", "Excess soy"],
        },
        "exercise": ["Light exercise; avoid extreme heat"],
        "lifestyle": ["Regular thyroid monitoring (TSH, T3, T4)", "Eye lubrication if Graves' eye disease", "Stress management", "Quit smoking (worsens eye disease)"],
        "when_to_see_doctor": ["Severe palpitations, chest pain", "Sudden eye pain or vision changes", "High fever, agitation (thyroid storm — emergency)"],
    },
    "Hypothyroidism": {
        "overview": "Underactive thyroid producing too little hormone — causes fatigue, weight gain, cold intolerance, dry skin, depression and constipation.",
        "medicines": [
            {"name": "Levothyroxine (T4) 25–150 µg", "dose": "Once daily, empty stomach, 30–60 min before food", "purpose": "Hormone replacement (lifelong)"},
            {"name": "Liothyronine (T3)", "dose": "Selected patients (specialist)", "purpose": "Combination therapy if persistent symptoms"},
            {"name": "Iron / calcium supplements", "dose": "At least 4 hours apart from levothyroxine", "purpose": "Avoid absorption interference"},
        ],
        "diet": {
            "recommended": ["Iodised salt (in moderation)", "Fish, eggs, dairy", "Brazil nuts (selenium)", "Whole grains, fruits, vegetables"],
            "avoid": ["Excess raw cruciferous vegetables (goitrogens)", "Soy in excess", "High-fat / high-sugar foods (weight gain)"],
        },
        "exercise": ["Regular cardio (helps with weight and energy)", "Strength training 2–3×/week"],
        "lifestyle": ["Take medication consistently", "Annual TSH testing", "Manage cholesterol", "Don't skip doses"],
        "when_to_see_doctor": ["Severe fatigue or depression", "Slow heart rate, low body temperature, confusion (myxedema)", "Pregnancy planning (dose adjustment)"],
    },
    "Varicose veins": {
        "overview": "Enlarged, twisted superficial veins (usually in legs) due to faulty valves. Symptoms: aching, heaviness, swelling and visible bulging veins.",
        "medicines": [
            {"name": "Diosmin + Hesperidin 500 mg", "dose": "Twice daily", "purpose": "Improves venous tone"},
            {"name": "Compression stockings (Class II 20–30 mmHg)", "dose": "Wear during the day", "purpose": "Reduces pooling"},
            {"name": "Diclofenac gel", "dose": "Apply 3× daily", "purpose": "Relieves pain"},
            {"name": "Sclerotherapy / endovenous laser ablation", "dose": "By vascular surgeon", "purpose": "Definitive treatment"},
        ],
        "diet": {
            "recommended": ["High-fibre foods (whole grains, fruits, vegetables)", "Flavonoid-rich foods (berries, citrus, dark chocolate)", "Plenty of water"],
            "avoid": ["Excess salt", "Refined sugar", "Alcohol"],
        },
        "exercise": ["Walking, swimming, cycling", "Calf-pump exercises (ankle circles, toe raises)", "Avoid long standing or sitting"],
        "lifestyle": ["Elevate legs above heart level 15 min × 3–4/day", "Wear compression stockings", "Maintain healthy weight", "Avoid tight clothing on legs"],
        "when_to_see_doctor": ["Sudden severe pain or hot, red, swollen leg (DVT)", "Skin ulcers near ankles", "Bleeding from a varicose vein"],
    },
    "Dimorphic hemmorhoids(piles)": {
        "overview": "Swollen blood vessels in / around the anus (internal & external = dimorphic) causing itching, painless bleeding or pain during defecation.",
        "medicines": [
            {"name": "Lignocaine + Hydrocortisone cream (Anovate / Proctosedyl)", "dose": "Apply 2–3× daily after defecation", "purpose": "Local pain & inflammation"},
            {"name": "Diosmin + Hesperidin 500 mg", "dose": "Twice daily for 1 week, then once", "purpose": "Improves venous tone, reduces bleeding"},
            {"name": "Bulk-forming laxative (Isabgol / Psyllium)", "dose": "5–10 g with water at night", "purpose": "Softens stool"},
            {"name": "Sitz bath (warm water)", "dose": "10–15 min, 2–3× daily", "purpose": "Relieves pain & itching"},
            {"name": "Rubber band ligation / Surgery", "dose": "By proctologist for grade III–IV", "purpose": "Definitive"},
        ],
        "diet": {
            "recommended": ["High-fibre diet (25–30 g/day)", "Whole grains, oats, beans, fruits, vegetables", "Plenty of water (2–3 L/day)"],
            "avoid": ["Spicy / fried food", "Refined carbs", "Alcohol", "Excess red meat", "Straining at stool"],
        },
        "exercise": ["Daily walking 30 min", "Avoid heavy weight lifting / squats"],
        "lifestyle": ["Don't strain or sit on toilet too long", "Use a footstool to raise knees while defecating", "Keep anal area clean and dry", "Lose weight if obese"],
        "when_to_see_doctor": ["Heavy or persistent bleeding", "Severe pain (possible thrombosed pile)", "Change in bowel habits or weight loss"],
    },
}


# ---------------------------------------------------------------------------
def get_treatment(disease: str) -> dict:
    """
    Return treatment data for a disease. If not found in our database,
    falls back to a generic structure so the page never breaks.
    """
    info = TREATMENT_DATA.get(disease)
    if info:
        # Ensure all expected keys exist
        return {
            "overview": info.get("overview", ""),
            "medicines": info.get("medicines", []),
            "diet": info.get("diet", {"recommended": [], "avoid": []}),
            "exercise": info.get("exercise", []),
            "lifestyle": info.get("lifestyle", _GENERIC_LIFESTYLE),
            "when_to_see_doctor": info.get("when_to_see_doctor", _GENERIC_RED_FLAGS),
        }
    # Fallback for any unknown disease
    return {
        "overview": f"General supportive care is recommended for {disease}. Always consult a qualified physician for diagnosis and personalised treatment.",
        "medicines": [
            {"name": "Consult a doctor for prescription", "dose": "—", "purpose": "Specific treatment depends on diagnosis"},
            {"name": "Paracetamol 500 mg", "dose": "Every 6 h as needed", "purpose": "Fever / pain"},
            {"name": "Adequate hydration & rest", "dose": "—", "purpose": "Supports recovery"},
        ],
        "diet": {
            "recommended": ["Balanced diet with plenty of fruits and vegetables", "Whole grains, lean proteins", "Plenty of water"],
            "avoid": ["Processed and fried foods", "Excess sugar and salt", "Alcohol and smoking"],
        },
        "exercise": ["Light activity as tolerated", "Gentle walking 20–30 min/day"],
        "lifestyle": _GENERIC_LIFESTYLE,
        "when_to_see_doctor": _GENERIC_RED_FLAGS,
    }
