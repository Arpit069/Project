# 🧠 AI Personal Life Coach — Backend

> **BSc AIML Term Project 2026**  
> Smart Health, Nutrition & Lifestyle AI System  
> Built with: **Python (Flask) + Claude AI + APScheduler + Twilio + SQLite**

---

## 📁 Project Structure

```
ai_life_coach_backend/
│
├── app.py                          # Main Flask app entry point
├── requirements.txt                # All Python dependencies
├── Procfile                        # Deployment config (Render/Railway)
├── .env.example                    # Copy this to .env with your keys
├── .gitignore
│
├── models/
│   └── database.py                 # SQLite DB setup (users, sleep_logs, ai_plans)
│
├── routes/
│   ├── user_routes.py              # POST/GET user profiles
│   ├── coach_routes.py             # POST generate AI plan, GET history
│   ├── sleep_routes.py             # POST log sleep, GET history
│   └── notification_routes.py     # POST manual notify, GET schedule
│
├── services/
│   ├── prompt_builder.py           # Builds structured Claude AI prompt
│   └── claude_service.py          # Calls Anthropic API, parses JSON
│
├── utils/
│   └── health_score.py            # BMI + rule-based health score calculator
│
└── notifications/
    ├── twilio_service.py           # Sends SMS + WhatsApp via Twilio
    └── scheduler.py               # APScheduler — fires notifications every minute
```

---

## ⚙️ API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/api/user/save` | Save new user profile |
| GET | `/api/user/<id>` | Get user by ID |
| GET | `/api/user/all` | List all users |
| POST | `/api/coach/generate` | Generate full AI life plan |
| GET | `/api/coach/today/<id>` | Get today's plan |
| GET | `/api/coach/history/<id>` | Get past 30 plans |
| POST | `/api/sleep/log` | Log sleep hours |
| GET | `/api/sleep/history/<id>` | Get sleep chart data |
| POST | `/api/notify/send` | Send test notification |
| GET | `/api/notify/schedule/<id>` | View today's notifications |

---

## 🚀 Local Setup (Step by Step)

### Step 1 — Clone Your Repo
```bash
git clone https://github.com/YOUR_USERNAME/ai-life-coach-backend.git
cd ai-life-coach-backend
```

### Step 2 — Create Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### Step 3 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Set Up Environment Variables
```bash
cp .env.example .env
# Now open .env and fill in your API keys
```

### Step 5 — Run the App
```bash
python app.py
```
App runs at: `http://localhost:5000`

---

## 🧪 Test the API (Using Postman or curl)

### Save a User
```bash
curl -X POST http://localhost:5000/api/user/save \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Rahul Sharma",
    "age": 22,
    "gender": "Male",
    "height_cm": 175,
    "weight_kg": 70,
    "body_type": "Average",
    "diet_type": "Non-Veg",
    "meals_per_day": 3,
    "water_litres": 2.0,
    "junk_food_days": 2,
    "cuisine_pref": "Indian",
    "sleep_time": "23:30",
    "wake_time": "06:30",
    "sleep_quality": "Good",
    "takes_naps": "No",
    "currently_exercising": "Yes",
    "exercise_type": "Gym",
    "exercise_days": 4,
    "fitness_goal": "Gain Muscle",
    "fitness_level": "Intermediate",
    "work_type": "Sitting",
    "work_hours": 8,
    "phone_hours": 4,
    "screen_before_bed": "No",
    "stress_level": 5,
    "current_mood": "Happy",
    "phone_number": "+919876543210",
    "whatsapp_number": "+919876543210"
  }'
```

### Generate AI Plan
```bash
curl -X POST http://localhost:5000/api/coach/generate \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "sleep_hours_last_night": 7}'
```

### Log Sleep
```bash
curl -X POST http://localhost:5000/api/sleep/log \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "sleep_hours": 6.5}'
```

---

## 🌐 Deploy to Render (Free)

1. Push code to GitHub (see GitHub guide below)
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Set these settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Add Environment Variables (from your `.env` file)
6. Click **Deploy** — your backend will be live in ~3 minutes!
