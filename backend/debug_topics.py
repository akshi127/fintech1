"""
Debug script to check topic matching logic
"""
from content_data import LEVELS_STRUCTURE, get_all_topics

print("All available topics:")
print("=" * 60)
all_topics = get_all_topics()
for i, topic in enumerate(all_topics, 1):
    print(f"{i}. {topic}")

print("\n" + "=" * 60)
print("Level 1 Module Structure:")
print("=" * 60)

for module_num, module_data in LEVELS_STRUCTURE[1]["modules"].items():
    print(f"\nModule {module_num}: {module_data['title']}")
    print(f"Module Topics: {module_data['topics']}")
    print(f"Lessons in this module:")
    
    for lesson_idx, lesson in enumerate(module_data["lessons"], start=1):
        lesson_topic = lesson.get("topic", "NO TOPIC")
        print(f"  {lesson_idx}. {lesson['title']}")
        print(f"     Topic: '{lesson_topic}'")

print("\n" + "=" * 60)
print("Testing topic matching for 'Introduction to FinTech':")
print("=" * 60)

test_topic = "Introduction to FinTech"
unlocked_count = 0

for module_num, module_data in LEVELS_STRUCTURE[1]["modules"].items():
    if test_topic in module_data["topics"]:
        print(f"\n✓ Module {module_num} contains topic '{test_topic}'")
        
        for lesson_idx, lesson in enumerate(module_data["lessons"], start=1):
            if lesson.get("topic") == test_topic:
                print(f"  ✓ Lesson {lesson_idx}: {lesson['title']}")
                unlocked_count += 1
            else:
                print(f"  ✗ Lesson {lesson_idx}: {lesson['title']} (topic: {lesson.get('topic')})")

print(f"\nTotal lessons that would be unlocked: {unlocked_count}")
