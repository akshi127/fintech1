from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, JSON, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = relationship("UserProfile", back_populates="user", uselist=False)
    quiz_attempts = relationship("QuizAttempt", back_populates="user")
    progress = relationship("UserProgress", back_populates="user")

class UserProfile(Base):
    __tablename__ = "user_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    
    # Onboarding quiz completed
    onboarding_completed = Column(Boolean, default=False)
    
    # Topic-level scores (JSON: {topic_name: score})
    topic_scores = Column(JSON, default={})
    
    # Strengths and weaknesses (JSON: {strengths: [], weaknesses: []})
    strengths_weaknesses = Column(JSON, default={"strengths": [], "weaknesses": []})
    
    # Current level and module
    current_level = Column(Integer, default=1)
    current_module = Column(Integer, default=1)
    
    # Preferred topic chosen after onboarding
    preferred_topic = Column(String, nullable=True)
    
    # Overall progress percentage
    overall_progress = Column(Float, default=0.0)
    
    # Adaptive state (JSON: stores personalized lesson visibility, etc.)
    adaptive_state = Column(JSON, default={})
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="profile")

class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    quiz_type = Column(String)  # 'onboarding', 'module', 'practice'
    level = Column(Integer)
    module = Column(Integer, nullable=True)
    
    # Quiz data
    questions = Column(JSON)  # List of questions with answers
    user_answers = Column(JSON)  # User's answers
    score = Column(Float)
    total_questions = Column(Integer)
    
    # Topic-wise performance
    topic_performance = Column(JSON)  # {topic: {correct: x, total: y}}
    
    passed = Column(Boolean)
    threshold = Column(Float)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="quiz_attempts")

class UserProgress(Base):
    __tablename__ = "user_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    level = Column(Integer)
    module = Column(Integer)
    lesson = Column(Integer)
    
    completed = Column(Boolean, default=False)
    completion_date = Column(DateTime, nullable=True)
    
    # Lesson-specific data
    time_spent = Column(Integer, default=0)  # seconds
    
    user = relationship("User", back_populates="progress")

class Content(Base):
    __tablename__ = "content"
    
    id = Column(Integer, primary_key=True, index=True)
    
    content_type = Column(String)  # 'lesson', 'quiz_question'
    level = Column(Integer)
    module = Column(Integer)
    lesson = Column(Integer, nullable=True)
    
    title = Column(String)
    description = Column(Text, nullable=True)
    
    # For lessons - Enhanced multimedia content
    content_body = Column(Text, nullable=True)
    content_pages = Column(JSON, nullable=True)  # List of 4 pages with detailed text content
    
    # Video resources
    videos = Column(JSON, nullable=True)  # List of 5 YouTube videos with titles and URLs
    
    # Article resources
    articles = Column(JSON, nullable=True)  # List of 3-4 open-source articles with titles, URLs, and sources
    
    # Book resources
    books = Column(JSON, nullable=True)  # List of suggested books with titles, authors, and download links if available
    
    # For quiz questions
    question_text = Column(Text, nullable=True)
    options = Column(JSON, nullable=True)  # List of options
    correct_answer = Column(String, nullable=True)
    explanation = Column(Text, nullable=True)
    
    # Metadata
    topic = Column(String)  # e.g., 'Payments', 'Blockchain', etc.
    difficulty = Column(String)  # 'easy', 'medium', 'hard'
    tags = Column(JSON, default=[])
    
    created_at = Column(DateTime, default=datetime.utcnow)

class ChatMessage(Base):
    __tablename__ = "chat_messages"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    # Message content
    role = Column(String)  # 'user' or 'assistant'
    content = Column(Text)
    
    # Context information
    current_level = Column(Integer, nullable=True)
    current_module = Column(Integer, nullable=True)
    current_lesson = Column(Integer, nullable=True)
    topic = Column(String, nullable=True)
    
    # Metadata
    tokens_used = Column(Integer, default=0)
    response_time = Column(Float, nullable=True)  # seconds
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User")

class ChatSession(Base):
    __tablename__ = "chat_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    # Session metadata
    session_title = Column(String, nullable=True)
    total_messages = Column(Integer, default=0)
    
    # Learning context
    level = Column(Integer, nullable=True)
    module = Column(Integer, nullable=True)
    topics_discussed = Column(JSON, default=[])  # List of topics
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User")
