from typing import Dict, List, Tuple
import random

# Topic-specific thresholds
TOPIC_THRESHOLDS = {
    "Introduction to FinTech": 70,
    "Digital Payments": 75,
    "Banking": 75,
    "Financial Literacy": 70,
    "Digital Lending": 80,
    "Blockchain": 85,
    "RegTech": 80,
    "Cybersecurity": 85,
    "AI and ML": 90,
    "Big Data": 85,
    "InsurTech": 80,
    "WealthTech": 80,
    "Future of FinTech": 75,
}

# Topic difficulty levels
TOPIC_DIFFICULTY = {
    "Introduction to FinTech": "easy",
    "Digital Payments": "easy",
    "Banking": "easy",
    "Financial Literacy": "easy",
    "Digital Lending": "medium",
    "Blockchain": "hard",
    "RegTech": "medium",
    "Cybersecurity": "hard",
    "AI and ML": "hard",
    "Big Data": "hard",
    "InsurTech": "medium",
    "WealthTech": "medium",
    "Future of FinTech": "medium",
}

class AdaptiveEngine:
    """
    Core adaptive learning engine that personalizes the learning journey
    """
    
    @staticmethod
    def calculate_topic_threshold(topic: str) -> float:
        """Get the passing threshold for a specific topic"""
        return TOPIC_THRESHOLDS.get(topic, 75)
    
    @staticmethod
    def analyze_quiz_performance(answers: List, questions: List) -> Dict:
        """
        Analyze quiz performance and return topic-wise breakdown
        """
        topic_performance = {}
        
        # Create a mapping of question_id to answer for quick lookup
        answer_map = {}
        for answer in answers:
            # Handle both dict and Pydantic model
            question_id = answer.question_id if hasattr(answer, 'question_id') else answer.get("question_id")
            selected_answer = answer.selected_answer if hasattr(answer, 'selected_answer') else answer.get("selected_answer")
            answer_map[question_id] = selected_answer
        
        # Match answers to questions by ID
        for question in questions:
            topic = question.get("topic", "General")
            
            if topic not in topic_performance:
                topic_performance[topic] = {"correct": 0, "total": 0}
            
            topic_performance[topic]["total"] += 1
            
            # Get the question ID from the question object
            question_id = question.get("id")
            selected_answer = answer_map.get(question_id, "")
            correct_answer = question.get("correct_answer")
            
            # Normalize and compare answers (case-insensitive)
            if selected_answer and correct_answer:
                selected_norm = str(selected_answer).strip().lower()
                correct_norm = str(correct_answer).strip().lower()
                
                if selected_norm == correct_norm:
                    topic_performance[topic]["correct"] += 1
        
        return topic_performance
    
    @staticmethod
    def identify_strengths_weaknesses(topic_performance: Dict) -> Tuple[List[str], List[str]]:
        """
        Identify strengths and weaknesses based on topic performance
        """
        strengths = []
        weaknesses = []
        
        for topic, perf in topic_performance.items():
            if perf["total"] == 0:
                continue
            
            score = (perf["correct"] / perf["total"]) * 100
            threshold = AdaptiveEngine.calculate_topic_threshold(topic)
            
            if score >= threshold + 10:  # Exceeded threshold by 10%
                strengths.append(topic)
            elif score < threshold:
                weaknesses.append(topic)
        
        return strengths, weaknesses
    
    @staticmethod
    def calculate_module_threshold(topics: List[str]) -> float:
        """
        Calculate weighted threshold for a module based on its topics
        """
        if not topics:
            return 75
        
        thresholds = [TOPIC_THRESHOLDS.get(topic, 75) for topic in topics]
        return sum(thresholds) / len(thresholds)
    
    @staticmethod
    def personalize_lesson_plan(topic_scores: Dict[str, float], module_topics: List[str]) -> Dict:
        """
        Personalize lesson visibility and recommendations based on topic scores
        Returns: {
            'mandatory_lessons': [],
            'optional_lessons': [],
            'fast_track_lessons': [],
            'extra_practice': []
        }
        """
        plan = {
            "mandatory_lessons": [],
            "optional_lessons": [],
            "fast_track_lessons": [],
            "extra_practice": []
        }
        
        for topic in module_topics:
            score = topic_scores.get(topic, 0)
            threshold = AdaptiveEngine.calculate_topic_threshold(topic)
            
            if score >= threshold + 15:
                # Strong in this topic - can fast-track
                plan["fast_track_lessons"].append(topic)
            elif score >= threshold:
                # Adequate - some lessons optional
                plan["optional_lessons"].append(topic)
            else:
                # Weak - all lessons mandatory + extra practice
                plan["mandatory_lessons"].append(topic)
                plan["extra_practice"].append(topic)
        
        return plan
    
    @staticmethod
    def generate_adaptive_quiz(topic: str, difficulty: str, count: int, question_pool: List[Dict]) -> List[Dict]:
        """
        Generate adaptive quiz based on topic and difficulty
        """
        # Filter questions by topic and difficulty
        filtered = [q for q in question_pool if q.get("topic") == topic]
        
        if difficulty:
            filtered = [q for q in filtered if q.get("difficulty") == difficulty]
        
        # Randomly select questions
        if len(filtered) <= count:
            return filtered
        
        return random.sample(filtered, count)
    
    @staticmethod
    def generate_ai_insights(strengths: List[str], weaknesses: List[str], 
                            overall_progress: float, recent_scores: List[float]) -> str:
        """
        Generate personalized AI insights for the learner
        """
        insights = []
        
        # Progress-based insights
        if overall_progress < 25:
            insights.append("You're just getting started! Focus on building strong foundations.")
        elif overall_progress < 50:
            insights.append("Great progress! You're building momentum in your FinTech journey.")
        elif overall_progress < 75:
            insights.append("Excellent work! You're more than halfway through the program.")
        else:
            insights.append("Outstanding! You're nearing mastery of FinTech concepts.")
        
        # Strength-based insights
        if strengths:
            insights.append(f"Your strengths in {', '.join(strengths[:2])} are impressive. Consider exploring advanced topics in these areas.")
        
        # Weakness-based insights
        if weaknesses:
            insights.append(f"Focus on improving {', '.join(weaknesses[:2])}. Review the lessons and try practice quizzes.")
        
        # Performance trend
        if len(recent_scores) >= 3:
            if recent_scores[-1] > recent_scores[-2] > recent_scores[-3]:
                insights.append("Your scores are improving consistently. Keep up the excellent work!")
            elif recent_scores[-1] < recent_scores[-2]:
                insights.append("Your recent quiz performance dipped. Take time to review the material.")
        
        return " ".join(insights) if insights else "Keep learning and practicing to master FinTech concepts!"
    
    @staticmethod
    def should_unlock_next_module(quiz_score: float, topic_performance: Dict, module_topics: List[str]) -> bool:
        """
        Determine if the user should unlock the next module
        """
        # Calculate module threshold
        module_threshold = AdaptiveEngine.calculate_module_threshold(module_topics)
        
        # Check overall score
        if quiz_score < module_threshold:
            return False
        
        # Check individual topic performance
        for topic in module_topics:
            if topic in topic_performance:
                perf = topic_performance[topic]
                topic_score = (perf["correct"] / perf["total"]) * 100 if perf["total"] > 0 else 0
                topic_threshold = AdaptiveEngine.calculate_topic_threshold(topic)
                
                if topic_score < topic_threshold:
                    return False
        
        return True
    
    @staticmethod
    def calculate_overall_progress(completed_modules: int, total_modules: int) -> float:
        """
        Calculate overall progress percentage
        """
        if total_modules == 0:
            return 0.0
        return (completed_modules / total_modules) * 100
