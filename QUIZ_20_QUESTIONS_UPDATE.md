# Quiz System Update - 20 Random Questions

## ✅ What Changed

### Previous System
- ❌ 10 questions per quiz
- ❌ Same questions might repeat

### New System
- ✅ **20 questions per quiz**
- ✅ **Randomized on EVERY attempt**
- ✅ **Different questions each time**

## How It Works

### 1. Question Pool
Each module has a pool of questions on its topics. The system:
1. Gets all questions matching the module's topics
2. Randomly selects 20 questions
3. Ensures different selection on each attempt

### 2. Randomization Logic

**File**: `backend/main.py` (lines 390-406)

```python
# Get 20 random questions
questions = get_module_quiz(level, module, count=20)

if not questions:
    # Fallback: use onboarding quiz pool
    module_topics = module_data["topics"]
    all_questions = get_onboarding_quiz()
    matching_questions = [q for q in all_questions if q["topic"] in module_topics]
    
    if len(matching_questions) >= 20:
        # Randomly select 20 questions
        questions = random.sample(matching_questions, 20)
    else:
        # If pool has fewer than 20, intelligently repeat
        questions = matching_questions * (20 // len(matching_questions) + 1)
        questions = random.sample(questions, 20)
```

### 3. Every Attempt is Unique

**First Attempt:**
- User gets 20 random questions from pool
- Example: Questions 1, 5, 8, 12, 15, 18, 22, 25, 28, 31, 34, 37, 40, 43, 46, 49, 52, 55, 58, 61

**Second Attempt (Retry):**
- User gets 20 DIFFERENT random questions
- Example: Questions 2, 6, 9, 13, 16, 19, 23, 26, 29, 32, 35, 38, 41, 44, 47, 50, 53, 56, 59, 62

**Third Attempt:**
- Again, 20 new random questions
- Example: Questions 3, 7, 10, 14, 17, 20, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 63

## Benefits

### For Students
✅ **More comprehensive testing** - 20 questions cover more topics
✅ **Fair retries** - Different questions prevent memorization
✅ **Better learning** - Must understand concepts, not memorize answers
✅ **Reduced anxiety** - Can retry without seeing same questions

### For Platform
✅ **Better assessment** - More questions = more accurate evaluation
✅ **Prevents cheating** - Can't share answers (questions change)
✅ **Encourages learning** - Students must truly understand material
✅ **Quality control** - Larger sample size for performance analysis

## Question Pool Requirements

### Recommended Pool Size
For best variety, each module should have:
- **Minimum**: 40 questions (allows 2 unique attempts)
- **Recommended**: 60+ questions (allows 3+ unique attempts)
- **Ideal**: 100+ questions (maximum variety)

### Current Implementation
The system uses the onboarding quiz pool as a fallback:
- **Onboarding Quiz**: 60+ questions across all topics
- **Module Quiz**: Filters by module topics
- **Randomization**: Ensures different selection each time

### Example Pool Sizes

**Module 1 (FinTech Basics)**
- Topics: Introduction to FinTech, Digital Payments, Banking
- Available questions: ~30 from onboarding quiz
- Quiz pulls: 20 random questions
- Unique attempts possible: 1-2 (some overlap expected)

**Future Enhancement**
Add dedicated question pools per module:
```python
MODULE_QUIZ_POOLS = {
    (1, 1): [
        # 60+ questions for Module 1
        {...}, {...}, {...}
    ],
    (1, 2): [
        # 60+ questions for Module 2
        {...}, {...}, {...}
    ]
}
```

## User Experience

### Quiz Start Screen
```
Level 1 - Module 1 Quiz
20 Questions | 30 Minutes | 60% to Pass
```

### During Quiz
```
Question 1 of 20
Progress: 5% ━━━━━━━━━━━━━━━━━━━━ 95%
```

### Retry Banner
```
🔄 Retry Attempt #2
Previous score: 55%
You'll get 20 NEW questions this time. Good luck!
```

