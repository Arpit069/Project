# ============================================================
# routes/user_routes.py
# Handles saving and retrieving user profiles from the database
# ============================================================

from flask import Blueprint, request, jsonify
from models.database import get_connection

user_bp = Blueprint("user", __name__)


# ---- POST /api/user/save ----
# Frontend sends all 30+ user inputs here as JSON
@user_bp.route("/save", methods=["POST"])
def save_user():
    """Save a new user profile to the database."""
    data = request.get_json()

    # Basic validation — name is required
    if not data or not data.get("full_name"):
        return jsonify({"error": "full_name is required"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (
            full_name, age, gender, height_cm, weight_kg, body_type,
            medical_conditions, food_allergies,
            diet_type, meals_per_day, water_litres, junk_food_days, cuisine_pref,
            sleep_time, wake_time, sleep_quality, takes_naps,
            currently_exercising, exercise_type, exercise_days,
            fitness_goal, fitness_level,
            work_type, work_hours, phone_hours, screen_before_bed,
            stress_level, current_mood,
            phone_number, whatsapp_number
        ) VALUES (
            :full_name, :age, :gender, :height_cm, :weight_kg, :body_type,
            :medical_conditions, :food_allergies,
            :diet_type, :meals_per_day, :water_litres, :junk_food_days, :cuisine_pref,
            :sleep_time, :wake_time, :sleep_quality, :takes_naps,
            :currently_exercising, :exercise_type, :exercise_days,
            :fitness_goal, :fitness_level,
            :work_type, :work_hours, :phone_hours, :screen_before_bed,
            :stress_level, :current_mood,
            :phone_number, :whatsapp_number
        )
    """, {
        "full_name":            data.get("full_name"),
        "age":                  data.get("age"),
        "gender":               data.get("gender"),
        "height_cm":            data.get("height_cm"),
        "weight_kg":            data.get("weight_kg"),
        "body_type":            data.get("body_type"),
        "medical_conditions":   data.get("medical_conditions", ""),
        "food_allergies":       data.get("food_allergies", ""),
        "diet_type":            data.get("diet_type"),
        "meals_per_day":        data.get("meals_per_day"),
        "water_litres":         data.get("water_litres"),
        "junk_food_days":       data.get("junk_food_days"),
        "cuisine_pref":         data.get("cuisine_pref"),
        "sleep_time":           data.get("sleep_time"),
        "wake_time":            data.get("wake_time"),
        "sleep_quality":        data.get("sleep_quality"),
        "takes_naps":           data.get("takes_naps"),
        "currently_exercising": data.get("currently_exercising"),
        "exercise_type":        data.get("exercise_type"),
        "exercise_days":        data.get("exercise_days"),
        "fitness_goal":         data.get("fitness_goal"),
        "fitness_level":        data.get("fitness_level"),
        "work_type":            data.get("work_type"),
        "work_hours":           data.get("work_hours"),
        "phone_hours":          data.get("phone_hours"),
        "screen_before_bed":    data.get("screen_before_bed"),
        "stress_level":         data.get("stress_level"),
        "current_mood":         data.get("current_mood"),
        "phone_number":         data.get("phone_number", ""),
        "whatsapp_number":      data.get("whatsapp_number", ""),
    })

    user_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return jsonify({"message": "User saved successfully", "user_id": user_id}), 201


# ---- GET /api/user/<user_id> ----
# Retrieve a user profile by ID
@user_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """Fetch a user's profile from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({"error": "User not found"}), 404

    return jsonify(dict(row)), 200


# ---- GET /api/user/all ----
# Retrieve all users (useful for admin/demo)
@user_bp.route("/all", methods=["GET"])
def get_all_users():
    """Fetch all user profiles."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, full_name, age, gender, fitness_goal FROM users")
    rows = cursor.fetchall()
    conn.close()

    users = [dict(row) for row in rows]
    return jsonify(users), 200
