# 📁 Project Structure

Complete overview of the FinTech Adaptive Learning Platform architecture.

```
fintech1/
│
├── backend/                          # FastAPI Backend
│   ├── main.py                      # Main application & routes
│   ├── database.py                  # Database connections (PostgreSQL + MongoDB)
│   ├── models.py                    # SQLAlchemy ORM models
│   ├── schemas.py                   # Pydantic validation schemas
│   ├── auth.py                      # JWT authentication logic
│   ├── adaptive_engine.py           # Core adaptive learning engine
│   ├── content_data.py              # Curriculum structure (3 levels, 12 modules)
│   ├── quiz_data.py                 # Quiz questions database
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment variables template
│   ├── .env                         # Your environment config (gitignored)
│   ├── venv/                        # Python virtual environment (gitignored)
│   └── README.md                    # Backend documentation
│
├── frontend/                         # Next.js Frontend
│   ├── app/                         # Next.js 14 App Router
│   │   ├── page.tsx                # Welcome/landing page
│   │   ├── layout.tsx              # Root layout with metadata
│   │   ├── globals.css             # Global styles & Tailwind
│   │   │
│   │   ├── login/
│   │   │   └── page.tsx            # Login page
│   │   │
│   │   ├── signup/
│   │   │   └── page.tsx            # Signup page
│   │   │
│   │   ├── onboarding/
│   │   │   └── page.tsx            # 20-question diagnostic quiz
│   │   │
│   │   ├── dashboard/
│   │   │   └── page.tsx            # Main dashboard with stats & navigation
│   │   │
│   │   ├── learn/
│   │   │   └── [level]/
│   │   │       └── [module]/
│   │   │           └── page.tsx    # Module view with lesson list
│   │   │
│   │   ├── lesson/
│   │   │   └── [level]/
│   │   │       └── [module]/
│   │   │           └── [lesson]/
│   │   │               └── page.tsx # Individual lesson content
│   │   │
│   │   └── quiz/
│   │       └── [level]/
│   │           └── [module]/
│   │               └── page.tsx    # Module quiz with results
│   │
│   ├── lib/
│   │   ├── api.ts                  # API client & axios configuration
│   │   └── utils.ts                # Utility functions
│   │
│   ├── package.json                # Node dependencies
│   ├── tailwind.config.js          # Tailwind CSS configuration
│   ├── postcss.config.js           # PostCSS configuration
│   ├── next.config.js              # Next.js configuration
│   ├── tsconfig.json               # TypeScript configuration
│   ├── .env.local.example          # Environment variables template
│   ├── .env.local                  # Your environment config (gitignored)
│   ├── node_modules/               # Node packages (gitignored)
│   ├── .next/                      # Next.js build output (gitignored)
│   └── README.md                   # Frontend documentation
│
├── README.md                        # Main project documentation
├── SETUP_GUIDE.md                   # Comprehensive setup instructions
├── QUICK_START.md                   # Quick start guide
├── PROJECT_STRUCTURE.md             # This file
├── .gitignore                       # Git ignore rules
├── start-backend.bat                # Windows script to start backend
└── start-frontend.bat               # Windows script to start frontend
```

## 🏗️ Architecture Overview

### Backend Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     FastAPI Backend                      │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   Routes     │  │     Auth     │  │   Schemas    │ │
│  │  (main.py)   │  │   (JWT)      │  │ (Pydantic)   │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
│                                                          │
│  ┌──────────────────────────────────────────────────┐  │
│  │         Adaptive Learning Engine                  │  │
│  │  - Topic-specific thresholds                      │  │
│  │  - Performance analysis                           │  │
│  │  - Personalization logic                          │  │
│  │  - AI insights generation                         │  │
│  └──────────────────────────────────────────────────┘  │
│                                                          │
│  ┌──────────────┐              ┌──────────────┐        │
│  │  PostgreSQL  │              │   MongoDB    │        │
│  │  - Users     │              │  - Analytics │        │
│  │  - Progress  │              │  - AI Data   │        │
│  │  - Quizzes   │              │  - Logs      │        │
│  └──────────────┘              └──────────────┘        │
└─────────────────────────────────────────────────────────┘
```

### Frontend Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Next.js Frontend                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────────────────────────────────────────┐  │
│  │                  App Router                       │  │
│  │  - Welcome Page                                   │  │
│  │  - Auth Pages (Login/Signup)                      │  │
│  │  - Onboarding Quiz                                │  │
│  │  - Dashboard                                      │  │
│  │  - Learning Pages (Modules/Lessons/Quizzes)      │  │
│  └──────────────────────────────────────────────────┘  │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │  Components  │  │   API Client │  │   Utilities  │ │
│  │  (Reusable)  │  │   (Axios)    │  │   (Helpers)  │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
│                                                          │
│  ┌──────────────────────────────────────────────────┐  │
│  │              Tailwind CSS Styling                 │  │
│  │  - Responsive design                              │  │
│  │  - Custom animations                              │  │
│  │  - Modern UI components                           │  │
│  └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow

### User Registration & Onboarding
```
User → Signup Page → Backend API → Create User & Profile
                                  ↓
