# Backend Restart Required

## What Changed
- Added `preferred_topic` column to the `user_profiles` table
- Database migration has been applied successfully
- Backend code has been updated to support topic selection

## How to Restart the Backend

### Option 1: Using Task Manager
1. Open Task Manager (Ctrl + Shift + Esc)
2. Find the Python process running on port 8000 (PID: 2760)
3. End the process
4. Navigate to `c:\Users\akshi\fintech1\backend`
5. Run: `.\venv\Scripts\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000`

### Option 2: Using PowerShell
```powershell
# Stop the current backend process
taskkill /PID 2760 /F

# Navigate to backend directory
cd c:\Users\akshi\fintech1\backend

# Start the backend server
.\venv\Scripts\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Option 3: If using a terminal/IDE
- Simply stop the current backend process (Ctrl+C)
- Restart it with the same command you used before

## Verify Backend is Running
After restarting, test the backend:
```powershell
curl http://localhost:8000/api/quiz/onboarding
```

You should see a 401 Unauthorized response (which is correct - it means the endpoint is working but requires authentication).

## Frontend Changes
The frontend has been updated with:
- Better error handling for authentication issues
- Proper error messages if quiz fails to load
- Validation to ensure questions are loaded before rendering

## Testing the Fix
1. Restart the backend server (see above)
2. Log in to the application
3. Navigate to the onboarding quiz
4. The quiz should now load without errors
5. After completing the quiz, you'll be redirected to topic selection
