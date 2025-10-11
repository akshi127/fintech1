"""
Create a simple test to verify the topic selection logic
"""
import sys
sys.path.append('.')

from content_data import LEVELS_STRUCTURE

def test_topic_selection():
    print("TESTING TOPIC SELECTION LOGIC")
    print("=" * 50)

    selected_topic = "Digital Payments"
    print(f"Selected topic: {selected_topic}")

    # Simulate what the current logic does
    unlocked_lessons = []

    # STEP 1: Unlock ALL Level 1 lessons (20 lessons)
    print("\nSTEP 1: Unlocking ALL Level 1 lessons")
    level1_count = 0
    for module_num, module_data in LEVELS_STRUCTURE[1]["modules"].items():
        for lesson_idx, lesson in enumerate(module_data["lessons"], start=1):
            unlocked_lessons.append({
                "level": 1,
                "module": module_num,
                "lesson": lesson_idx,
                "title": lesson["title"],
                "topic": lesson.get("topic", "")
            })
            level1_count += 1

    print(f"  Unlocked {level1_count} Level 1 lessons")

    # STEP 2: Unlock selected topic lessons in Level 1 only (5 more, but duplicates)
    print(f"\nSTEP 2: Unlocking '{selected_topic}' lessons in Level 1 only")
    selected_count = 0
    for module_num, module_data in LEVELS_STRUCTURE[1]["modules"].items():
        if selected_topic in module_data["topics"]:
            for lesson_idx, lesson in enumerate(module_data["lessons"], start=1):
                if lesson.get("topic") == selected_topic:
                    unlocked_lessons.append({
                        "level": 1,
                        "module": module_num,
                        "lesson": lesson_idx,
                        "title": lesson["title"],
                        "topic": lesson["topic"]
                    })
                    selected_count += 1

    print(f"  Unlocked {selected_count} additional {selected_topic} lessons")

    # Count unique lessons
    unique_lessons = []
    seen = set()
    for lesson in unlocked_lessons:
        lesson_key = (lesson["level"], lesson["module"], lesson["lesson"])
        if lesson_key not in seen:
            seen.add(lesson_key)
            unique_lessons.append(lesson)

    print("\nUNIQUE LESSONS:")
    print(f"Total unique lessons: {len(unique_lessons)}")
    print("Should show: 20 lessons (all of Level 1)")

    # Check if user is seeing 25
    if len(unlocked_lessons) == 25:
        print("\n❌ ISSUE: Raw count shows 25 lessons (20 + 5 duplicates)")
        print("✅ But unique count is 20 lessons")
        print("💡 Frontend might be showing raw count instead of unique count")
    else:
        print(f"\n✅ Raw count: {len(unlocked_lessons)} lessons")

if __name__ == "__main__":
    test_topic_selection()
