# 🚀 Quick Start Guide

Get the FinTech Learning Platform running in 5 minutes!

## ⚡ Prerequisites

Make sure you have installed:
- ✅ Python 3.9+
- ✅ Node.js 18+
- ✅ PostgreSQL (running)
- ✅ MongoDB (running or Atlas account)

## 🏃 Quick Setup

### 1️⃣ Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
```

**Edit `.env` file** with your database credentials:
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/fintech_learning
MONGODB_URL=mongodb://localhost:27017
SECRET_KEY=change-this-to-a-secure-random-string-min-32-chars
```

**Create PostgreSQL database:**
```sql
CREATE DATABASE fintech_learning;
```

### 2️⃣ Frontend Setup (2 minutes)

```bash
# Open new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install

# Create .env.local
copy .env.local.example .env.local
```

**Edit `.env.local`:**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 3️⃣ Start the Platform (1 minute)

**Option A: Use batch scripts (Windows)**
- Double-click `start-backend.bat`
- Double-click `start-frontend.bat`

**Option B: Manual start**

Terminal 1 (Backend):
```bash
cd backend
venv\Scripts\activate
python main.py
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

### 4️⃣ Access the Platform

🌐 **Open browser:** http://localhost:3000

✨ **You're ready!**

## 🎯 First Steps

1. **Sign Up** - Create your account
2. **Take Quiz** - Complete the 20-question diagnostic quiz
3. **View Dashboard** - See your personalized learning path
4. **Start Learning** - Begin with Level 1, Module 1

## 📊 Verify Everything Works

- ✅ Backend API: http://localhost:8000
- ✅ API Docs: http://localhost:8000/docs
- ✅ Frontend: http://localhost:3000
- ✅ Can create account
- ✅ Can login
- ✅ Quiz loads and submits
- ✅ Dashboard shows progress

## 🐛 Common Issues

**Backend won't start:**
- Check PostgreSQL is running
- Verify `.env` database credentials
- Ensure virtual environment is activated

**Frontend won't start:**
- Run `npm install` again
- Check port 3000 is available
- Verify `.env.local` exists

**Can't connect to API:**
- Ensure backend is running on port 8000
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- Verify no firewall blocking

## 📚 Next Steps

- Read full [README.md](README.md) for detailed documentation
- Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for comprehensive setup
- Explore API docs at http://localhost:8000/docs

## 🎉 That's It!

You now have a fully functional AI-powered adaptive learning platform!

**Happy Learning! 🚀**
