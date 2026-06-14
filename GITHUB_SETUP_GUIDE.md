# 📦 GitHub Repository Setup Guide
## AI Personal Life Coach — Backend

---

## PART 1 — SET UP GITHUB REPOSITORY

### Step 1: Create a GitHub Account (if you don't have one)
- Go to https://github.com
- Click **Sign Up**
- Use your college email for student benefits

---

### Step 2: Create a New Repository on GitHub
1. Log into GitHub
2. Click the **green "+ New"** button (top-left)
3. Fill in these details:
   - **Repository name:** `ai-life-coach-backend`
   - **Description:** `AI Personal Life Coach — BSc AIML Term Project 2026`
   - **Visibility:** ✅ Public (so your examiner can see it)
   - **Initialize:** ❌ Do NOT check "Add a README" (you already have one)
4. Click **Create Repository**
5. Copy the repo URL shown — it will look like:
   `https://github.com/YOUR_USERNAME/ai-life-coach-backend.git`

---

## PART 2 — PUSH YOUR CODE TO GITHUB

Open your terminal / command prompt and run these commands **one by one**:

### Step 3: Open the Backend Folder in Terminal
```bash
cd path/to/ai_life_coach_backend
# Example on Windows: cd C:\Users\Rahul\Desktop\ai_life_coach_backend
# Example on Mac:     cd ~/Desktop/ai_life_coach_backend
```

### Step 4: Initialize Git
```bash
git init
```
This turns your folder into a Git repository.

### Step 5: Set Your Git Identity (first time only)
```bash
git config --global user.name "Your Full Name"
git config --global user.email "youremail@example.com"
```

### Step 6: Add ALL Files to Git
```bash
git add .
```
The `.` means "add everything". Git will skip files listed in `.gitignore`.

### Step 7: Create Your First Commit
```bash
git commit -m "Initial commit: AI Life Coach backend with Flask + Claude AI"
```
A commit is like a saved snapshot of your code.

### Step 8: Connect to Your GitHub Repository
```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-life-coach-backend.git
```
Replace `YOUR_USERNAME` with your actual GitHub username.

### Step 9: Push Code to GitHub
```bash
git branch -M main
git push -u origin main
```
- `git branch -M main` — renames your branch to "main"
- `git push -u origin main` — uploads your code to GitHub

✅ **Done! Your code is now on GitHub.**  
Visit `https://github.com/YOUR_USERNAME/ai-life-coach-backend` to see it.

---

## PART 3 — FOLDER STRUCTURE ON GITHUB

After pushing, your repo should look exactly like this:

```
ai-life-coach-backend/
│
├── 📄 app.py                    ← Main entry point
├── 📄 requirements.txt          ← Python packages list
├── 📄 Procfile                  ← For Render deployment
├── 📄 .env.example              ← API keys template (safe to commit)
├── 📄 .gitignore                ← Hides .env and .db from GitHub
├── 📄 README.md                 ← Project documentation
│
├── 📁 models/
│   ├── __init__.py
│   └── database.py              ← SQLite DB (users, sleep, plans)
│
├── 📁 routes/
│   ├── __init__.py
│   ├── user_routes.py           ← /api/user/*
│   ├── coach_routes.py          ← /api/coach/*
│   ├── sleep_routes.py          ← /api/sleep/*
│   └── notification_routes.py  ← /api/notify/*
│
├── 📁 services/
│   ├── __init__.py
│   ├── prompt_builder.py        ← Builds Claude AI prompt
│   └── claude_service.py       ← Calls Anthropic API
│
├── 📁 utils/
│   ├── __init__.py
│   └── health_score.py         ← BMI + Health score calculator
│
└── 📁 notifications/
    ├── __init__.py
    ├── twilio_service.py        ← SMS + WhatsApp sender
    └── scheduler.py            ← APScheduler job setup
```

**❌ These files should NOT appear on GitHub** (they're in .gitignore):
- `.env` — contains your secret API keys
- `life_coach.db` — contains user data
- `venv/` — Python virtual environment (too large)
- `__pycache__/` — Python cache files

---

## PART 4 — HOW TO UPDATE YOUR CODE

Every time you make changes and want to save them to GitHub:

```bash
# 1. Stage your changes
git add .

# 2. Commit with a message describing what you changed
git commit -m "Add sleep tracking feature"

# 3. Push to GitHub
git push
```

---

## PART 5 — USEFUL GIT COMMANDS

| Command | What It Does |
|---------|-------------|
| `git status` | Shows which files have changed |
| `git log --oneline` | Shows commit history |
| `git diff` | Shows exact line-by-line changes |
| `git pull` | Downloads latest code from GitHub |
| `git add filename.py` | Stage one specific file |
| `git reset HEAD~1` | Undo last commit (keeps changes) |

---

## PART 6 — PROTECT YOUR API KEYS

⚠️ **VERY IMPORTANT:** Never put your real API keys in code files.

### How Keys Are Protected in This Project:
1. **`.env` file** — stores your real keys → listed in `.gitignore` → never uploaded
2. **`.env.example` file** — template with fake values → safe to upload to GitHub
3. **`os.getenv()`** in code — reads keys from `.env` at runtime

### If You Accidentally Push API Keys:
1. Immediately go to Anthropic/Twilio console and **regenerate your keys**
2. The old leaked keys will be invalid
3. Update your `.env` with new keys

---

## PART 7 — DEPLOY BACKEND ON RENDER (FREE)

### Step 1: Sign up at render.com with your GitHub account

### Step 2: Create New Web Service
- Dashboard → **New** → **Web Service**
- Connect GitHub → Select `ai-life-coach-backend` repo
- Branch: `main`

### Step 3: Configure the Service
| Setting | Value |
|---------|-------|
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Plan | Free |

### Step 4: Add Environment Variables
In the Render dashboard → **Environment** tab, add:
```
ANTHROPIC_API_KEY = sk-ant-your-real-key
TWILIO_ACCOUNT_SID = ACxxxxxx
TWILIO_AUTH_TOKEN = your_token
TWILIO_PHONE_NUMBER = +1234567890
TWILIO_WHATSAPP_NUMBER = whatsapp:+14155238886
```

### Step 5: Deploy
Click **Create Web Service** → Render will build and deploy automatically.

Your backend URL will be:
`https://ai-life-coach-backend.onrender.com`

### Step 6: Update React Frontend
In your React app, change the API base URL to your Render URL:
```javascript
const API_BASE = "https://ai-life-coach-backend.onrender.com";
```

---

## PART 8 — FOR YOUR BSc PRESENTATION

### What to Show Examiners:
1. **GitHub repo** — show the folder structure and code files
2. **Postman** — demo a live API call to `/api/coach/generate`
3. **React frontend** — show the full user flow
4. **Phone** — show a live WhatsApp/SMS notification arriving

### One-Line Project Summary:
*"An AI-powered personal life coach that takes 30+ user inputs across health, food, sleep, and lifestyle — sends all data to Claude AI via the Anthropic API — and generates a fully personalized daily schedule, meal plan, workout plan, and smart notifications, all in real time."*
