# ============================================================
# routes/sleep_routes.py
# Daily sleep logging — user logs sleep hours each morning
# Claude AI uses this to adjust the next day's plan
# ============================================================

from datetime import date
from flask import Blueprint, request, jsonify
from models.database import get_connection

sleep_bp = Blueprint("sleep", __name__)


# ---- POST /api/sleep/log ----
# Body: { "user_id": 1, "sleep_hours": 6.5 }
@sleep_bp.route("/log", methods=["POST"])
def log_sleep():
    """
    Log how many hours a user slept last night.
    This is called every morning from the app.
    """
    data = request.get_json()

    user_id = data.get("user_id")
    sleep_hours = data.get("sleep_hours")

    if not user_id or sleep_hours is None:
        return jsonify({"error": "user_id and sleep_hours are required"}), 400

    # Validate sleep hours range
    if not (0 <= float(sleep_hours) <= 24):
        return jsonify({"error": "sleep_hours must be between 0 and 24"}), 400

    today = date.today().isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    # Check if already logged today — update instead of insert
    cursor.execute("""
        SELECT id FROM sleep_logs WHERE user_id = ? AND log_date = ?
    """, (user_id, today))
    existing = cursor.fetchone()

    if existing:
        cursor.execute("""
            UPDATE sleep_logs SET sleep_hours = ? WHERE id = ?
        """, (sleep_hours, existing["id"]))
        message = "Sleep log updated for today"
    else:
        cursor.execute("""
            INSERT INTO sleep_logs (user_id, log_date, sleep_hours)
            VALUES (?, ?, ?)
        """, (user_id, today, sleep_hours))
        message = "Sleep logged successfully"

    conn.commit()
    conn.close()

    # Determine AI advice based on hours
    if float(sleep_hours) >= 8:
        advice = "Great sleep! Full workout and schedule unlocked."
    elif float(sleep_hours) >= 6:
        advice = "Decent sleep. Normal schedule with lighter warm-up."
    elif float(sleep_hours) >= 4:
        advice = "Low sleep. Add a 20-min nap at 2 PM. Light workout only."
    else:
        advice = "Critical rest needed. No exercise today. Chamomile tea at night."

    return jsonify({
        "message": message,
        "sleep_hours": sleep_hours,
        "date": today,
        "ai_advice": advice
    }), 200


# ---- GET /api/sleep/history/<user_id> ----
# Returns last 7 days of sleep logs for charts
@sleep_bp.route("/history/<int:user_id>", methods=["GET"])
def get_sleep_history(user_id):
    """Get the last 30 days of sleep logs for a user (for charts)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT log_date, sleep_hours
        FROM sleep_logs
        WHERE user_id = ?
        ORDER BY log_date DESC
        LIMIT 30
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    logs = [dict(row) for row in rows]

    # Calculate averages
    if logs:
        avg = sum(l["sleep_hours"] for l in logs) / len(logs)
        avg = round(avg, 1)
    else:
        avg = 0

    return jsonify({
        "user_id": user_id,
        "average_sleep_hours": avg,
        "logs": logs
    }), 200
