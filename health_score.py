# ============================================================
# utils/health_score.py
# Calculates a simple health score (0-100) from user inputs
# This is used as a fallback if Claude doesn't return a score,
# and also for trend analysis over time.
# ============================================================


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """Calculate BMI from weight (kg) and height (cm)."""
    if not height_cm or height_cm == 0:
        return 0.0
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)


def get_bmi_category(bmi: float) -> str:
    """Return a human-readable BMI category."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def calculate_health_score(user: dict, sleep_hours: float = None) -> dict:
    """
    Calculate a simple rule-based health score from 0-100.
    Returns the score + list of warnings + list of improvements.

    This gives the user a baseline score before Claude runs,
    and can be shown in charts over time.
    """
    score = 100
    warnings = []
    improvements = []

    # ---- BMI Check ----
    bmi = calculate_bmi(
        float(user.get("weight_kg", 0) or 0),
        float(user.get("height_cm", 0) or 0)
    )
    bmi_cat = get_bmi_category(bmi)

    if bmi < 18.5:
        score -= 10
        warnings.append(f"BMI {bmi} — You are underweight. Increase calorie intake.")
    elif bmi >= 25 and bmi < 30:
        score -= 8
        warnings.append(f"BMI {bmi} — You are overweight. Focus on diet and cardio.")
    elif bmi >= 30:
        score -= 15
        warnings.append(f"BMI {bmi} — Obesity range. Please consult a doctor.")
    else:
        improvements.append(f"BMI {bmi} — Healthy range. Keep it up!")

    # ---- Sleep Check ----
    last_sleep = sleep_hours if sleep_hours else 7  # assume average
    if last_sleep < 4:
        score -= 20
        warnings.append("Less than 4 hours of sleep! No intense exercise today.")
        improvements.append("Sleep 7-8 hours for best health.")
    elif last_sleep < 6:
        score -= 10
        warnings.append("Low sleep (5-6 hrs). Light workout only today.")
        improvements.append("Try to sleep by 10:30 PM for better rest.")
    elif last_sleep >= 8:
        improvements.append("Great sleep last night! Full schedule unlocked.")

    # ---- Stress Level Check ----
    stress = int(user.get("stress_level", 5) or 5)
    if stress >= 8:
        score -= 12
        warnings.append(f"High stress ({stress}/10). Add meditation or breathing exercises.")
    elif stress >= 6:
        score -= 5
        improvements.append("Moderate stress. Try 10 min deep breathing before bed.")

    # ---- Junk Food Check ----
    junk_days = int(user.get("junk_food_days", 0) or 0)
    if junk_days >= 5:
        score -= 10
        warnings.append(f"Junk food {junk_days} days/week is too high. Cut to 2 days.")
    elif junk_days >= 3:
        score -= 5
        improvements.append("Try to reduce junk food to 1-2 days per week.")

    # ---- Water Intake Check ----
    water = float(user.get("water_litres", 1.5) or 1.5)
    if water < 1.5:
        score -= 8
        warnings.append(f"Low water intake ({water}L). Aim for at least 2.5L/day.")
    elif water >= 2.5:
        improvements.append(f"Good water intake ({water}L). Well hydrated!")

    # ---- Phone Usage Check ----
    phone_hours = float(user.get("phone_hours", 3) or 3)
    if phone_hours > 6:
        score -= 5
        warnings.append(f"Phone usage {phone_hours}hrs/day is high. Set screen limits.")

    # ---- Exercise Check ----
    exercise_days = int(user.get("exercise_days", 0) or 0)
    if exercise_days == 0:
        score -= 10
        warnings.append("No exercise routine! Start with 20 min walks daily.")
    elif exercise_days >= 4:
        improvements.append(f"Great exercise habit — {exercise_days} days/week!")

    # Keep score in valid range
    score = max(0, min(100, score))

    return {
        "score": score,
        "bmi": bmi,
        "bmi_category": bmi_cat,
        "warnings": warnings,
        "improvements": improvements
    }
