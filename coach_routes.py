# ============================================================
# routes/coach_routes.py
# Main route: POST /api/coach/generate
# This is the heart of the app — takes user_id, calls Claude,
# saves the plan, and returns everything to the React frontend.
# ============================================================

import json
from datetime import date
from flask import Blueprint, request, jsonify

from models.database import get_connection
from services.prompt_builder import build_claude_prompt
from services.claude_service import call_claude_ai
from utils.health_score import calculate_health_score

coach_bp = Blueprint("coach", __name__)


# ---- POST /api/coach/generate ----
# Body: { "user_id": 1, "sleep_hours_last_night": 6.5 }
@coach_bp.route("/generate", methods=["POST"])
def generate_plan():
    """
    Main AI generation endpoint.
    1. Load user from DB
    2. Build the structured prompt
    3. Call Claude AI
    4. Calculate health score
    5. Save the plan to DB
    6. Return full plan to frontend
    """
    data = request.get_json()
    user_id = data.get("user_id")

    if not user_id:
        return jsonify({"error": "user_id is required"}), 400

    # ---- Step 1: Load user from database ----
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user_row = cursor.fetchone()

    if not user_row:
        conn.close()
        return jsonify({"error": f"User with id {user_id} not found"}), 404

    user = dict(user_row)

    # ---- Step 2: Get last night's sleep hours (if logged) ----
    sleep_hours = data.get("sleep_hours_last_night")

    if not sleep_hours:
        # Try to fetch most recent sleep log from DB
        cursor.execute("""
            SELECT sleep_hours FROM sleep_logs
            WHERE user_id = ?
            ORDER BY log_date DESC
            LIMIT 1
        """, (user_id,))
        sleep_row = cursor.fetchone()
        sleep_hours = sleep_row["sleep_hours"] if sleep_row else None

    # ---- Step 3: Build the Claude prompt ----
    prompt = build_claude_prompt(user, sleep_hours)

    # ---- Step 4: Call Claude AI ----
    print(f"🤖 Calling Claude AI for user: {user['full_name']}")
    ai_response = call_claude_ai(prompt)

    # If Claude returned an error, fall back to local health score
    if "error" in ai_response:
        print(f"⚠️  Claude error: {ai_response['error']}. Using fallback health score.")
        fallback_score = calculate_health_score(user, sleep_hours)
        conn.close()
        return jsonify({
            "message": "Claude AI error — showing local health score only",
            "health_score": fallback_score,
            "error_detail": ai_response.get("error")
        }), 500

    # ---- Step 5: Calculate local health score (as backup/comparison) ----
    local_score = calculate_health_score(user, sleep_hours)

    # Merge: use Claude's health score if present, else use local calculation
    final_health_score = ai_response.get("healthScore", local_score)

    # ---- Step 6: Save the generated plan to DB ----
    today = date.today().isoformat()

    cursor.execute("""
        INSERT INTO ai_plans (
            user_id, plan_date,
            schedule_json, meal_plan_json, workout_json,
            notifications_json, health_score
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        today,
        json.dumps(ai_response.get("schedule", [])),
        json.dumps(ai_response.get("mealPlan", {})),
        json.dumps(ai_response.get("workoutPlan", {})),
        json.dumps(ai_response.get("notifications", [])),
        final_health_score.get("score") if isinstance(final_health_score, dict) else final_health_score
    ))

    conn.commit()
    conn.close()

    # ---- Step 7: Return everything to React frontend ----
    return jsonify({
        "message": "Plan generated successfully!",
        "user_name": user["full_name"],
        "plan_date": today,
        "schedule": ai_response.get("schedule", []),
        "meal_plan": ai_response.get("mealPlan", {}),
        "workout_plan": ai_response.get("workoutPlan", {}),
        "notifications": ai_response.get("notifications", []),
        "health_score": final_health_score,
        "local_health_score": local_score
    }), 200


# ---- GET /api/coach/history/<user_id> ----
# Returns all past AI plans for a user
@coach_bp.route("/history/<int:user_id>", methods=["GET"])
def get_plan_history(user_id):
    """Get all past AI plans for a specific user."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT plan_date, health_score, created_at
        FROM ai_plans
        WHERE user_id = ?
        ORDER BY plan_date DESC
        LIMIT 30
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    history = [dict(row) for row in rows]
    return jsonify(history), 200


# ---- GET /api/coach/today/<user_id> ----
# Returns today's plan for a user (if already generated)
@coach_bp.route("/today/<int:user_id>", methods=["GET"])
def get_today_plan(user_id):
    """Get today's plan for a user."""
    today = date.today().isoformat()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM ai_plans
        WHERE user_id = ? AND plan_date = ?
        ORDER BY created_at DESC
        LIMIT 1
    """, (user_id, today))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({"message": "No plan generated yet for today"}), 404

    plan = dict(row)
    # Parse JSON strings back into Python dicts/lists
    plan["schedule"] = json.loads(plan["schedule_json"] or "[]")
    plan["meal_plan"] = json.loads(plan["meal_plan_json"] or "{}")
    plan["workout_plan"] = json.loads(plan["workout_json"] or "{}")
    plan["notifications"] = json.loads(plan["notifications_json"] or "[]")

    return jsonify(plan), 200
