"""
Quiz questions for onboarding and module assessments
"""

# Onboarding Quiz - 20 questions covering all major topics
ONBOARDING_QUIZ = [
    {
        "id": 1,
        "question_text": "What does FinTech stand for?",
        "options": ["Financial Technology", "Final Technology", "Finance Technique", "Fiscal Technology"],
        "correct_answer": "Financial Technology",
        "topic": "Introduction to FinTech",
        "difficulty": "easy",
        "explanation": "FinTech is short for Financial Technology, representing the integration of technology into financial services."
    },
    {
        "id": 2,
        "question_text": "Which of the following is NOT a major FinTech domain?",
        "options": ["Digital Payments", "Blockchain", "Traditional Banking", "WealthTech"],
        "correct_answer": "Traditional Banking",
        "topic": "Introduction to FinTech",
        "difficulty": "easy",
        "explanation": "Traditional Banking is the conventional approach, while the others are FinTech innovations."
    },
    {
        "id": 21,
        "question_text": "When did the FinTech revolution begin to accelerate?",
        "options": ["1950s with credit cards", "1990s with internet banking", "2000s with mobile technology", "2010s with smartphones"],
        "correct_answer": "2000s with mobile technology",
        "topic": "Introduction to FinTech",
        "difficulty": "easy",
        "explanation": "The FinTech revolution accelerated in the 2000s with the rise of mobile technology and smartphones."
    },
    {
        "id": 22,
        "question_text": "What is the primary goal of FinTech?",
        "options": ["Replace all banks", "Make financial services more accessible and efficient", "Eliminate cash completely", "Increase banking fees"],
        "correct_answer": "Make financial services more accessible and efficient",
        "topic": "Introduction to FinTech",
        "difficulty": "easy",
        "explanation": "FinTech aims to make financial services more accessible, efficient, and user-friendly through technology."
    },
    {
        "id": 23,
        "question_text": "Which technology is NOT commonly used in FinTech?",
        "options": ["Artificial Intelligence", "Blockchain", "Cloud Computing", "Typewriters"],
        "correct_answer": "Typewriters",
        "topic": "Introduction to FinTech",
        "difficulty": "easy",
        "explanation": "Typewriters are outdated technology. FinTech uses modern technologies like AI, blockchain, and cloud computing."
    },
    {
        "id": 3,
        "question_text": "What does UPI stand for in digital payments?",
        "options": ["Universal Payment Interface", "Unified Payments Interface", "United Payment Integration", "Unique Payment ID"],
        "correct_answer": "Unified Payments Interface",
        "topic": "Digital Payments",
        "difficulty": "easy",
        "explanation": "UPI (Unified Payments Interface) enables instant bank-to-bank transfers using mobile phones."
    },
    {
        "id": 4,
        "question_text": "Which security measure replaces sensitive card data with unique tokens?",
        "options": ["Encryption", "Tokenization", "Hashing", "Compression"],
        "correct_answer": "Tokenization",
        "topic": "Digital Payments",
        "difficulty": "medium",
        "explanation": "Tokenization replaces card details with tokens to enhance security in digital transactions."
    },
    {
        "id": 5,
        "question_text": "What is a Neo Bank?",
        "options": ["A new branch of traditional bank", "A digital-only bank with no physical branches", "A bank for new customers", "A cryptocurrency bank"],
        "correct_answer": "A digital-only bank with no physical branches",
        "topic": "Banking",
        "difficulty": "easy",
        "explanation": "Neo banks are digital-only financial institutions that operate entirely through apps without physical branches."
    },
    {
        "id": 6,
        "question_text": "What does Open Banking enable?",
        "options": ["Free banking services", "24/7 branch access", "Third-party access to bank data via APIs", "Opening accounts without documents"],
        "correct_answer": "Third-party access to bank data via APIs",
        "topic": "Banking",
        "difficulty": "medium",
        "explanation": "Open Banking allows third-party developers to access bank data through APIs with customer consent."
    },
    {
        "id": 7,
        "question_text": "What is the 50/30/20 budgeting rule?",
        "options": ["50% savings, 30% needs, 20% wants", "50% needs, 30% wants, 20% savings", "50% wants, 30% savings, 20% needs", "50% income, 30% expenses, 20% tax"],
        "correct_answer": "50% needs, 30% wants, 20% savings",
        "topic": "Financial Literacy",
        "difficulty": "easy",
        "explanation": "The 50/30/20 rule suggests allocating 50% for needs, 30% for wants, and 20% for savings."
    },
    {
        "id": 8,
        "question_text": "What makes compound interest powerful?",
        "options": ["It's calculated monthly", "Interest is earned on both principal and accumulated interest", "It has lower rates", "It's tax-free"],
        "correct_answer": "Interest is earned on both principal and accumulated interest",
        "topic": "Financial Literacy",
        "difficulty": "medium",
        "explanation": "Compound interest grows exponentially because interest is calculated on principal plus previously earned interest."
    },
    {
        "id": 9,
        "question_text": "What is P2P lending?",
        "options": ["Person to Person lending through online platforms", "Private to Public lending", "Prepaid to Postpaid lending", "Primary to Permanent lending"],
        "correct_answer": "Person to Person lending through online platforms",
        "topic": "Digital Lending",
        "difficulty": "medium",
        "explanation": "P2P (Peer-to-Peer) lending connects borrowers directly with lenders through online platforms."
    },
    {
        "id": 10,
        "question_text": "What is alternative data in credit scoring?",
        "options": ["Backup credit reports", "Non-traditional data like mobile usage and utility payments", "Alternative credit cards", "Secondary income sources"],
        "correct_answer": "Non-traditional data like mobile usage and utility payments",
        "topic": "Digital Lending",
        "difficulty": "medium",
        "explanation": "Alternative data includes non-traditional sources like mobile usage, utility payments, and social behavior for credit assessment."
    },
    {
        "id": 11,
        "question_text": "What is the key feature of blockchain technology?",
        "options": ["Centralized control", "Immutable and distributed ledger", "High transaction fees", "Slow processing"],
        "correct_answer": "Immutable and distributed ledger",
        "topic": "Blockchain",
        "difficulty": "hard",
        "explanation": "Blockchain is a distributed ledger that is immutable, transparent, and decentralized."
    },
    {
        "id": 12,
        "question_text": "What are smart contracts?",
        "options": ["Legal contracts signed digitally", "Self-executing contracts with terms written in code", "Contracts with lawyers", "Mobile contract apps"],
        "correct_answer": "Self-executing contracts with terms written in code",
        "topic": "Blockchain",
        "difficulty": "hard",
        "explanation": "Smart contracts are self-executing programs on blockchain that automatically enforce agreement terms."
    },
    {
        "id": 13,
        "question_text": "What does RegTech help financial institutions with?",
        "options": ["Regular technology updates", "Regulatory compliance automation", "Regional technology", "Registration technology"],
        "correct_answer": "Regulatory compliance automation",
        "topic": "RegTech",
        "difficulty": "medium",
        "explanation": "RegTech (Regulatory Technology) automates compliance processes for financial institutions."
    },
    {
        "id": 14,
        "question_text": "What does KYC stand for?",
        "options": ["Keep Your Cash", "Know Your Customer", "Key Your Code", "Keep Your Credit"],
        "correct_answer": "Know Your Customer",
        "topic": "RegTech",
        "difficulty": "easy",
        "explanation": "KYC (Know Your Customer) is the process of verifying customer identity to prevent fraud."
    },
    {
        "id": 15,
        "question_text": "Which is a common cyber threat in FinTech?",
        "options": ["Phishing attacks", "Cloud storage", "Mobile apps", "Digital signatures"],
        "correct_answer": "Phishing attacks",
        "topic": "Cybersecurity",
        "difficulty": "medium",
        "explanation": "Phishing attacks use fraudulent emails or websites to steal sensitive information."
    },
    {
        "id": 16,
        "question_text": "What is the purpose of encryption in FinTech?",
        "options": ["Speed up transactions", "Convert data into unreadable format for security", "Reduce file size", "Improve user interface"],
        "correct_answer": "Convert data into unreadable format for security",
        "topic": "Cybersecurity",
        "difficulty": "medium",
        "explanation": "Encryption converts data into an unreadable format to protect it from unauthorized access."
    },
    {
        "id": 17,
        "question_text": "How does AI help in fraud detection?",
        "options": ["By replacing human employees", "By identifying suspicious patterns in transactions", "By increasing transaction speed", "By reducing costs only"],
        "correct_answer": "By identifying suspicious patterns in transactions",
        "topic": "AI and ML",
        "difficulty": "hard",
        "explanation": "AI uses machine learning to identify unusual patterns and behaviors that may indicate fraud."
    },
    {
        "id": 18,
        "question_text": "What is a robo-advisor?",
        "options": ["A robot that gives financial advice", "An automated investment platform using algorithms", "A human advisor with robot assistance", "A cryptocurrency trading bot"],
        "correct_answer": "An automated investment platform using algorithms",
        "topic": "WealthTech",
        "difficulty": "medium",
        "explanation": "Robo-advisors are automated platforms that provide investment advice and portfolio management using algorithms."
    },
    {
        "id": 19,
        "question_text": "What is embedded finance?",
        "options": ["Finance embedded in documents", "Financial services integrated into non-financial platforms", "Hidden financial charges", "Encrypted financial data"],
        "correct_answer": "Financial services integrated into non-financial platforms",
        "topic": "Future of FinTech",
        "difficulty": "medium",
        "explanation": "Embedded finance integrates financial services into non-financial platforms like e-commerce or ride-sharing apps."
    },
    {
        "id": 20,
        "question_text": "What does ESG stand for in sustainable investing?",
        "options": ["Economic, Social, Governance", "Environmental, Social, Governance", "Ethical, Sustainable, Green", "Environmental, Sustainable, Growth"],
        "correct_answer": "Environmental, Social, Governance",
        "topic": "Future of FinTech",
        "difficulty": "medium",
        "explanation": "ESG stands for Environmental, Social, and Governance factors used to evaluate sustainable investments."
    }
]


