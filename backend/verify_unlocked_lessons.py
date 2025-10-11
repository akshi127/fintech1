"""
Verify which lessons are unlocked for a user
"""
from database import get_db
from models import UserProgress, UserProfile

def verify_user_lessons(user_id=1):
    db = next(get_db())
    
    # Get user profile
    profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
    
    if not profile:
        print(f"User {user_id} not found")
        return
    
    print("="*70)
    print(f"USER {user_id} LESSON ACCESS STATUS")
    print("="*70)
    print(f"Onboarding Completed: {profile.onboarding_completed}")
    print(f"Preferred Topic: {profile.preferred_topic}")
    print(f"Current Level: {profile.current_level}")
    print(f"Current Module: {profile.current_module}")
    print("="*70)
    
    # Get all unlocked lessons
    progress_entries = db.query(UserProgress).filter(
        UserProgress.user_id == user_id
    ).order_by(
        UserProgress.level,
        UserProgress.module,
        UserProgress.lesson
    ).all()
    
    if not progress_entries:
        print("\n❌ NO LESSONS UNLOCKED")
        print("\nUser needs to:")
        print("1. Complete onboarding quiz")
        print("2. Select a preferred topic")
        return
    
    print(f"\n✅ TOTAL UNLOCKED LESSONS: {len(progress_entries)}")
    print("\nBreakdown by level:")
    
    by_level = {}
    for entry in progress_entries:
        if entry.level not in by_level:
            by_level[entry.level] = []
        by_level[entry.level].append(entry)
    
    for level in sorted(by_level.keys()):
        lessons = by_level[level]
        completed = sum(1 for l in lessons if l.completed)
        print(f"  Level {level}: {len(lessons)} unlocked, {completed} completed")
    
    print("\n" + "="*70)
    print("DETAILED LIST:")
    print("="*70)
    
    for entry in progress_entries:
        status = "✓ Completed" if entry.completed else "○ Not completed"
        print(f"Level {entry.level}, Module {entry.module}, Lesson {entry.lesson} - {status}")
    
    print("="*70)
    
    db.close()

if __name__ == "__main__":
    import sys
    user_id = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    verify_user_lessons(user_id)