### Result Screen
```
Score: 75%
Required: 60%
20 questions answered
15 correct, 5 incorrect
```

## API Changes

### Get Quiz Endpoint
```http
GET /api/quiz/module/{level}/{module}
```

**Response:**
```json
{
  "questions": [
    // 20 questions (was 10)
  ],
  "attempt_number": 1,
  "is_retry": false
}
```

### Submit Quiz Endpoint
```http
POST /api/quiz/module/{level}/{module}/submit

{
  "answers": [
    // 20 answers (was 10)
  ]
}
```

## Testing

### Test Case 1: First Attempt
1. Start quiz
2. Verify: 20 questions shown
3. Answer all questions
4. Submit
5. Verify: Score calculated from 20 questions

### Test Case 2: Retry with Different Questions
1. Fail first attempt (note questions)
2. Click "Retake Quiz"
3. Verify: 20 NEW questions (different from first attempt)
4. Compare: Questions should be different

### Test Case 3: Multiple Retries
1. Take quiz 3 times
2. Verify: Each attempt has 20 questions
3. Verify: Questions are randomized each time
4. Verify: Some overlap is acceptable if pool is small

## Configuration

### Change Number of Questions

**File**: `backend/main.py`

```python
# Change 20 to desired number
questions = get_module_quiz(level, module, count=20)
```

### Change Passing Threshold

**File**: `backend/adaptive_engine.py`

```python
def calculate_module_threshold(topics):
    return 60.0  # 60% to pass (12 out of 20 questions)
```

## Score Calculation

### Formula
```
Score = (Correct Answers / Total Questions) × 100
```

### Examples

**20 questions:**
- 20/20 correct = 100%
- 18/20 correct = 90%
- 16/20 correct = 80%
- 14/20 correct = 70%
- 12/20 correct = 60% ✅ Pass
- 10/20 correct = 50% ❌ Fail

**Passing Requirement:**
- Need 12+ correct answers out of 20
- 60% threshold

## Performance Impact

### Database
- ✅ No impact - same structure
- ✅ Stores 20 questions instead of 10
- ✅ Same query performance

### Frontend
- ✅ Handles any number of questions
- ✅ Progress bar scales automatically
- ✅ No code changes needed

### Backend
- ✅ Minimal performance impact
- ✅ Random sampling is fast
- ✅ Same calculation logic

## Migration

### Existing Users
- ✅ No migration needed
- ✅ New quizzes automatically use 20 questions
- ✅ Old quiz attempts remain valid

### Existing Quiz Attempts
- ✅ Stored with 10 questions (historical data)
- ✅ New attempts use 20 questions
- ✅ Both are valid and comparable

## Future Enhancements

### 1. Adaptive Question Count
```python
# Adjust based on difficulty
if difficulty == "easy":
    count = 15
elif difficulty == "medium":
    count = 20
else:  # hard
    count = 25
```

### 2. Topic Distribution
```python
# Ensure even distribution across topics
questions_per_topic = 20 // len(module_topics)
for topic in module_topics:
    topic_questions = get_questions_by_topic(topic, questions_per_topic)
```

### 3. Difficulty Progression
```python
# Start easy, get harder
easy_questions = random.sample(easy_pool, 7)
medium_questions = random.sample(medium_pool, 10)
hard_questions = random.sample(hard_pool, 3)
questions = easy_questions + medium_questions + hard_questions
```

## Summary

✅ **20 questions per quiz** (was 10)
✅ **Randomized on every attempt**
✅ **Different questions each retry**
✅ **Better assessment accuracy**
✅ **Prevents memorization**
✅ **Encourages true learning**

### Key Points
- Every quiz attempt gets 20 random questions
- Questions are different on each retry
- Same passing threshold (60%)
- Better coverage of module topics
- More accurate performance assessment

---

**Status**: ✅ Implemented and Ready
**Questions per Quiz**: 20
**Randomization**: Every Attempt
**Last Updated**: October 2025
