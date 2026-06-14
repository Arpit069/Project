# ============================================================
# models/database.py
# SQLite Database Setup — stores user profiles + sleep logs
# Uses sqlite3 (built into Python, no install needed)
# ============================================================

import sqlite3
import os

# Path to the SQLite database file
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "life_coach.db")


def get_connection():
    """Open and return a database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Makes rows act like dictionaries
    return conn


def init_db():
    """Create all database tables if they don't already exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # ---- Table 1: User Profiles ----
    # Stores all user inputs from the 5 input categories
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name       TEXT NOT NULL,
            age             INTEGER,
            gender          TEXT,
            height_cm       REAL,
            weight_kg       REAL,
            body_type       TEXT,
            medical_conditions TEXT,
            food_allergies  TEXT,

            diet_type       TEXT,
            meals_per_day   INTEGER,
            water_litres    REAL,
            junk_food_days  INTEGER,
            cuisine_pref    TEXT,

            sleep_time      TEXT,
            wake_time       TEXT,
            sleep_quality   TEXT,
            takes_naps      TEXT,

            currently_exercising TEXT,
            exercise_type   TEXT,
            exercise_days   INTEGER,
            fitness_goal    TEXT,
            fitness_level   TEXT,

            work_type       TEXT,
            work_hours      INTEGER,
            phone_hours     REAL,
            screen_before_bed TEXT,
            stress_level    INTEGER,
            current_mood    TEXT,

            phone_number    TEXT,
            whatsapp_number TEXT,
            created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # ---- Table 2: Sleep Logs ----
    # Stores daily sleep hours so AI can adjust next-day plans
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sleep_logs (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            log_date    TEXT NOT NULL,
            sleep_hours REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # ---- Table 3: AI Generated Plans ----
    # Stores the plan Claude AI returns for each user
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ai_plans (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id         INTEGER NOT NULL,
            plan_date       TEXT NOT NULL,
            schedule_json   TEXT,
            meal_plan_json  TEXT,
            workout_json    TEXT,
            notifications_json TEXT,
            health_score    INTEGER,
            created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Database initialized successfully.")
