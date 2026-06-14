# ============================================================
# routes/notification_routes.py
# Manual notification trigger endpoint (for testing)
# Also shows today's notification schedule for a user
# ============================================================

import json
from datetime import date
from flask import Blueprint, request, jsonify
from models.database import get_connection
from notifications.twilio_service import send_notification

notification_bp = Blueprint("notification", __name__)


# ---- POST /api/notify/send ----
# Send a manual test notification
# Body: { "to_number": "+91...", "message": "...", "channel": "sms/whatsapp/app" }
@notification_bp.route("/send", methods=["POST"])
def send_test_notification():
    """Manually trigger a test notification for testing purposes."""
    data = request.get_json()

    to_number = data.get("to_number")
    message   = data.get("message", "This is a test notification from AI Life Coach!")
    channel   = data.get("channel", "sms")

    if not to_number:
        return jsonify({"error": "to_number is required"}), 400

    success = send_notification(to_number, message, channel)

    if success:
        return jsonify({"message": f"Notification sent via {channel}"}), 200
    else:
        return jsonify({"error": "Failed to send notification. Check Twilio credentials."}), 500


# ---- GET /api/notify/schedule/<user_id> ----
# Get today's notification schedule for a user
@notification_bp.route("/schedule/<int:user_id>", methods=["GET"])
def get_notification_schedule(user_id):
    """Get today's AI-generated notification schedule for a user."""
    today = date.today().isoformat()
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT notifications_json FROM ai_plans
        WHERE user_id = ? AND plan_date = ?
        ORDER BY created_at DESC LIMIT 1
    """, (user_id, today))

    row = cursor.fetchone()
    conn.close()

    if not row or not row["notifications_json"]:
        return jsonify({"message": "No notifications found. Generate a plan first."}), 404

    notifications = json.loads(row["notifications_json"])
    return jsonify({
        "user_id": user_id,
        "date": today,
        "notifications": notifications,
        "count": len(notifications)
    }), 200
