# Disease-specific Diet Plans
DIET_PLANS = {
    "Type 2 Diabetes": {
        "low": {
            "description": "Prevention-focused diet plan",
            "daily_calories": "2000-2200",
            "macros": {"carbs": "45-50%", "protein": "20-25%", "fat": "25-30%"},
            "foods_to_eat": [
                "Whole grains (brown rice, oats, quinoa)",
                "Lean proteins (chicken, fish, tofu, lentils)",
                "Non-starchy vegetables (broccoli, spinach, peppers)",
                "Low glycemic fruits (berries, apples, oranges)",
                "Healthy fats (olive oil, nuts, avocado)"
            ],
            "foods_to_avoid": [
                "Refined carbs (white bread, sugary cereals)",
                "Added sugars (soda, candy, desserts)",
                "Processed foods (fried foods, fast food)",
                "High sodium foods (chips, cured meats)"
            ],
            "sample_meal": {
                "breakfast": "Oatmeal with berries and almonds, green tea",
                "lunch": "Grilled chicken with quinoa and steamed broccoli",
                "dinner": "Baked salmon with sweet potato and salad",
                "snacks": "Apple with peanut butter, cucumber with hummus"
            },
            "portion_sizes": "Use plate method: 1/2 vegetables, 1/4 protein, 1/4 carbs"
        },
        "moderate": {
            "description": "Strict diabetes management diet",
            "daily_calories": "1800-2000",
            "macros": {"carbs": "40-45%", "protein": "25-30%", "fat": "25-30%"},
            "foods_to_eat": [
                "Low GI whole grains",
                "Lean meats and fish",
                "Plenty of vegetables",
                "Limited fruits",
                "Nuts and seeds in moderation"
            ],
            "foods_to_avoid": [
                "ALL refined carbs",
                "ALL added sugars",
                "Processed and fried foods",
                "Fruit juices and sweetened drinks",
                "White potatoes (high GI)"
            ],
            "sample_meal": {
                "breakfast": "Vegetable omelette with whole wheat toast",
                "lunch": "Lentil soup with salad",
                "dinner": "Grilled fish with brown rice and vegetables",
                "snacks": "Plain yogurt, almonds"
            },
            "portion_sizes": "Measured portions - count carbs carefully"
        },
        "high": {
            "description": "Intensive diabetes reversal diet",
            "daily_calories": "1500-1800",
            "macros": {"carbs": "30-35%", "protein": "30-35%", "fat": "30-35%"},
            "foods_to_eat": [
                "Non-starchy vegetables ONLY",
                "Lean proteins",
                "Nuts and seeds",
                "Healthy oils",
                "Herbs and spices for flavor"
            ],
            "foods_to_avoid": [
                "ALL grains and starches",
                "ALL fruits (even berries)",
                "ALL sugars and sweeteners",
                "Processed anything",
                "High carb vegetables (corn, potatoes)"
            ],
            "sample_meal": {
                "breakfast": "Egg whites with spinach and olive oil",
                "lunch": "Grilled chicken with leafy greens",
                "dinner": "Baked white fish with broccoli",
                "snacks": "Almonds, celery with almond butter"
            },
            "portion_sizes": "Calorie-controlled: 300-400 kcal per meal"
        },
        "critical": {
            "description": "URGENT: Hospital diet plan - consult nutritionist",
            "daily_calories": "1200-1500 (medical supervision)",
            "macros": {"carbs": "<25%", "protein": "35-40%", "fat": "30-35%"},
            "foods_to_eat": [
                "Plain vegetables (no starch)",
                "Lean protein sources",
                "Sugar-free foods only",
                "Water and herbal tea"
            ],
            "foods_to_avoid": [
                "EVERYTHING with carbs",
                "EVERYTHING sweet",
                "All processed foods",
                "All juices and drinks except water"
            ],
            "sample_meal": {
                "breakfast": "Steamed egg whites only",
                "lunch": "Grilled chicken breast",
                "dinner": "Fish fillet with steamed greens",
                "snacks": "None - 3 meals only"
            },
            "portion_sizes": "Strictly calorie-counted by nutritionist"
        }
    },
    "Heart Disease": {
        "low": {
            "description": "Heart-healthy preventive diet",
            "daily_calories": "2200-2400",
            "macros": {"carbs": "50-55%", "protein": "15-20%", "fat": "25-30% (low saturated)"},
            "foods_to_eat": [
                "Oily fish (salmon, mackerel, sardines) 2-3x/week",
                "Whole grains",
                "Fruits and vegetables",
                "Legumes and beans",
                "Olive oil, nuts, seeds"
            ],
            "foods_to_avoid": [
                "Saturated fats (butter, cream, fatty meat)",
                "Trans fats (processed, fried foods)",
                "High sodium foods",
                "Added sugars",
                "Excess caffeine"
            ],
            "sample_meal": {
                "breakfast": "Whole grain toast with avocado",
                "lunch": "Mediterranean salad with olive oil",
                "dinner": "Grilled salmon with brown rice",
                "snacks": "Fruits, nuts, seeds"
            },
            "portion_sizes": "Heart-shaped plate: omega-3 daily"
        },
        "moderate": {
            "description": "Strict cardiac diet - DASH protocol",
            "daily_calories": "1800-2000",
            "macros": {"carbs": "50-60%", "protein": "18-20%", "fat": "20-25% (minimal saturated)"},
            "foods_to_eat": [
                "Oily fish 3-4x/week (must eat)",
                "Vegetables (5+ servings)",
                "Fruits (4+ servings)",
                "Whole grains",
                "Low-fat dairy",
                "Plant-based proteins"
            ],
            "foods_to_avoid": [
                "Red meat",
                "Processed meats (bacon, sausage)",
                "Full-fat dairy",
                "Fried and processed foods",
                "Salt (< 2300mg/day)",
                "Alcohol (limit to 1 drink/day)"
            ],
            "sample_meal": {
                "breakfast": "Oatmeal with berries",
                "lunch": "Vegetable soup with whole wheat bread",
                "dinner": "Baked white fish with vegetables",
                "snacks": "Berries, walnuts"
            },
            "portion_sizes": "DASH diet portions - measured carefully"
        },
        "high": {
            "description": "Intensive cardiac rehabilitation diet",
            "daily_calories": "1500-1800",
            "macros": {"carbs": "55-60%", "protein": "20-25%", "fat": "15-20% (plant-based)"},
            "foods_to_eat": [
                "Fatty fish DAILY (salmon, mackerel)",
                "LOTS of vegetables (7+ servings)",
                "LOTS of fruits (5+ servings)",
                "Whole grains only",
                "Plant-based proteins (beans, legumes)",
                "Plant oils (olive, canola)"
            ],
            "foods_to_avoid": [
                "ALL red meat",
                "ALL processed meats",
                "ALL dairy (except non-fat)",
                "ALL fried foods",
                "ALL added sugars",
                "Sodium <1500mg/day",
                "ZERO alcohol"
            ],
            "sample_meal": {
                "breakfast": "Fruit with oatmeal",
                "lunch": "Vegetable stir-fry with tofu",
                "dinner": "Grilled salmon with quinoa",
                "snacks": "Apple with seeds, carrot sticks"
            },
            "portion_sizes": "Calorie-controlled, fiber-high"
        },
        "critical": {
            "description": "POST-HEART ATTACK: Liquid/Soft diet - Medical supervision ESSENTIAL",
            "daily_calories": "1200-1400",
            "macros": {"carbs": "55%", "protein": "20%", "fat": "<10%"},
            "foods_to_eat": [
                "Clear broths",
                "Soft foods only (no chewing stress)",
                "Steamed vegetables",
                "Skinless chicken (minimal)",
                "White fish (mild)",
                "Low-salt everything"
            ],
            "foods_to_avoid": [
                "ALL solid foods initially",
                "ALL salt",
                "ALL fat",
                "ALL spices",
                "ALL caffeine",
                "ALL stress-inducing meals"
            ],
            "sample_meal": {
                "breakfast": "Vegetable broth, soft rice",
                "lunch": "Steamed vegetables soup",
                "dinner": "Fish broth with noodles",
                "snacks": "Lemon water, herbal tea"
            },
            "portion_sizes": "Small, frequent meals - 6 per day"
        }
    }
    # Similar structure for other diseases...
}

# Add other diseases...
DIET_PLANS.update({
    "Hypertension": {"low": {}, "moderate": {}, "high": {}, "critical": {}},
    "Stroke Risk": {"low": {}, "moderate": {}, "high": {}, "critical": {}},
    "Obesity": {"low": {}, "moderate": {}, "high": {}, "critical": {}},
    "Thyroid Disorders": {"low": {}, "moderate": {}, "high": {}, "critical": {}},
    "PCOS": {"low": {}, "moderate": {}, "high": {}, "critical": {}},
    "Asthma": {"low": {}, "moderate": {}, "high": {}, "critical": {}},
    "Fatty Liver Disease": {"low": {}, "moderate": {}, "high": {}, "critical": {}}
})
