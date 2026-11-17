"""Planning meals to eat healthier or lose weight: "I want to eat better. How do I start meal prepping?",
"Any tips for planning healthy meals for the week?". Without this entry the ask loses to the eat-healthier
primer (food.nutrition.start), which matches only the context; the plain "how do I meal plan?" ask stays
with the topic fallback cooking.meal_planning, and diet-specific plans (diabetes, cholesterol) keep their
own entries. Lists of meal-prep ideas are the examples rows (not_qtypes "ideas").
"""

MEAL_PLAN = ["meal plan", "meal plans", "meal planning", "meal prep", "meal prepping", "meal prepped", "plan my meals",
             "plan meals", "plan our meals", "plan out my meals", "planning meals", "planning my meals",
             "plan my weekly meals", "plan healthy meals", "planning healthy meals", "plan dinners",
             "plan our dinners", "weekly menu", "menu for the week", "prep my meals", "prep meals"]

HEALTHY = ["healthy", "healthier", "eat better", "eating better", "eat well", "eating well", "eat right", "eat clean",
           "clean eating", "nutritious", "nutrition", "balanced", "whole foods", "more vegetables", "more veggies",
           "lose weight", "losing weight", "weight loss", "diet", "dieting"]

ENTRIES = [
    {"id": "cooking.plan.healthy_meal_plan",
     "any": MEAL_PLAN,
     "also": [HEALTHY],
     "focus": [MEAL_PLAN],
     "not": ["app", "apps", "container*", "college", "dining hall", "university", "campus", "school", "dog", "dogs",
             "cat", "cats", "pet", "pets", "baby", "diabet*", "cholesterol", "blood pressure", "keto", "vegan",
             "vegetarian", "gluten", "allerg*", "pregnan*", "budget", "cheap"],
     "not_qtypes": ["ideas"],
     "answers": ["Plan the week on one day, like Sunday: pick 4 or 5 dinners plus easy breakfasts and lunches, and "
                 "write a grocery list from them so healthy food is already at home. Build each meal around "
                 "vegetables, a lean protein like chicken, fish, eggs or beans, and a whole grain, and batch-cook a "
                 "pot of chili, soup or roasted vegetables to cover two or three meals."],
     "ask": "How many people are you cooking for?"},
]
