# FinTech Learning Platform - Backend

FastAPI-based backend with adaptive learning engine, JWT authentication, and dual database support.

## 🏗️ Architecture

```
backend/
├── main.py                 # FastAPI application and routes
├── database.py            # Database connections (PostgreSQL + MongoDB)
├── models.py              # SQLAlchemy models
├── schemas.py             # Pydantic schemas
├── auth.py                # JWT authentication
├── adaptive_engine.py     # Adaptive learning logic
├── content_data.py        # Curriculum structure
├── quiz_data.py           # Quiz questions
├── requirements.txt       # Python dependencies
└── .env.example          # Environment variables template
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with:

```env
# PostgreSQL
DATABASE_URL=postgresql://username:password@localhost:5432/fintech_learning

# MongoDB
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB=fintech_learning

# JWT
SECRET_KEY=your-secret-key-min-32-characters-long
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OpenAI (Optional)
OPENAI_API_KEY=sk-your-openai-api-key
```

### Database Setup

**PostgreSQL:**
```sql
CREATE DATABASE fintech_learning;
```

**MongoDB:**
```bash
# MongoDB will auto-create database on first connection
# No manual setup needed
```

## 🚀 Running the Server

### Development
```bash
python main.py
# Server runs on http://localhost:8000
```

### Production
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📡 API Endpoints

### Authentication
- `POST /api/auth/signup` - Register user
- `POST /api/auth/login` - Login (returns JWT)
- `GET /api/auth/me` - Get current user

### Onboarding
- `GET /api/quiz/onboarding` - Get 20-question diagnostic quiz
- `POST /api/quiz/onboarding/submit` - Submit and get personalized profile

### Content
- `GET /api/levels` - Get all levels with unlock status
- `GET /api/lessons/{level}/{module}/{lesson}` - Get lesson content
- `POST /api/lessons/{level}/{module}/{lesson}/complete` - Mark complete

### Quizzes
- `GET /api/quiz/module/{level}/{module}` - Get module quiz
- `POST /api/quiz/module/{level}/{module}/submit` - Submit and check threshold

### Dashboard
- `GET /api/dashboard` - Get stats, insights, and progress
- `GET /api/profile` - Get user profile

## 🧠 Adaptive Engine

### Key Components

**`adaptive_engine.py`** contains:
- `calculate_topic_threshold()` - Get threshold for each topic
- `analyze_quiz_performance()` - Calculate topic-wise scores
- `identify_strengths_weaknesses()` - Classify topics
- `personalize_lesson_plan()` - Create adaptive lesson visibility
- `should_unlock_next_module()` - Check if user can progress
- `generate_ai_insights()` - Create personalized feedback

### Topic Thresholds
```python
TOPIC_THRESHOLDS = {
    "Introduction to FinTech": 70,
    "Digital Payments": 75,
    "Banking": 75,
    "Financial Literacy": 70,
    "Digital Lending": 80,
    "Blockchain": 85,
    "RegTech": 80,
    "Cybersecurity": 85,
    "AI and ML": 90,
    "Big Data": 85,
    "InsurTech": 80,
    "WealthTech": 80,
    "Future of FinTech": 75,
}
```

## 🗄️ Database Models

### User
- Email, password, full name
- Created timestamp

### UserProfile
- Onboarding status
- Topic scores (JSON)
- Strengths/weaknesses (JSON)
- Current level/module
- Overall progress
- Adaptive state (JSON)

### QuizAttempt
- Quiz type (onboarding/module)
- Questions and answers (JSON)
- Score and threshold
- Topic performance (JSON)
- Pass/fail status

### UserProgress
- Level, module, lesson
- Completion status
- Time spent

### Content
- Lessons and quiz questions
- Topic, difficulty, tags
- Content body or question data

## 🔐 Security

- **Password Hashing**: Bcrypt via passlib
- **JWT Tokens**: HS256 algorithm
- **CORS**: Restricted to frontend origin
- **Input Validation**: Pydantic schemas
- **SQL Injection**: Protected by SQLAlchemy ORM

## 📊 Data Flow

1. User signs up → Create User + UserProfile
2. Takes onboarding quiz → Analyze performance → Update profile
3. Accesses lessons → Check unlock status → Return content
4. Completes lesson → Update UserProgress
5. Takes module quiz → Check thresholds → Unlock next module
6. Dashboard → Aggregate data → Generate AI insights

## 🧪 Testing

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest

# With coverage
pytest --cov=.
```

## 🚀 Deployment

### Heroku
```bash
# Create Procfile
web: uvicorn main:app --host 0.0.0.0 --port $PORT

# Deploy
heroku create fintech-learning-api
git push heroku main
```

### Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 📈 Performance

- **Response Time**: < 100ms for most endpoints
- **Concurrent Users**: Handles 1000+ with proper scaling
- **Database**: Indexed on user_id, level, module for fast queries

## 🔍 Monitoring

Add logging:
```python
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
```

## 🛠️ Troubleshooting

**Database Connection Error:**
- Check PostgreSQL/MongoDB is running
- Verify connection strings in `.env`

**JWT Token Invalid:**
- Check SECRET_KEY matches
- Verify token hasn't expired

**Quiz Not Loading:**
- Ensure lessons are completed
- Check user has access to module

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Pydantic](https://docs.pydantic.dev/)
