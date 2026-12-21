from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime

# User schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Quiz schemas
class QuizQuestion(BaseModel):
    id: int
    question_text: str
    options: List[str]
    topic: str
    difficulty: str

class QuizAnswer(BaseModel):
    question_id: int
    selected_answer: str

class QuizSubmission(BaseModel):
    quiz_type: str
    level: int
    module: Optional[int] = None
    answers: List[QuizAnswer]

class QuizResult(BaseModel):
    score: float
    total_questions: int
    passed: bool
    threshold: float
    topic_performance: Dict[str, Dict[str, int]]
    strengths: List[str]
    weaknesses: List[str]
    feedback: str

# Profile schemas
class UserProfileResponse(BaseModel):
    user_id: int
    onboarding_completed: bool
    topic_scores: Dict[str, float]
    strengths_weaknesses: Dict[str, List[str]]
    current_level: int
    current_module: int
    preferred_topic: Optional[str] = None
    overall_progress: float
    
    class Config:
        from_attributes = True

# Progress schemas
class LessonProgress(BaseModel):
    level: int
    module: int
    lesson: int
    completed: bool

class ModuleProgressResponse(BaseModel):
    level: int
    module: int
    total_lessons: int
    completed_lessons: int
    progress_percentage: float
    unlocked: bool

# Content schemas
class VideoResource(BaseModel):
    title: str
    url: str
    duration: Optional[str] = None
    description: Optional[str] = None

class ArticleResource(BaseModel):
    title: str
    url: str
    source: str
    published_date: Optional[str] = None
    summary: Optional[str] = None

class BookResource(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    download_url: Optional[str] = None
    preview_url: Optional[str] = None
    isbn: Optional[str] = None

class ContentPage(BaseModel):
    page_number: int
    title: str
    content: str
    key_points: Optional[List[str]] = None

class LessonContent(BaseModel):
    id: int
    level: int
    module: int
    lesson: int
    title: str
    description: Optional[str]
    content_body: str
    content_pages: Optional[List[ContentPage]] = None
    videos: Optional[List[VideoResource]] = None
    articles: Optional[List[ArticleResource]] = None
    books: Optional[List[BookResource]] = None
    topic: str
    difficulty: str
    common_resources: Optional[Dict[str, List]] = None
    
    class Config:
        from_attributes = True

class ModuleInfo(BaseModel):
    level: int
    module: int
    title: str
    description: str
    total_lessons: int
    unlocked: bool
    completed: bool
    progress_percentage: float

class LevelInfo(BaseModel):
    level: int
    title: str
    description: str
    modules: List[ModuleInfo]
    unlocked: bool
    progress_percentage: float

# Dashboard schemas
class DashboardStats(BaseModel):
    current_level: int
    current_module: int
    overall_progress: float
    topic_mastery: Dict[str, float]
    strengths: List[str]
    weaknesses: List[str]
    recent_quiz_scores: List[Dict[str, Any]]
    ai_insights: str
    total_lessons_completed: int
    total_quizzes_taken: int

# Chatbot schemas
class ChatMessageRequest(BaseModel):
    message: str
    level: Optional[int] = None
    module: Optional[int] = None
    lesson: Optional[int] = None
    topic: Optional[str] = None

class ChatMessageResponse(BaseModel):
    id: int
    role: str
    content: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class ChatHistoryResponse(BaseModel):
    messages: List[ChatMessageResponse]
    total_count: int

# Topic preference schemas
class TopicOption(BaseModel):
    topic: str
    description: str
    lesson_count: int

class TopicSelectionRequest(BaseModel):
    preferred_topic: str

class TopicSelectionResponse(BaseModel):
    success: bool
    message: str
    unlocked_lessons: List[Dict[str, Any]]
