from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
from typing import List, Dict, Any
import uvicorn

from database import engine, get_db, Base
from models import User, UserProfile, QuizAttempt, UserProgress, Content, ChatMessage, ChatSession
from schemas import (
    UserCreate, UserLogin, Token, UserResponse, QuizSubmission, QuizResult,
    UserProfileResponse, LessonProgress, DashboardStats, LessonContent,
    ModuleInfo, LevelInfo, ChatMessageRequest, ChatMessageResponse, ChatHistoryResponse,
    TopicOption, TopicSelectionRequest, TopicSelectionResponse
)
from auth import (
    get_password_hash, verify_password, create_access_token,
    get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES
)
from adaptive_engine import AdaptiveEngine
from content_data import LEVELS_STRUCTURE, get_all_topics
from real_content import generate_enhanced_content
from quiz_data import get_onboarding_quiz, get_module_quiz
from chatbot_service import ChatbotService

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FinTech Adaptive Learning Platform", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://127.0.0.1:3000", "http://127.0.0.1:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== Authentication Routes ====================

@app.post("/api/auth/signup", response_model=UserResponse)
def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    hashed_password = get_password_hash(user_data.password)
    new_user = User(
        email=user_data.email,
        hashed_password=hashed_password,
        full_name=user_data.full_name
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Create user profile
    profile = UserProfile(
        user_id=new_user.id,
        onboarding_completed=False,
        current_level=1,
        current_module=1
    )
    db.add(profile)
    db.commit()
    
    return new_user


@app.post("/api/auth/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login user and return JWT token"""
    user = db.query(User).filter(User.email == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/api/auth/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    return current_user


# ==================== Onboarding Quiz Routes ====================

@app.get("/api/quiz/onboarding")
def get_onboarding_quiz_questions(current_user: User = Depends(get_current_user)):
    """Get onboarding quiz questions"""
    questions = get_onboarding_quiz()
    
    # Remove correct answers from response
    return [
        {
            "id": q["id"],
            "question_text": q["question_text"],
            "options": q["options"],
            "topic": q["topic"],
            "difficulty": q["difficulty"]
        }
        for q in questions
    ]


@app.post("/api/quiz/onboarding/submit", response_model=QuizResult)
def submit_onboarding_quiz(
    submission: QuizSubmission,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit onboarding quiz and analyze performance"""
    questions = get_onboarding_quiz()
    
    
    # Calculate score and topic performance
    topic_performance = AdaptiveEngine.analyze_quiz_performance(
        submission.answers,
        questions
    )
    
    total_correct = sum(perf["correct"] for perf in topic_performance.values())
    score = (total_correct / len(questions)) * 100
    
    # Identify strengths and weaknesses
    strengths, weaknesses = AdaptiveEngine.identify_strengths_weaknesses(topic_performance)
    
    # Update user profile
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    # Calculate topic scores
    topic_scores = {}
    for topic, perf in topic_performance.items():
        topic_scores[topic] = (perf["correct"] / perf["total"]) * 100 if perf["total"] > 0 else 0
    
    profile.onboarding_completed = True
    profile.topic_scores = topic_scores
    profile.strengths_weaknesses = {"strengths": strengths, "weaknesses": weaknesses}
    
    # Create adaptive state for personalized learning
    all_topics = get_all_topics()
    adaptive_state = {}
    for topic in all_topics:
        topic_score = topic_scores.get(topic, 0)
        threshold = AdaptiveEngine.calculate_topic_threshold(topic)
        
        if topic_score >= threshold + 15:
            adaptive_state[topic] = "fast_track"
        elif topic_score >= threshold:
            adaptive_state[topic] = "optional"
        else:
            adaptive_state[topic] = "mandatory"
    
    profile.adaptive_state = adaptive_state
    db.commit()
    
    # Save quiz attempt
    quiz_attempt = QuizAttempt(
        user_id=current_user.id,
        quiz_type="onboarding",
        level=0,
        questions=[q for q in questions],
        user_answers=[a.dict() for a in submission.answers],
        score=score,
        total_questions=len(questions),
        topic_performance=topic_performance,
        passed=True,  # Onboarding quiz is diagnostic, always passes
        threshold=0
    )
    db.add(quiz_attempt)
    db.commit()
    
    feedback = AdaptiveEngine.generate_ai_insights(strengths, weaknesses, 0, [score])
    
    return QuizResult(
        score=score,
        total_questions=len(questions),
        passed=True,
        threshold=0,
        topic_performance=topic_performance,
        strengths=strengths,
        weaknesses=weaknesses,
        feedback=feedback
    )


# ==================== Topic Selection Routes ====================

@app.get("/api/topics/available", response_model=List[TopicOption])
def get_available_topics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all available topics for user to choose from"""
    # Get all unique topics from all levels and modules
    topic_info = {}
    
    for level_num, level_data in LEVELS_STRUCTURE.items():
        for module_num, module_data in level_data["modules"].items():
            for topic in module_data["topics"]:
                if topic not in topic_info:
                    # Count lessons for this topic
                    lesson_count = sum(
                        1 for lesson in module_data["lessons"]
                        if lesson.get("topic") == topic
                    )
                    topic_info[topic] = {
                        "description": module_data["description"],
                        "lesson_count": lesson_count
                    }
    
    # Convert to list of TopicOption
    topics = [
        TopicOption(
            topic=topic,
            description=info["description"],
            lesson_count=info["lesson_count"]
        )
        for topic, info in topic_info.items()
    ]
    
    return topics


@app.post("/api/topics/select", response_model=TopicSelectionResponse)
def select_preferred_topic(
    selection: TopicSelectionRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Select preferred topic and unlock ALL Level 1 lessons + chosen topic lessons across all levels"""
    print(f"\n{'='*60}")
    print(f"Topic Selection Request from user {current_user.id}")
    print(f"Selected topic: {selection.preferred_topic}")
    print(f"{'='*60}")
    
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    if not profile.onboarding_completed:
        raise HTTPException(status_code=400, detail="Complete onboarding quiz first")
    
    # Validate topic exists
    all_topics = get_all_topics()
    if selection.preferred_topic not in all_topics:
        raise HTTPException(status_code=400, detail="Invalid topic selected")
    
    # Update profile with preferred topic
    profile.preferred_topic = selection.preferred_topic
    db.commit()
    print(f"✓ Updated profile with preferred topic")
    
    unlocked_lessons = []
    
    # STEP 1: Unlock ALL lessons in Level 1 (initial level) - FOUNDATIONAL CONTENT
    print(f"\n{'='*60}")
    print(f"STEP 1: Unlocking ALL Level 1 lessons (foundational content)")
    print(f"{'='*60}")
    
    for module_num, module_data in LEVELS_STRUCTURE[1]["modules"].items():
        print(f"\nModule {module_num}: {module_data['title']}")
        
        for lesson_idx, lesson in enumerate(module_data["lessons"], start=1):
            # Check if progress entry exists
            progress = db.query(UserProgress).filter(
                UserProgress.user_id == current_user.id,
                UserProgress.level == 1,
                UserProgress.module == module_num,
                UserProgress.lesson == lesson_idx
            ).first()
            
            # Create progress entry if it doesn't exist (unlocking the lesson)
            if not progress:
                progress = UserProgress(
                    user_id=current_user.id,
                    level=1,
                    module=module_num,
                    lesson=lesson_idx,
                    completed=False
                )
                db.add(progress)
                print(f"  ✓ Unlocked: {lesson['title']}")
            else:
                print(f"  ℹ Already unlocked: {lesson['title']}")
            
            unlocked_lessons.append({
                "level": 1,
                "module": module_num,
                "lesson": lesson_idx,
                "title": lesson["title"],
                "topic": lesson.get("topic", "")
            })
    
    # STEP 2: Unlock chosen topic lessons in Level 1 only (not across all levels)
    print(f"\n{'='*60}")
    print(f"STEP 2: Unlocking '{selection.preferred_topic}' lessons in Level 1 only")
    print(f"{'='*60}")

    for module_num, module_data in LEVELS_STRUCTURE[1]["modules"].items():
        if selection.preferred_topic in module_data["topics"]:
            print(f"  Module {module_num}: {module_data['title']}")

            for lesson_idx, lesson in enumerate(module_data["lessons"], start=1):
                if lesson.get("topic") == selection.preferred_topic:
                    # Check if progress entry exists
                    progress = db.query(UserProgress).filter(
                        UserProgress.user_id == current_user.id,
                        UserProgress.level == 1,
                        UserProgress.module == module_num,
                        UserProgress.lesson == lesson_idx
                    ).first()

                    # Create progress entry if it doesn't exist (unlocking the lesson)
                    if not progress:
                        progress = UserProgress(
                            user_id=current_user.id,
                            level=1,
                            module=module_num,
                            lesson=lesson_idx,
                            completed=False
                        )
                        db.add(progress)
                        print(f"    ✓ Unlocked: {lesson['title']}")
                    else:
                        print(f"    ℹ Already unlocked: {lesson['title']}")

                    unlocked_lessons.append({
                        "level": 1,
                        "module": module_num,
                        "lesson": lesson_idx,
                        "title": lesson["title"],
                        "topic": lesson["topic"]
                    })
    
    db.commit()
    
    # Remove duplicates and count unique lessons
    unique_lessons = []
    seen = set()
    for lesson in unlocked_lessons:
        lesson_key = (lesson["level"], lesson["module"], lesson["lesson"])
        if lesson_key not in seen:
            seen.add(lesson_key)
            unique_lessons.append(lesson)

    print(f"\n{'='*60}")
    print(f"Total unique lessons unlocked: {len(unique_lessons)}")
    print(f"  - Level 1 (foundational content): {len(unique_lessons)}")
    print(f"{'='*60}\n")
    
    return TopicSelectionResponse(
        success=True,
        message=f"Successfully selected {selection.preferred_topic}. {len(unique_lessons)} lessons unlocked!",
        unlocked_lessons=unique_lessons
    )


# ==================== Profile Routes ====================

@app.get("/api/profile", response_model=UserProfileResponse)
def get_user_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user profile and learning state"""
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    return profile


# ==================== Content Routes ====================

@app.get("/api/resources/common", response_model=Dict[str, List])
def get_common_resources_endpoint():
    """Get common resources (articles and books) shared across all lessons"""
    from real_content import get_common_resources
    return get_common_resources()


@app.get("/api/levels", response_model=List[LevelInfo])
def get_all_levels(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    levels_info = []
    
    for level_num, level_data in LEVELS_STRUCTURE.items():
        modules_info = []
        
        for module_num, module_data in level_data["modules"].items():
            total_lessons = len(module_data["lessons"])
            
            # Count unlocked lessons (any UserProgress entry for this module)
            unlocked_lessons = db.query(UserProgress).filter(
                UserProgress.user_id == current_user.id,
                UserProgress.level == level_num,
                UserProgress.module == module_num
            ).count()
            
            # Count completed lessons (distinct to avoid duplicate progress rows)
            completed_lessons = db.query(UserProgress.lesson).filter(
                UserProgress.user_id == current_user.id,
                UserProgress.level == level_num,
                UserProgress.module == module_num,
                UserProgress.completed == True
            ).distinct().count()
            
            # Module is unlocked if at least one lesson is unlocked OR profile progressed here
            profile_unlocked = bool(
                profile
                and (
                    level_num < profile.current_level
                    or (
                        level_num == profile.current_level
                        and module_num <= profile.current_module
                        and (profile.current_level > 1 or profile.current_module > 1)
                    )
                )
            )
            module_unlocked = unlocked_lessons > 0 or profile_unlocked
            
            progress_pct = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
            module_completed = completed_lessons == total_lessons
            
            modules_info.append(ModuleInfo(
                level=level_num,
                module=module_num,
                title=module_data["title"],
                description=module_data["description"],
                total_lessons=total_lessons,
                unlocked=module_unlocked,
                completed=module_completed,
                progress_percentage=progress_pct
            ))
        
        # Level is unlocked if at least one module is unlocked
        level_unlocked = any(m.unlocked for m in modules_info)
        
        # Calculate level progress
        total_modules = len(level_data["modules"])
        completed_modules = sum(1 for m in modules_info if m.completed)
        level_progress = (completed_modules / total_modules * 100) if total_modules > 0 else 0
        
        levels_info.append(LevelInfo(
            level=level_num,
            title=level_data["title"],
            description=level_data["description"],
            modules=modules_info,
            unlocked=level_unlocked,
            progress_percentage=level_progress
        ))
    
    return levels_info


@app.get("/api/lessons/{level}/{module}/{lesson}", response_model=LessonContent)
def get_lesson_content(
    level: int,
    module: int,
    lesson: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get specific lesson content with enhanced multimedia resources"""
    print(f"\n{'='*60}")
    print(f"Lesson Access Request: L{level} M{module} L{lesson} - User {current_user.id}")
    print(f"{'='*60}")

    # Get lesson from content structure first
    try:
        level_data = LEVELS_STRUCTURE[level]
        module_data = level_data["modules"][module]
        lesson_data = module_data["lessons"][lesson - 1]  # 0-indexed
    except (KeyError, IndexError):
        raise HTTPException(status_code=404, detail="Lesson not found")

    # Check if lesson is unlocked by looking for UserProgress entry
    progress = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id,
        UserProgress.level == level,
        UserProgress.module == module,
        UserProgress.lesson == lesson
    ).first()

    if not progress:
        # Lesson not unlocked yet - check if we should unlock it progressively
        print(f"❌ Lesson L{level} M{module} L{lesson} not found in UserProgress")

        # Check if any lesson in this module is unlocked (progressive unlocking)
        any_unlocked_in_module = db.query(UserProgress).filter(
            UserProgress.user_id == current_user.id,
            UserProgress.level == level,
            UserProgress.module == module
        ).count() > 0

        if any_unlocked_in_module:
            # Check if the previous lesson is completed (for progressive unlocking)
            if lesson > 1:
                prev_lesson_progress = db.query(UserProgress).filter(
                    UserProgress.user_id == current_user.id,
                    UserProgress.level == level,
                    UserProgress.module == module,
                    UserProgress.lesson == lesson - 1
                ).first()

                if not prev_lesson_progress or not prev_lesson_progress.completed:
                    print(f"❌ Previous lesson L{lesson-1} not completed - cannot unlock L{lesson}")
                    raise HTTPException(
                        status_code=403,
                        detail=f"Complete Lesson {lesson-1} first to unlock Lesson {lesson}"
                    )

            # Unlock this lesson since previous one is completed
            print(f"✅ Progressively unlocking Lesson {lesson}")
            new_progress = UserProgress(
                user_id=current_user.id,
                level=level,
                module=module,
                lesson=lesson,
                completed=False
            )
            db.add(new_progress)
            db.commit()
            progress = new_progress
        else:
            # No lessons unlocked in this module - check if this is the first lesson
            if lesson == 1:
                # First lesson should be unlocked if module is unlocked
                print(f"✅ Unlocking first lesson in module")
                new_progress = UserProgress(
                    user_id=current_user.id,
                    level=level,
                    module=module,
                    lesson=lesson,
                    completed=False
                )
                db.add(new_progress)
                db.commit()
                progress = new_progress
            else:
                print(f"❌ Module not unlocked - cannot access lesson {lesson}")
                raise HTTPException(
                    status_code=403,
                    detail="Module not unlocked yet. Complete the onboarding quiz and select your preferred topic first."
                )

    print(f"✅ Lesson access granted for L{level} M{module} L{lesson}")
    print(f"Lesson status: {'Completed' if progress.completed else 'Not completed'}")

    # Generate enhanced content for ALL lessons
    enhanced_content = generate_enhanced_content(
        level=level,
        module=module,
        lesson=lesson,
        title=lesson_data["title"],
        topic=lesson_data["topic"],
        difficulty=lesson_data["difficulty"],
        base_content=lesson_data["content"]
    )

    print(f"{'='*60}\n")

    return LessonContent(**enhanced_content)


@app.post("/api/lessons/{level}/{module}/{lesson}/complete")
def mark_lesson_complete(
    level: int,
    module: int,
    lesson: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Mark a lesson as completed and unlock next lesson"""
    print(f"\n{'='*60}")
    print(f"Lesson Completion: L{level} M{module} L{lesson} - User {current_user.id}")
    print(f"{'='*60}")

    # Check if progress record exists
    progress = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id,
        UserProgress.level == level,
        UserProgress.module == module,
        UserProgress.lesson == lesson
    ).first()

    if progress:
        progress.completed = True
        progress.completion_date = datetime.utcnow()
        print(f"✅ Marked existing lesson as completed")
    else:
        progress = UserProgress(
            user_id=current_user.id,
            level=level,
            module=module,
            lesson=lesson,
            completed=True,
            completion_date=datetime.utcnow()
        )
        db.add(progress)
        print(f"✅ Created and marked lesson as completed")

    # Unlock next lesson in the module (progressive unlocking)
    next_lesson = lesson + 1

    # Check if there's a next lesson in this module
    try:
        level_data = LEVELS_STRUCTURE[level]
        module_data = level_data["modules"][module]
        total_lessons = len(module_data["lessons"])

        if next_lesson <= total_lessons:
            # Check if next lesson is already unlocked
            next_progress = db.query(UserProgress).filter(
                UserProgress.user_id == current_user.id,
                UserProgress.level == level,
                UserProgress.module == module,
                UserProgress.lesson == next_lesson
            ).first()

            if not next_progress:
                # Unlock next lesson
                next_lesson_progress = UserProgress(
                    user_id=current_user.id,
                    level=level,
                    module=module,
                    lesson=next_lesson,
                    completed=False
                )
                db.add(next_lesson_progress)
                print(f"✅ Unlocked next lesson: L{level} M{module} L{next_lesson}")
            else:
                print(f"ℹ Next lesson L{level} M{module} L{next_lesson} already unlocked")
        else:
            print(f"ℹ No next lesson - reached end of module (Lesson {lesson} was the last)")

    except (KeyError, IndexError):
        print(f"⚠️ Could not check for next lesson - module/lesson not found")

    db.commit()

    print(f"{'='*60}\n")

    return {"message": "Lesson marked as complete", "next_lesson_unlocked": next_lesson if next_lesson <= total_lessons else None}


# ==================== Module Quiz Routes ====================

@app.get("/api/quiz/module/{level}/{module}")
def get_module_quiz_questions(
    level: int,
    module: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get module quiz questions"""
    # Get previous attempts for this module
    previous_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.quiz_type == "module",
        QuizAttempt.level == level,
        QuizAttempt.module == module
    ).order_by(QuizAttempt.created_at.desc()).all()
    
    attempt_number = len(previous_attempts) + 1
    last_attempt = previous_attempts[0] if previous_attempts else None
    
    # Verify all lessons in module are completed (for first attempt)
    # For retries, allow if they failed
    try:
        module_data = LEVELS_STRUCTURE[level]["modules"][module]
    except KeyError:
        raise HTTPException(status_code=404, detail="Module not found")

    if attempt_number == 1 or (last_attempt and last_attempt.passed):
        total_lessons = len(module_data["lessons"])
        
        completed_lessons = db.query(UserProgress.lesson).filter(
            UserProgress.user_id == current_user.id,
            UserProgress.level == level,
            UserProgress.module == module,
            UserProgress.completed == True
        ).distinct().count()
        
        if completed_lessons < total_lessons:
            raise HTTPException(status_code=403, detail="Complete all lessons before taking the quiz")
    
    # Get quiz questions - Use ALL available questions for the module
    questions = get_module_quiz(level, module, count=20)
    
    # If no specific questions, generate from onboarding pool based on topics
    if not questions:
        module_topics = module_data["topics"]
        all_questions = get_onboarding_quiz()
        # Get ALL matching questions (no limit, no randomization)
        matching_questions = [q for q in all_questions if q["topic"] in module_topics]
        
        # Use all available questions, don't force 20
        if len(matching_questions) > 0:
            questions = matching_questions  # Use all available
        else:
            # Fallback: use first 20 from onboarding quiz
            questions = all_questions[:20]
    
    # Remove correct answers and return with stable question IDs and attempt info
    safe_questions = [
        {
            "id": q.get("id", idx + 1),
            "question_text": q["question_text"],
            "options": q["options"],
            "topic": q.get("topic") or "General",
            "difficulty": q.get("difficulty", "medium")
        }
        for idx, q in enumerate(questions)
    ]
    
    return {
        "questions": safe_questions,
        "attempt_number": attempt_number,
        "last_score": last_attempt.score if last_attempt else None,
        "last_passed": last_attempt.passed if last_attempt else None,
        "is_retry": attempt_number > 1
    }


@app.post("/api/quiz/module/{level}/{module}/submit", response_model=QuizResult)
def submit_module_quiz(
    level: int,
    module: int,
    submission: QuizSubmission,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit module quiz and determine if user can proceed"""
    # Check previous attempts for this module
    previous_attempts = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id,
        QuizAttempt.quiz_type == "module",
        QuizAttempt.level == level,
        QuizAttempt.module == module
    ).order_by(QuizAttempt.created_at.desc()).all()
    
    attempt_number = len(previous_attempts) + 1
    
    # Get questions - Use ALL available questions for the module
    questions = get_module_quiz(level, module, count=20)
    
    if not questions:
        module_data = LEVELS_STRUCTURE[level]["modules"][module]
        module_topics = module_data["topics"]
        all_questions = get_onboarding_quiz()
        # Get ALL matching questions (no limit, no randomization)
        matching_questions = [q for q in all_questions if q["topic"] in module_topics]
        
        # Use all available questions, don't force 20
        if len(matching_questions) > 0:
            questions = matching_questions  # Use all available
        else:
            # Fallback: use first 20 from onboarding quiz
            questions = all_questions[:20]
    
    # Debug: Log what we received
    print(f"\n=== QUIZ SUBMISSION DEBUG ===")
    print(f"Received {len(submission.answers)} answers")
    print(f"Have {len(questions)} questions")
    print(f"First 3 answers: {submission.answers[:3] if len(submission.answers) >= 3 else submission.answers}")
    print(f"First 3 questions: {[q.get('question_text', '')[:30] for q in questions[:3]]}")
    
    # Calculate performance
    topic_performance = AdaptiveEngine.analyze_quiz_performance(
        submission.answers,
        questions
    )
    
    total_correct = sum(perf["correct"] for perf in topic_performance.values())
    score = (total_correct / len(questions)) * 100
    
    print(f"Total correct: {total_correct}")
    print(f"Total questions: {len(questions)}")
    print(f"Score: {score}%")
    print(f"=============================\n")
    
    # Get module topics and calculate threshold
    module_data = LEVELS_STRUCTURE[level]["modules"][module]
    module_topics = module_data["topics"]
    threshold = AdaptiveEngine.calculate_module_threshold(module_topics)
    
    # Check if passed
    passed = AdaptiveEngine.should_unlock_next_module(score, topic_performance, module_topics)
    
    # Identify strengths and weaknesses
    strengths, weaknesses = AdaptiveEngine.identify_strengths_weaknesses(topic_performance)
    
    # Update profile if passed
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    if passed:
        # Unlock next module or level
        total_modules = len(LEVELS_STRUCTURE[level]["modules"])
        next_level, next_module = None, None
        
        if module < total_modules:
            # Unlock next module in same level
            next_level, next_module = level, module + 1
            if profile.current_level == level and profile.current_module == module:
                profile.current_module = module + 1
        else:
            # Completed all modules in level, unlock next level
            next_level, next_module = level + 1, 1
            if profile.current_level == level:
                profile.current_level = level + 1
                profile.current_module = 1

        # Create initial UserProgress entry so the next module/level is unlocked in /api/levels
        if (
            next_level in LEVELS_STRUCTURE
            and next_module in LEVELS_STRUCTURE[next_level]["modules"]
        ):
            existing_next = db.query(UserProgress).filter(
                UserProgress.user_id == current_user.id,
                UserProgress.level == next_level,
                UserProgress.module == next_module,
                UserProgress.lesson == 1
            ).first()
            if not existing_next:
                db.add(UserProgress(
                    user_id=current_user.id,
                    level=next_level,
                    module=next_module,
                    lesson=1,
                    completed=False
                ))
        
        # Update topic scores
        topic_scores = profile.topic_scores or {}
        for topic, perf in topic_performance.items():
            new_score = (perf["correct"] / perf["total"]) * 100 if perf["total"] > 0 else 0
            # Update with weighted average
            if topic in topic_scores:
                topic_scores[topic] = (topic_scores[topic] + new_score) / 2
            else:
                topic_scores[topic] = new_score
        
        profile.topic_scores = topic_scores
        
        # Update strengths/weaknesses
        all_strengths = set(profile.strengths_weaknesses.get("strengths", []))
        all_weaknesses = set(profile.strengths_weaknesses.get("weaknesses", []))
        
        all_strengths.update(strengths)
        all_weaknesses.update(weaknesses)
        all_strengths -= set(weaknesses)  # Remove from strengths if now weak
        all_weaknesses -= set(strengths)  # Remove from weaknesses if now strong
        
        profile.strengths_weaknesses = {
            "strengths": list(all_strengths),
            "weaknesses": list(all_weaknesses)
        }
        
        # Calculate overall progress
        total_modules_all = sum(len(l["modules"]) for l in LEVELS_STRUCTURE.values())
        completed_modules = (level - 1) * len(LEVELS_STRUCTURE[1]["modules"]) + module
        profile.overall_progress = (completed_modules / total_modules_all) * 100
    
    db.commit()
    
    # Save quiz attempt
    quiz_attempt = QuizAttempt(
        user_id=current_user.id,
        quiz_type="module",
        level=level,
        module=module,
        questions=questions,
        user_answers=[a.dict() for a in submission.answers],
        score=score,
        total_questions=len(questions),
        topic_performance=topic_performance,
        passed=passed,
        threshold=threshold
    )
    db.add(quiz_attempt)
    db.commit()
    
    # Generate feedback
    recent_scores = [attempt.score for attempt in db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id
    ).order_by(QuizAttempt.created_at.desc()).limit(5).all()]
    
    feedback = AdaptiveEngine.generate_ai_insights(
        strengths, weaknesses, profile.overall_progress, recent_scores
    )
    
    if not passed:
        weak_topics = ', '.join(weaknesses[:2]) if weaknesses else 'the module topics'
        if attempt_number == 1:
            feedback = f"You scored {score:.0f}%, but need at least {threshold:.0f}% to proceed. Please review the lessons focusing on {weak_topics}, then retake the quiz. You'll get a new set of questions on your next attempt."
        else:
            feedback = f"Attempt {attempt_number}: You scored {score:.0f}%. Keep reviewing the lessons on {weak_topics}. Each retry will have different questions to test your understanding."
    else:
        if attempt_number > 1:
            feedback = f"Congratulations! You passed on attempt {attempt_number}. Your persistence paid off! " + feedback
    
    return QuizResult(
        score=score,
        total_questions=len(questions),
        passed=passed,
        threshold=threshold,
        topic_performance=topic_performance,
        strengths=strengths,
        weaknesses=weaknesses,
        feedback=feedback
    )


# ==================== Dashboard Routes ====================

@app.get("/api/dashboard", response_model=DashboardStats)
def get_dashboard_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get comprehensive dashboard statistics"""
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    # Get recent quiz scores
    recent_quizzes = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id
    ).order_by(QuizAttempt.created_at.desc()).limit(5).all()
    
    recent_quiz_scores = [
        {
            "quiz_type": q.quiz_type,
            "level": q.level,
            "module": q.module,
            "score": q.score,
            "passed": q.passed,
            "date": q.created_at.isoformat()
        }
        for q in recent_quizzes
    ]
    
    # Count completed lessons and quizzes
    total_lessons_completed = db.query(UserProgress).filter(
        UserProgress.user_id == current_user.id,
        UserProgress.completed == True
    ).count()
    
    total_quizzes_taken = db.query(QuizAttempt).filter(
        QuizAttempt.user_id == current_user.id
    ).count()
    
    # Generate AI insights
    recent_scores = [q.score for q in recent_quizzes]
    strengths = profile.strengths_weaknesses.get("strengths", [])
    weaknesses = profile.strengths_weaknesses.get("weaknesses", [])
    
    ai_insights = AdaptiveEngine.generate_ai_insights(
        strengths, weaknesses, profile.overall_progress, recent_scores
    )
    
    return DashboardStats(
        current_level=profile.current_level,
        current_module=profile.current_module,
        overall_progress=profile.overall_progress,
        topic_mastery=profile.topic_scores or {},
        strengths=strengths,
        weaknesses=weaknesses,
        recent_quiz_scores=recent_quiz_scores,
        ai_insights=ai_insights,
        total_lessons_completed=total_lessons_completed,
        total_quizzes_taken=total_quizzes_taken
    )


# ==================== Chatbot Routes ====================

@app.post("/api/chat/message", response_model=ChatMessageResponse)
def send_chat_message(
    request: ChatMessageRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send a message to the chatbot and get AI-powered response
    """
    # Get user profile for context
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    if not profile:
        raise HTTPException(status_code=404, detail="User profile not found")
    
    # Save user message
    user_message = ChatbotService.save_message(
        db=db,
        user_id=current_user.id,
        role="user",
        content=request.message,
        level=request.level,
        module=request.module,
        lesson=request.lesson,
        topic=request.topic
    )
    
    # Generate AI response
    response_data = ChatbotService.generate_response(
        user_message=request.message,
        user_profile=profile,
        db=db,
        level=request.level,
        module=request.module,
        lesson=request.lesson,
        topic=request.topic
    )
    
    # Save assistant message
    assistant_message = ChatbotService.save_message(
        db=db,
        user_id=current_user.id,
        role="assistant",
        content=response_data["content"],
        level=request.level,
        module=request.module,
        lesson=request.lesson,
        topic=request.topic,
        tokens_used=response_data.get("tokens_used", 0),
        response_time=response_data.get("response_time", 0.0)
    )
    
    return assistant_message


@app.get("/api/chat/history", response_model=ChatHistoryResponse)
def get_chat_history(
    limit: int = 50,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get chat history for the current user
    """
    messages = ChatbotService.get_chat_history(db, current_user.id, limit)
    
    # Reverse to get chronological order
    messages = list(reversed(messages))
    
    return ChatHistoryResponse(
        messages=messages,
        total_count=len(messages)
    )


@app.delete("/api/chat/history")
def clear_chat_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Clear chat history for the current user
    """
    count = ChatbotService.clear_chat_history(db, current_user.id)
    return {"message": f"Cleared {count} messages", "count": count}


@app.get("/api/chat/suggestions")
def get_suggested_questions(
    topic: str = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get suggested questions based on user context
    """
    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    
    if not profile:
        raise HTTPException(status_code=404, detail="User profile not found")
    
    suggestions = ChatbotService.get_suggested_questions(profile, topic)
    
    return {"suggestions": suggestions}


# ==================== Health Check ====================

@app.get("/")
def root():
    """API health check"""
    return {"message": "FinTech Adaptive Learning Platform API", "status": "running"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
