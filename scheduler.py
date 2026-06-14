# ============================================================
# notifications/scheduler.py
# Sets up APScheduler to fire daily notifications at exact times
# Times are based on user's personal schedule from Claude's plan
# ============================================================

import json
from datetime import datetime
from models.database import get_connection
from notifications.twilio_service import send_notification


def send_all_daily_notifications():
    """
    Called once per minute by APScheduler.
    Checks if any notification from today's plan should fire RIGHT NOW.
    """
    now_str = datetime.now().strftime("%I:%M %p").lstrip("0")  # e.g. "6:15 AM"
    today = datetime.now().date().isoformat()

    conn = get_connection()
    cursor = conn.cursor()

    # Get all plans generated today
    cursor.execute("""
        SELECT ap.user_id, ap.notifications_json,
               u.phone_number, u.whatsapp_number, u.full_name
        FROM ai_plans ap
        JOIN users u ON ap.user_id = u.id
        WHERE ap.plan_date = ?
    """, (today,))

    plans = cursor.fetchall()
    conn.close()

    for plan in plans:
        if not plan["notifications_json"]:
            continue

        notifications = json.loads(plan["notifications_json"])
        user_name     = plan["full_name"]
        phone         = plan["phone_number"]
        whatsapp      = plan["whatsapp_number"]

        for notif in notifications:
            notif_time = notif.get("time", "").strip()
            message    = notif.get("message", "")
            channel    = notif.get("channel", "app").lower()

            # Check if this notification should fire now
            if notif_time == now_str:
                print(f"🔔 Firing notification for {user_name}: [{channel}] {message}")

                # Determine which number to use
                to_number = whatsapp if channel == "whatsapp" else phone

                if to_number:
                    send_notification(to_number, f"🌟 {message}", channel)
                else:
                    print(f"   ⚠️  No phone number for {user_name}, skipping {channel}")


def setup_notification_jobs(scheduler):
    """
    Register the notification checker job with APScheduler.
    Runs every minute to check if any notification needs to fire.
    """
    scheduler.add_job(
        func=send_all_daily_notifications,
        trigger="interval",
        minutes=1,
        id="daily_notifications",
        name="Check and send daily notifications",
        replace_existing=True
    )
    print("✅ Notification scheduler set up — checking every minute.")
