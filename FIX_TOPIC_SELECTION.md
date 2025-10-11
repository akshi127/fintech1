# Fix for "0 Lessons Unlocked" Issue

## Problem
After choosing a topic in the topic selection page, it shows "0 lessons unlocked".

## Root Cause
The backend server needs to be restarted to:
1. Load the updated code with debug logging
2. Recognize the new `preferred_topic` column in the database

## Solution

### Step 1: Stop the Current Backend Server

Find the terminal/command prompt where the backend is running and press `Ctrl+C` to stop it.

OR use Task Manager:
1. Open Task Manager (Ctrl + Shift + Esc)
2. Find "python.exe" process (PID: 2760 or similar)
3. Right-click → End Task

### Step 2: Restart the Backend Server

Open a new PowerShell/Command Prompt window and run:

```powershell
cd c:\Users\akshi\fintech1\backend
.\venv\Scripts\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see output like:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 3: Test the Topic Selection

1. Open your browser and go to the application
2. Log in (or sign up if you haven't)
3. Complete the onboarding quiz (if not already done)
4. You'll be redirected to the topic selection page
5. Choose any topic (e.g., "Introduction to FinTech")
6. Click "Start Learning"

### Step 4: Check the Backend Logs

When you select a topic, you should see detailed debug output in the backend terminal like:

```
============================================================
Topic Selection Request from user 1
Selected topic: Introduction to FinTech
============================================================
✓ Updated profile with preferred topic

Checking Module 1: Introduction to FinTech
  Module topics: ['Introduction to FinTech']
  ✓ Topic matches! Checking lessons...
    Lesson 1: What is FinTech? (History and Evolution)
      Lesson topic: 'Introduction to FinTech'
      ✓ Topic matches! Unlocking...
      ✓ Created progress entry
    Lesson 2: Traditional Finance vs FinTech
      Lesson topic: 'Introduction to FinTech'
      ✓ Topic matches! Unlocking...
      ✓ Created progress entry
    ...

============================================================
Total lessons unlocked: 5
============================================================
```

### Expected Results by Topic

Based on Level 1 content:
- **Introduction to FinTech**: 5 lessons
- **Digital Payments**: 5 lessons  
- **Banking**: 5 lessons
- **Financial Literacy**: 5 lessons

## Verification

After selecting a topic, you should see:
- Success message: "Successfully selected [Topic Name]. X lessons unlocked!"
- Redirect to dashboard
- Unlocked lessons visible in the dashboard

## If Still Showing 0 Lessons

1. Check the backend terminal for error messages
2. Verify the database migration was successful:
   ```powershell
   cd c:\Users\akshi\fintech1\backend
   .\venv\Scripts\python.exe -c "from database import engine; from sqlalchemy import text; conn = engine.connect(); result = conn.execute(text('SELECT * FROM user_profiles LIMIT 1')); print(result.keys())"
   ```
   You should see `preferred_topic` in the column list.

3. Check if the user completed onboarding:
   ```powershell
   .\venv\Scripts\python.exe -c "from database import engine; from sqlalchemy import text; conn = engine.connect(); result = conn.execute(text('SELECT onboarding_completed, preferred_topic FROM user_profiles')); print(list(result))"
   ```

## Contact Support

If the issue persists after following these steps, provide:
1. Backend terminal logs when selecting a topic
2. Browser console errors (F12 → Console tab)
3. Network tab showing the API response (F12 → Network tab)
