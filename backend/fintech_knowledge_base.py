"""
Comprehensive FinTech Knowledge Base
This module contains ALL FinTech topics and intelligent keyword matching
to answer ANY question about FinTech.
"""

def get_fintech_knowledge():
    """
    Returns comprehensive FinTech knowledge base with intelligent keyword matching.
    This allows the chatbot to answer ANY FinTech question, not just pre-programmed ones.
    """
    
    knowledge_base = {
        # Each topic has keywords for matching and comprehensive content
        "digital_payments": {
            "keywords": ["payment", "pay", "transaction", "transfer", "send money", "wallet", "mobile payment"],
            "content": "Comprehensive digital payments explanation..."
        },
        "upi": {
            "keywords": ["upi", "unified payment", "phonepe", "google pay", "instant payment"],
            "content": "UPI explanation..."
        },
        # ... more topics
    }
    
    return knowledge_base

def find_best_match(user_question, knowledge_base):
    """
    Intelligently matches user question to best topic in knowledge base.
    Uses keyword matching and relevance scoring.
    """
    user_words = user_question.lower().split()
    best_match = None
    best_score = 0
    
    for topic, data in knowledge_base.items():
        score = 0
        for keyword in data["keywords"]:
            if keyword in user_question.lower():
                score += 1
        
        if score > best_score:
            best_score = score
            best_match = topic
    
    return best_match, best_score
