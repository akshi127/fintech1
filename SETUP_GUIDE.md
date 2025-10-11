# Complete Setup Guide - FinTech Adaptive Learning Platform

This guide will walk you through setting up the entire platform from scratch.

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] Python 3.9 or higher installed
- [ ] Node.js 18 or higher installed
- [ ] PostgreSQL 14+ installed and running
- [ ] MongoDB 6+ installed and running (or MongoDB Atlas account)
- [ ] Git installed
- [ ] Code editor (VS Code recommended)

## 🔧 Step-by-Step Setup

### Step 1: Clone or Navigate to Project

```bash
cd c:/Users/akshi/fintech1
```

### Step 2: Database Setup

#### PostgreSQL Setup

1. **Start PostgreSQL service**
   ```bash
   # Windows (if using PostgreSQL service)
   # Services → PostgreSQL → Start
   
   # Or using pg_ctl
   pg_ctl -D "C:\Program Files\PostgreSQL\14\data" start
   ```

2. **Create database**
   ```bash
   # Open psql
   psql -U postgres
   
   # Create database
   CREATE DATABASE fintech_learning;
   
   # Create user (optional)
   CREATE USER fintech_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE fintech_learning TO fintech_user;
   
   # Exit
   \q
   ```

3. **Verify connection**
   ```bash
   psql -U postgres -d fintech_learning -c "SELECT version();"
   ```

#### MongoDB Setup

**Option A: Local MongoDB**
```bash
# Start MongoDB service
# Windows: Services → MongoDB → Start

# Or using mongod
mongod --dbpath "C:\data\db"

# Verify
mongosh
> show dbs
> exit
```

**Option B: MongoDB Atlas (Cloud)**
1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create free cluster
3. Get connection string
4. Whitelist your IP address

### Step 3: Backend Setup

1. **Navigate to backend**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # You should see (venv) in your terminal
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create .env file**
   ```bash
   # Copy example
   copy .env.example .env
   
   # Edit .env with your settings
   notepad .env
   ```

6. **Configure .env file**
   ```env
   # PostgreSQL - Update with your credentials
   DATABASE_URL=postgresql://postgres:your_password@localhost:5432/fintech_learning
   
   # MongoDB - Local or Atlas
   MONGODB_URL=mongodb://localhost:27017
   # OR for Atlas:
   # MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/
   MONGODB_DB=fintech_learning
   
   # JWT Secret - Generate a secure random string
   SECRET_KEY=your-super-secret-key-min-32-chars-long-change-this
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   
   # OpenAI (Optional - for enhanced AI insights)
   OPENAI_API_KEY=sk-your-key-here
   ```

7. **Test backend**
   ```bash
   python main.py
   ```
   
   You should see:
   ```
   INFO:     Started server process
   INFO:     Uvicorn running on http://0.0.0.0:8000
   ```

8. **Verify API**
   - Open browser: http://localhost:8000
   - Should see: `{"message": "FinTech Adaptive Learning Platform API", "status": "running"}`
   - API docs: http://localhost:8000/docs

### Step 4: Frontend Setup

1. **Open new terminal** (keep backend running)

2. **Navigate to frontend**
   ```bash
   cd c:/Users/akshi/fintech1/frontend
   ```

3. **Install dependencies**
   ```bash
   npm install
   ```
   
   This may take a few minutes...

4. **Create .env.local file**
   ```bash
   copy .env.local.example .env.local
   notepad .env.local
   ```

5. **Configure .env.local**
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

6. **Run development server**
   ```bash
   npm run dev
   ```
   
   You should see:
   ```
   ▲ Next.js 14.0.3
   - Local:        http://localhost:3000
   - Ready in 2.5s
   ```

7. **Open application**
   - Browser: http://localhost:3000
   - You should see the welcome page!

### Step 5: Test the Platform

1. **Create an account**
   - Click "Get Started" or "Sign Up"
   - Fill in: Name, Email, Password
   - Click "Create Account"