User → Onboarding Quiz → Submit Answers → Adaptive Engine
                                          ↓
                        Analyze Performance → Update Profile
                                          ↓
                        Generate Personalized Path → Dashboard
```

### Learning Flow
```
Dashboard → View Levels → Select Module → View Lessons
                                        ↓
                              Read Lesson Content
                                        ↓
                              Mark as Complete
                                        ↓
                        Update Progress in Database
                                        ↓
                    All Lessons Complete? → Unlock Quiz
                                        ↓
                              Take Module Quiz
                                        ↓
                        Submit → Adaptive Engine Analysis
                                        ↓
                    Check Topic Thresholds → Pass/Fail
                                        ↓
                        Pass → Unlock Next Module/Level
                        Fail → Review & Retake
```

## 📊 Database Schema

### PostgreSQL Tables

**users**
- id (PK)
- email (unique)
- hashed_password
- full_name
- created_at

**user_profiles**
- id (PK)
- user_id (FK → users)
- onboarding_completed
- topic_scores (JSON)
- strengths_weaknesses (JSON)
- current_level
- current_module
- overall_progress
- adaptive_state (JSON)

**quiz_attempts**
- id (PK)
- user_id (FK → users)
- quiz_type
- level, module
- questions (JSON)
- user_answers (JSON)
- score
- topic_performance (JSON)
- passed
- threshold
- created_at

**user_progress**
- id (PK)
- user_id (FK → users)
- level, module, lesson
- completed
- completion_date
- time_spent

**content**
- id (PK)
- content_type
- level, module, lesson
- title, description
- content_body / question_text
- topic, difficulty
- tags (JSON)

## 🎨 Component Hierarchy

### Dashboard Page
```
DashboardPage
├── Header (Navigation + Logout)
├── StatCard × 4 (Level, Lessons, Quizzes, Progress)
├── ProgressBar (Overall progress)
├── AIInsights (Personalized feedback)
├── LevelCard × 3
│   └── ModuleCard × 4
│       └── Progress indicators
├── RecentQuizScores
└── Sidebar
    ├── Strengths widget
    ├── Focus Areas widget
    └── Topic Mastery charts
```

### Quiz Page
```
QuizPage
├── Header (Progress bar)
├── QuestionCard
│   ├── Topic badge
│   ├── Question text
│   └── Options (4 choices)
├── Navigation (Previous/Next)
└── ResultScreen (on submit)
    ├── Score display
    ├── Topic performance
    ├── Strengths/Weaknesses
    └── AI feedback
```

## 🔐 Security Layers

1. **Authentication**: JWT tokens with expiration
2. **Password**: Bcrypt hashing
3. **API**: CORS protection
4. **Database**: SQL injection prevention (ORM)
5. **Input**: Pydantic validation
6. **Environment**: Sensitive data in .env files

## 🚀 Deployment Architecture

```
┌──────────────────────────────────────────────────┐
│                  Production                       │
├──────────────────────────────────────────────────┤
│                                                   │
│  Frontend (Vercel)                                │
│  ↓                                                │
│  Backend (Heroku/AWS)                             │
│  ↓                                                │
│  PostgreSQL (Heroku Postgres/AWS RDS)             │
│  MongoDB (MongoDB Atlas)                          │
│                                                   │
└──────────────────────────────────────────────────┘
```

## 📦 Key Dependencies

### Backend
- **fastapi**: Web framework
- **uvicorn**: ASGI server
- **sqlalchemy**: ORM
- **psycopg2**: PostgreSQL driver
- **pymongo**: MongoDB driver
- **python-jose**: JWT handling
- **passlib**: Password hashing

### Frontend
- **next**: React framework
- **react**: UI library
- **axios**: HTTP client
- **tailwindcss**: Styling
- **lucide-react**: Icons
- **typescript**: Type safety

## 🎯 Key Features Implementation

### Adaptive Learning
- **File**: `backend/adaptive_engine.py`
- **Logic**: Topic-specific thresholds, performance analysis
- **Output**: Personalized lesson plans, AI insights

### Progress Tracking
- **Tables**: `user_progress`, `user_profiles`
- **Updates**: Real-time on lesson completion, quiz submission
- **Display**: Dashboard widgets, progress bars

### Quiz System
- **Storage**: `quiz_data.py`, `content` table
- **Logic**: Dynamic question selection, threshold checking
- **Results**: Detailed feedback, next actions

---

**This structure ensures scalability, maintainability, and clear separation of concerns.**
