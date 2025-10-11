"""
Test script to show expected unlock counts for each topic
"""
from content_data import LEVELS_STRUCTURE

# Count all Level 1 lessons
level_1_count = 0
for module_data in LEVELS_STRUCTURE[1]["modules"].values():
    level_1_count += len(module_data["lessons"])

print("="*70)
print("EXPECTED UNLOCK COUNTS AFTER TOPIC SELECTION")
print("="*70)
print(f"\nLevel 1 (always unlocked): {level_1_count} lessons")
print("\nAdditional lessons by chosen topic (Levels 2-3):")
print("-"*70)

# Count lessons for each topic across all levels
topic_counts = {}

for level_num, level_data in LEVELS_STRUCTURE.items():
    if level_num == 1:
        continue  # Skip Level 1 as it's always unlocked
    
    for module_data in level_data["modules"].values():
        for topic in module_data["topics"]:
            if topic not in topic_counts:
                topic_counts[topic] = 0
            
            # Count lessons matching this topic
            for lesson in module_data["lessons"]:
                if lesson.get("topic") == topic:
                    topic_counts[topic] += 1

# Display results
for topic in sorted(topic_counts.keys()):
    total = level_1_count + topic_counts[topic]
    print(f"{topic:30} +{topic_counts[topic]:2} = {total:3} total lessons")

print("="*70)
print("\nNote: Level 1 topics will show the same total since they're")
print("already included in the base Level 1 count.")
print("="*70)