2. **Take onboarding quiz**
   - Answer 20 questions
   - Review your results
   - See your strengths/weaknesses

3. **Explore dashboard**
   - View your progress
   - See AI insights
   - Check available levels

4. **Start learning**
   - Click on Level 1, Module 1
   - Read a lesson
   - Mark it complete
   - Take the module quiz

## 🐛 Troubleshooting

### Backend Issues

**Error: "could not connect to server"**
```bash
# Check PostgreSQL is running
# Windows: Services → PostgreSQL → Status

# Check connection string in .env
# Verify username, password, host, port, database name
```

**Error: "ModuleNotFoundError"**
```bash
# Ensure virtual environment is activated
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

**Error: "Table doesn't exist"**
```bash
# Tables are auto-created on first run
# If issues, check DATABASE_URL is correct
# Restart the server: python main.py
```

### Frontend Issues

**Error: "Cannot find module"**
```bash
# Delete node_modules and reinstall
rm -rf node_modules
npm install
```

**Error: "API connection failed"**
```bash
# Check backend is running on port 8000
# Verify NEXT_PUBLIC_API_URL in .env.local
# Check CORS settings in backend
```

**Styling not working**
```bash
# Rebuild Tailwind
npm run build
npm run dev
```

### Database Issues

**PostgreSQL connection refused**
```bash
# Check service is running
# Verify port 5432 is not blocked
# Check pg_hba.conf for authentication settings
```

**MongoDB connection timeout**
```bash
# Check MongoDB service is running
# For Atlas: verify IP whitelist
# Check connection string format
```

## 🚀 Production Deployment

### Backend Deployment (Heroku Example)

```bash
cd backend

# Create Procfile
echo "web: uvicorn main:app --host 0.0.0.0 --port $PORT" > Procfile

# Login to Heroku
heroku login

# Create app
heroku create fintech-learning-api

# Add PostgreSQL
heroku addons:create heroku-postgresql:mini

# Set environment variables
heroku config:set SECRET_KEY=your-secret-key
heroku config:set MONGODB_URL=your-mongodb-atlas-url

# Deploy
git push heroku main

# Open
heroku open
```

### Frontend Deployment (Vercel)

```bash
cd frontend

# Install Vercel CLI
npm i -g vercel

# Login
vercel login

# Deploy
vercel

# Set environment variable in Vercel dashboard
# NEXT_PUBLIC_API_URL=https://your-api.herokuapp.com

# Deploy to production
vercel --prod
```

## 📊 Verify Everything Works

### Checklist

- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:3000
- [ ] Can create account
- [ ] Can login
- [ ] Onboarding quiz loads
- [ ] Quiz submission works
- [ ] Dashboard shows data
- [ ] Can view lessons
- [ ] Can complete lessons
- [ ] Can take module quiz
- [ ] Progress updates correctly

## 🎉 Success!

Your FinTech Adaptive Learning Platform is now running!

### Next Steps

1. **Customize Content**: Edit `backend/content_data.py` to add more lessons
2. **Add Quiz Questions**: Update `backend/quiz_data.py` with more questions
3. **Enhance UI**: Modify frontend components in `frontend/app/`
4. **Configure AI**: Add OpenAI API key for enhanced insights
5. **Deploy**: Follow production deployment steps above

## 📚 Additional Resources

- **Backend API Docs**: http://localhost:8000/docs
- **Project README**: See main README.md
- **Backend README**: See backend/README.md
- **Frontend README**: See frontend/README.md

## 💡 Tips

- Keep both terminals open (backend + frontend)
- Use VS Code for better development experience
- Install extensions: Python, ESLint, Tailwind CSS IntelliSense
- Check browser console for frontend errors
- Check terminal for backend errors
- Use Postman to test API endpoints

## 🆘 Getting Help

If you encounter issues:

1. Check error messages carefully
2. Review this guide step-by-step
3. Verify all prerequisites are installed
4. Check database connections
5. Ensure ports 3000 and 8000 are available
6. Review logs in terminal

---

**Happy Learning! 🚀**
