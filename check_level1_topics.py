"""
Check lesson counts for each topic in Level 1 only
"""
from content_data import LEVELS_STRUCTURE

print("TOPIC LESSON COUNTS IN LEVEL 1 ONLY")
print("="*50)

# Count lessons for each topic in Level 1
topic_counts = {}

for module_num, module_data in LEVELS_STRUCTURE[1]["modules"].items():
    print(f"\nModule {module_num}: {module_data['title']}")

    for lesson in module_data["lessons"]:
        topic = lesson.get("topic", "No Topic")
        if topic not in topic_counts:
            topic_counts[topic] = 0
        topic_counts[topic] += 1
        print(f"  - {lesson['title']} ({topic})")

print("\n" + "="*50)
print("TOPIC SUMMARY:")
print("="*50)

for topic in sorted(topic_counts.keys()):
    count = topic_counts[topic]
    print(f"{topic"25"} {count"2"} lessons")

print("\nNote: All topics are in Level 1 modules, so these are the only lessons that will be unlocked.")
