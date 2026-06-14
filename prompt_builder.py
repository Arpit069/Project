# ============================================================
# services/prompt_builder.py
# Builds the structured prompt for Claude AI using user data
# This is the CORE of the AI Life Coach — all 30+ inputs go in
# ============================================================


def build_claude_prompt(user: dict, sleep_hours_last_night: float = None) -> str:
    """
    Build the structured prompt that gets sent to Claude AI.
    Takes in the user dict from DB and returns a formatted string.
    """

    # Use last logged sleep hours if available, else estimate from sleep/wake time
    sleep_hours = sleep_hours_last_night if sleep_hours_last_night else "Not logged yet"

    prompt = f"""
You are an expert AI Personal Life Coach.
Based on the user profile below, generate a complete personalized daily plan.

USER PROFILE:
Name: {user.get('full_name')} | Age: {user.get('age')} | Gender: {user.get('gender')}
Height: {user.get('height_cm')}cm | Weight: {user.get('weight_kg')}kg | Body Type: {user.get('body_type')}
Diet: {user.get('diet_type')} | Fitness Goal: {user.get('fitness_goal')} | Sleep last night: {sleep_hours}hrs
Stress Level: {user.get('stress_level')}/10 | Phone hours: {user.get('phone_hours')}/day
Medical Conditions: {user.get('medical_conditions') or 'None'} | Food Allergies: {user.get('food_allergies') or 'None'}
Cuisine Preference: {user.get('cuisine_pref')} | Meals per day: {user.get('meals_per_day')}
Water intake goal: {user.get('water_litres')}L | Junk food days/week: {user.get('junk_food_days')}
Sleep time: {user.get('sleep_time')} | Wake time: {user.get('wake_time')} | Sleep quality: {user.get('sleep_quality')}
Exercise: {user.get('currently_exercising')} | Type: {user.get('exercise_type')} | Days/week: {user.get('exercise_days')}
Fitness level: {user.get('fitness_level')} | Work type: {user.get('work_type')} | Work hours: {user.get('work_hours')}/day
Screen before bed: {user.get('screen_before_bed')} | Takes naps: {user.get('takes_naps')}
Current mood: {user.get('current_mood')}

Return a JSON response with EXACTLY these 5 sections:

1. schedule[] — time-based daily plan from wake to sleep.
   Each item: {{ "time": "HH:MM AM/PM", "activity": "...", "ai_note": "..." }}

2. mealPlan{{}} — breakfast, lunch, snack, dinner with macros (protein, carbs, fat).
   Each meal: {{ "foods": "...", "macros": "P:Xg C:Xg F:Xg", "tip": "..." }}

3. workoutPlan{{}} — exercises tailored to body type and gender.
   Include: {{ "focus": "...", "weekly_plan": "...", "key_rule": "...", "exercises": ["..."] }}

4. notifications[] — smart messages with exact times and channels.
   Each: {{ "time": "HH:MM AM/PM", "message": "...", "channel": "app/whatsapp/sms" }}

5. healthScore — a 0-100 integer rating with:
   {{ "score": X, "warnings": ["..."], "improvements": ["..."] }}

IMPORTANT RULES:
- Adjust the plan based on last night's sleep hours (less sleep = lighter workout, more rest)
- Match meals to diet type (Veg/Non-Veg/Vegan) and cuisine preference
- Use gender + body type to tailor the workout plan
- Keep notifications friendly, motivating, and mood-aware
- If stress > 7, suggest calming activities and reduce workout intensity
- Return ONLY valid JSON. No extra text or explanation outside the JSON.
"""
    return prompt.strip()