# Module quiz question pools (sample questions for each module)
MODULE_QUIZ_POOLS = {
    # Level 1, Module 1
    (1, 1): [
        {
            "id": 101,
            "question_text": "When did the FinTech revolution begin to accelerate?",
            "options": ["1950s with credit cards", "1990s with internet banking", "2000s with mobile technology", "2010s with blockchain"],
            "correct_answer": "2000s with mobile technology",
            "topic": "Introduction to FinTech",
            "difficulty": "easy",
            "explanation": "The modern FinTech revolution accelerated in the 2000s with mobile technology and smartphones."
        },
        {
            "id": 102,
            "question_text": "What is a key advantage of FinTech over traditional finance?",
            "options": ["More physical branches", "24/7 accessibility", "Higher fees", "Slower processing"],
            "correct_answer": "24/7 accessibility",
            "topic": "Introduction to FinTech",
            "difficulty": "easy",
            "explanation": "FinTech offers 24/7 accessibility, unlike traditional banking with limited hours."
        },
        {
            "id": 103,
            "question_text": "Which is NOT a FinTech domain?",
            "options": ["InsurTech", "RegTech", "Traditional Retail", "WealthTech"],
            "correct_answer": "Traditional Retail",
            "topic": "Introduction to FinTech",
            "difficulty": "easy",
            "explanation": "Traditional retail is not a FinTech domain; the others are technology-driven financial sectors."
        },
        {
            "id": 104,
            "question_text": "What is a major risk of FinTech adoption?",
            "options": ["Too much innovation", "Cybersecurity threats", "Lower costs", "Better user experience"],
            "correct_answer": "Cybersecurity threats",
            "topic": "Introduction to FinTech",
            "difficulty": "medium",
            "explanation": "Cybersecurity threats are a significant risk as FinTech systems handle sensitive financial data."
        },
        {
            "id": 105,
            "question_text": "Who are the key stakeholders in the FinTech ecosystem?",
            "options": ["Only startups", "Only banks", "Startups, banks, regulators, customers, and investors", "Only technology companies"],
            "correct_answer": "Startups, banks, regulators, customers, and investors",
            "topic": "Introduction to FinTech",
            "difficulty": "medium",
            "explanation": "The FinTech ecosystem includes diverse stakeholders working together to drive innovation."
        }
    ],
    # Level 1, Module 2
    (1, 2): [
        {
            "id": 201,
            "question_text": "What is the main benefit of digital payments?",
            "options": ["Physical cash handling", "Convenience and speed", "Higher transaction costs", "Limited accessibility"],
            "correct_answer": "Convenience and speed",
            "topic": "Digital Payments",
            "difficulty": "easy",
            "explanation": "Digital payments offer convenience and speed compared to traditional payment methods."
        },
        {
            "id": 202,
            "question_text": "Which company pioneered mobile wallets in India?",
            "options": ["Google Pay", "PhonePe", "Paytm", "Amazon Pay"],
            "correct_answer": "Paytm",
            "topic": "Digital Payments",
            "difficulty": "easy",
            "explanation": "Paytm was one of the first to popularize mobile wallets in India."
        },
        {
            "id": 203,
            "question_text": "What does 2FA stand for in payment security?",
            "options": ["Two-Factor Authentication", "Two-File Authorization", "Twice-Fast Access", "Two-Form Application"],
            "correct_answer": "Two-Factor Authentication",
            "topic": "Digital Payments",
            "difficulty": "medium",
            "explanation": "2FA (Two-Factor Authentication) adds an extra layer of security to transactions."
        },
        {
            "id": 204,
            "question_text": "What is a payment gateway?",
            "options": ["A physical gate at banks", "A service that processes online payments", "A type of wallet", "A banking regulation"],
            "correct_answer": "A service that processes online payments",
            "topic": "Digital Payments",
            "difficulty": "medium",
            "explanation": "Payment gateways facilitate secure online transactions between customers and merchants."
        },
        {
            "id": 205,
            "question_text": "What is a CBDC?",
            "options": ["Central Bank Digital Currency", "Commercial Bank Digital Credit", "Crypto-Based Digital Coin", "Central Bitcoin Digital Currency"],
            "correct_answer": "Central Bank Digital Currency",
            "topic": "Digital Payments",
            "difficulty": "hard",
            "explanation": "CBDC is a digital form of fiat currency issued by central banks."
        }
    ],
    # Add more module quiz pools as needed
}


def get_onboarding_quiz():
    """Return the onboarding quiz questions"""
    return ONBOARDING_QUIZ


def get_module_quiz(level: int, module: int, count: int = 10):
    """Get quiz questions for a specific module"""
    pool = MODULE_QUIZ_POOLS.get((level, module), [])
    
    # If we have a pool, return questions from it
    if pool:
        import random
        return random.sample(pool, min(count, len(pool)))
    
    # Otherwise, return a subset of onboarding questions for that topic
    # (In production, you'd have comprehensive question pools for each module)
    return []
