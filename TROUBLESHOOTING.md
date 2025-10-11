# 🔧 Troubleshooting Guide

## Error: "Application error: a client-side exception has occurred"

This error means the **frontend (Next.js) cannot connect to the backend server**.

---

## ✅ Solution Steps

### **Step 1: Check if Backend is Running**

Open a terminal and check if the backend server is running on `http://localhost:8000`

```bash
# Navigate to backend
cd backend

# Start the backend server
python main.py
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### **Step 2: Check if Frontend is Running**

Open another terminal and check if frontend is running on `http://localhost:3000`

```bash
# Navigate to frontend
cd frontend

# Start the frontend server
npm run dev
```

**Expected output:**
```
  ▲ Next.js 14.x.x
  - Local:        http://localhost:3000
  - Ready in X.Xs
```

### **Step 3: Verify Both Servers**

- **Backend:** http://localhost:8000/docs (should show API documentation)
- **Frontend:** http://localhost:3000 (should show your app)

---

## 🐛 Common Issues

### **Issue 1: Backend Not Running**

**Symptoms:**
- Frontend shows "Application error"
- Cannot login or access features
- API calls fail

**Solution:**
```bash
cd backend
python main.py
```

### **Issue 2: Port Already in Use**

**Error:**
```
Address already in use
```

**Solution:**

**Windows:**
```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F

# Restart backend
python main.py
```

**Linux/Mac:**
```bash
# Find and kill process
lsof -ti:8000 | xargs kill -9

# Restart backend
python main.py
```

### **Issue 3: Database Connection Error**

**Error:**
```
Could not connect to database
```

**Solution:**
1. Check if PostgreSQL is running
2. Verify `.env` file has correct database credentials
3. Create database if it doesn't exist:

```sql
CREATE DATABASE fintech_learning;
```

### **Issue 4: Missing Dependencies**

**Error:**
```
ModuleNotFoundError: No module named 'X'
```

**Solution:**
```bash
cd backend
pip install -r requirements.txt
```

### **Issue 5: Frontend Build Error**

**Error:**
```
Module not found
```

**Solution:**
```bash
cd frontend
npm install
npm run dev
```

---

## 🔍 Debugging Steps

### **1. Check Backend Health**

Open browser and go to:
```
http://localhost:8000/docs
```

Should show FastAPI Swagger documentation.

### **2. Check Frontend Console**

1. Open browser DevTools (F12)
2. Go to Console tab
3. Look for error messages
4. Common errors:
   - `Failed to fetch` → Backend not running
   - `Network error` → Wrong API URL
   - `401 Unauthorized` → Token expired, login again

### **3. Check Network Tab**

1. Open DevTools → Network tab
2. Try to perform an action
3. Look for failed requests (red)
4. Click on failed request to see details

### **4. Check Backend Logs**

Look at the terminal where backend is running for error messages.

---

## 📋 Quick Checklist

Before asking for help, verify:

- [ ] Backend server is running (`python main.py`)
- [ ] Frontend server is running (`npm run dev`)
- [ ] Database is running (PostgreSQL)
- [ ] `.env` file exists and has correct values
- [ ] All dependencies installed
- [ ] No port conflicts
- [ ] Browser console shows no errors

---

## 🚀 Fresh Start (Nuclear Option)

If nothing works, try a complete restart:

### **1. Stop Everything**
```bash
# Stop backend (Ctrl+C in backend terminal)
# Stop frontend (Ctrl+C in frontend terminal)
```

### **2. Clean and Reinstall**

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
rm -rf node_modules .next
npm install
```

### **3. Restart Servers**

**Terminal 1 (Backend):**
```bash
cd backend
python main.py
```

**Terminal 2 (Frontend):**
```bash
cd frontend
npm run dev
```

### **4. Clear Browser Cache**
- Press Ctrl+Shift+Delete
- Clear cache and cookies
- Reload page (Ctrl+F5)

---

## 💡 Still Having Issues?

### **Check These:**

1. **Environment Variables**
   - Backend `.env` file exists
   - Frontend `.env.local` has correct API URL

2. **Firewall/Antivirus**
   - May be blocking ports 3000 or 8000
   - Temporarily disable to test

3. **Python Version**
   - Requires Python 3.8+
   - Check: `python --version`

4. **Node Version**
   - Requires Node 16+
   - Check: `node --version`

---

## 📞 Getting Help

When reporting issues, include:

1. **Error message** (exact text)
2. **Browser console** (screenshot or copy)
3. **Backend logs** (terminal output)
4. **Steps to reproduce**
5. **What you've already tried**

---

## ✅ Success Indicators

Everything is working when:

- ✅ Backend shows: `Uvicorn running on http://127.0.0.1:8000`
- ✅ Frontend shows: `Ready in X.Xs`
- ✅ Can access http://localhost:3000
- ✅ Can login successfully
- ✅ Chatbot responds to messages
- ✅ No errors in browser console

---

**Last Updated:** October 11, 2025  
**For:** FinTech Learning Platform
