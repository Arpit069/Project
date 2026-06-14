# ============================================================
# AI Personal Life Coach - Main Flask App
# BSc AIML Term Project 2026
# Backend: Python + Flask + Claude AI + APScheduler
# ============================================================

from flask import Flask
from flask_cors import CORS
from apscheduler.schedulers.background import BackgroundScheduler
import atexit

from routes.user_routes import user_bp
from routes.coach_routes import coach_bp
from routes.sleep_routes import sleep_bp
from routes.notification_routes import notification_bp
from models.database import init_db
from notifications.scheduler import setup_notification_jobs

# ---- Create Flask App ----
app = Flask(__name__)
CORS(app)  # Allow React frontend to connect

# ---- Register All Route Blueprints ----
app.register_blueprint(user_bp,         prefix="/api/user")
app.register_blueprint(coach_bp,        prefix="/api/coach")
app.register_blueprint(sleep_bp,        prefix="/api/sleep")
app.register_blueprint(notification_bp, prefix="/api/notify")

# ---- Initialize Database ----
init_db()

# ---- Start Background Notification Scheduler ----
scheduler = BackgroundScheduler()
setup_notification_jobs(scheduler)
scheduler.start()

# Shut down scheduler cleanly when app exits
atexit.register(lambda: scheduler.shutdown())

# ---- Home Route (Health Check) ----
@app.route("/")
def home():
    return {"status": "ok", "message": "AI Life Coach Backend is Running!"}

# ---- Run the App ----
if __name__ == "__main__":
    app.run(debug=True, port=5000)
