# FinTech Adaptive Learning Platform

A comprehensive AI-powered adaptive learning platform for mastering FinTech concepts. The system personalizes each learner's journey with topic-specific thresholds, real-time progress tracking, and intelligent content adaptation.

![Platform Overview](https://img.shields.io/badge/Status-Production%20Ready-green)
![Tech Stack](https://img.shields.io/badge/Stack-FastAPI%20%2B%20Next.js-blue)

## 🌟 Features

### Core Functionality
- **AI-Powered Adaptive Learning**: Personalized learning paths based on diagnostic quiz results
- **Context-Aware AI Chatbot**: 24/7 intelligent tutor that explains concepts and answers questions
- **Topic-Specific Thresholds**: Dynamic difficulty adjustment (70-90%) per FinTech domain
- **Strict Progression System**: No level skipping - ensures conceptual mastery
- **Real-Time Dashboard**: Live progress tracking with strength/weakness analysis
- **Comprehensive Content**: 3 levels, 12 modules, 60+ lessons covering all FinTech domains

### Adaptive Engine
- **Diagnostic Onboarding**: 20-question quiz covering all major topics
- **Personalized Lesson Plans**: Mandatory, optional, and fast-track content
- **Dynamic Quiz Difficulty**: Adjusts based on topic performance
- **AI-Generated Insights**: Personalized feedback and recommendations
- **Per-Topic Mastery Tracking**: Granular progress monitoring

### User Experience
- **Modern UI**: Built with Next.js, React, and Tailwind CSS
- **Responsive Design**: Works seamlessly on desktop and mobile
- **Smooth Animations**: Engaging unlock and progress animations
- **Visual Progress Indicators**: Module-level progress bars and completion badges
- **Intuitive Navigation**: Clear learning path with locked/unlocked states

## 📚 Curriculum Structure

### Level 1 - Beginner: Foundations of FinTech
1. **Introduction to FinTech** - History, evolution, and ecosystem
2. **Digital Payments and Wallets** - UPI, mobile wallets, payment gateways
3. **Banking in the Digital Era** - Digital banking, neo banks, open banking
4. **Financial Literacy Essentials** - Savings, investments, budgeting

### Level 2 - Intermediate: Applied FinTech Concepts
1. **Digital Lending and Credit** - P2P lending, credit scoring, alternative data
2. **Blockchain and Cryptocurrencies** - Blockchain basics, smart contracts, DeFi
3. **RegTech and Compliance** - KYC, AML, regulatory frameworks
4. **Cybersecurity in FinTech** - Threats, encryption, fraud detection

### Level 3 - Advanced: Innovation & Intelligence
1. **AI and Machine Learning in FinTech** - Credit risk, fraud detection, chatbots
2. **Big Data and Analytics** - Data processing, predictive analytics
3. **InsurTech and WealthTech** - Robo-advisors, digital insurance
4. **Future of FinTech** - Embedded finance, metaverse banking, green FinTech

## 🛠️ Technology Stack

### Backend
- **FastAPI** - High-performance Python web framework
- **PostgreSQL** - Relational database for user data and progress
- **MongoDB** - NoSQL database for flexible content storage
- **SQLAlchemy** - ORM for database operations
- **JWT** - Secure authentication
- **Pydantic** - Data validation

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **Axios** - HTTP client
- **Lucide React** - Modern icon library

### AI/ML
- **OpenAI GPT-3.5-turbo** - Context-aware chatbot and AI insights
- **Custom Adaptive Engine** - Topic-specific threshold logic
- **Conversation Management** - Chat history and context tracking

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 14+
- MongoDB 6+

### Backend Setup

1. **Navigate to backend directory**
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

# macOS/Linux
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Configure environment variables**
```bash
# Copy example env file
copy .env.example .env

# Edit .env with your configuration
# Required variables:
# - DATABASE_URL: PostgreSQL connection string
# - MONGODB_URL: MongoDB connection string
# - SECRET_KEY: JWT secret key
# - OPENAI_API_KEY: OpenAI API key (for chatbot - get from https://platform.openai.com)
```

6. **Initialize database**
```bash
# The database tables will be created automatically on first run
# Make sure PostgreSQL is running and the database exists
```

7. **Run the backend server**
```bash
python main.py
# Or use uvicorn directly:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Configure environment variables**
```bash
# Copy example env file
copy .env.local.example .env.local

# Edit .env.local
# NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. **Run the development server**
```bash
{{ ... }}
npm run dev
```

Frontend will be available at `http://localhost:3000`

## 📚 Documentation

- [Setup Guide](SETUP_GUIDE.md) - Detailed installation instructions
- [Features Documentation](FEATURES.md) - Complete feature list
- [Chatbot Integration Guide](CHATBOT_INTEGRATION_GUIDE.md) - AI chatbot setup and customization
- [Chatbot Quick Start](CHATBOT_QUICK_START.md) - 5-minute chatbot setup
- [API Documentation](http://localhost:8000/docs) - Interactive API docs (when running)

## 📖 API Endpoints

#### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user

#### Onboarding
- `GET /api/quiz/onboarding` - Get onboarding quiz
- `POST /api/quiz/onboarding/submit` - Submit onboarding quiz

#### Learning
- `GET /api/levels` - Get all levels with unlock status
- `GET /api/lessons/{level}/{module}/{lesson}` - Get lesson content
- `POST /api/lessons/{level}/{module}/{lesson}/complete` - Mark lesson complete

#### Quizzes
- `GET /api/quiz/module/{level}/{module}` - Get module quiz
- `POST /api/quiz/module/{level}/{module}/submit` - Submit module quiz

#### Dashboard
- `GET /api/dashboard` - Get comprehensive dashboard stats
- `GET /api/profile` - Get user profile and learning state

#### Chatbot
- `POST /api/chat/message` - Send message to AI chatbot
- `GET /api/chat/history` - Get conversation history
- `DELETE /api/chat/history` - Clear conversation history
- `GET /api/chat/suggestions` - Get suggested questions

## 🎯 Adaptive Learning Logic

### Topic-Specific Thresholds
```python
Easy Topics (Intro, Payments, Banking, Financial Literacy): 70-75%
Medium Topics (Lending, RegTech, InsurTech, WealthTech): 80%
Hard Topics (Blockchain, Cybersecurity, AI/ML, Big Data): 85-90%
```

### Progression Rules
1. All learners start at **Level 1, Module 1**
2. Onboarding quiz is **diagnostic only** - determines topic strengths
3. Must complete **all lessons** in a module before taking quiz
4. Must meet **topic-specific thresholds** to unlock next module
5. Must complete **all modules** in a level to unlock next level
6. **No level skipping** - ensures conceptual depth

### Personalization
- **Fast-Track**: Topics scored 15% above threshold
- **Optional**: Topics scored at or above threshold
- **Mandatory**: Topics scored below threshold (+ extra practice)

## 🎨 User Flow

1. **Welcome Page** → Modern landing page with platform overview
2. **Signup/Login** → JWT-based authentication
3. **Onboarding Quiz** → 20 questions across all topics
4. **Dashboard** → Progress overview, AI insights, level navigation
5. **Module View** → List of lessons with completion status
6. **Lesson View** → Content display with mark-as-complete
7. **Module Quiz** → 10 questions with topic-specific thresholds
8. **Results** → Score, topic performance, strengths/weaknesses, AI feedback
9. **Unlock Next** → Progress to next module/level based on performance

## 🔒 Security Features

- **JWT Authentication**: Secure token-based auth
- **Password Hashing**: Bcrypt encryption
- **CORS Protection**: Configured for specific origins
- **Input Validation**: Pydantic schemas
- **SQL Injection Prevention**: SQLAlchemy ORM
- **Environment Variables**: Sensitive data protection

## 📊 Database Schema

### PostgreSQL Tables
- **users**: User accounts and authentication
- **user_profiles**: Learning state and adaptive data
- **quiz_attempts**: Quiz history and performance
- **user_progress**: Lesson completion tracking
- **content**: Lessons and quiz questions
- **chat_messages**: Chatbot conversation messages
- **chat_sessions**: Chatbot conversation sessions

### MongoDB Collections
- **analytics**: Learning analytics and logs
- **ai_content**: AI-generated content and insights

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🚢 Deployment

### Backend (FastAPI)
- Deploy to: Heroku, AWS EC2, Google Cloud Run, or DigitalOcean
- Use: Gunicorn or Uvicorn as ASGI server
- Configure: Environment variables for production

### Frontend (Next.js)
- Deploy to: Vercel, Netlify, or AWS Amplify
- Build command: `npm run build`
- Start command: `npm start`

### Database
- PostgreSQL: AWS RDS, Heroku Postgres, or Supabase
- MongoDB: MongoDB Atlas (recommended)

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- OpenAI for AI-powered insights
- FastAPI community for excellent documentation
- Next.js team for the amazing framework
- All contributors and testers

## 📧 Support

For questions or support:
- Open an issue on GitHub
- Email: support@fintechacademy.com
- Documentation: [Link to docs]

---

**Built with ❤️ for FinTech Education**
