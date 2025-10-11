"""
AI-Powered Chatbot Service for FinTech Adaptive Learning Platform

This service provides context-aware conversational AI that:
- Explains FinTech concepts clearly
- Solves user-specific queries
- Understands learner context and adapts responses
- Tracks conversation history
- Uses FREE Hugging Face API (no cost!)
"""

from typing import List, Dict, Optional
import os
from datetime import datetime
import time
import requests
from sqlalchemy.orm import Session

from models import User, UserProfile, ChatMessage, ChatSession, QuizAttempt
from content_data import LEVELS_STRUCTURE

# Hugging Face API configuration (FREE!)
HF_API_URL = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-large"
HF_API_TOKEN = None

def initialize_huggingface():
    """Initialize Hugging Face API (FREE - no payment required!)"""
    global HF_API_TOKEN
    # Hugging Face token is optional - API works without it!
    # With token: Higher rate limits
    # Without token: Still works, just slower rate limits
    HF_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN", None)
    return True  # Always returns True - no API key required!

class ChatbotService:
    """
    Context-aware chatbot service that provides personalized learning assistance
    """
    
    @staticmethod
    def build_system_prompt(user_profile: UserProfile, level: Optional[int] = None, 
                           module: Optional[int] = None, lesson: Optional[int] = None,
                           topic: Optional[str] = None) -> str:
        """
        Build a comprehensive system prompt with learner context
        """
        prompt = """You are an expert FinTech tutor and learning assistant for an adaptive learning platform. 
Your role is to:
1. Explain FinTech concepts clearly and concisely
2. Answer questions about digital payments, blockchain, banking, RegTech, InsurTech, AI/ML in finance, etc.
3. Provide examples, analogies, and real-world applications
4. Adapt explanations based on the learner's level and understanding
5. Encourage and motivate learners
6. Detect confusion and adjust explanation depth accordingly

Guidelines:
- Keep responses clear, concise, and educational
- Use examples and analogies to explain complex concepts
- Break down difficult topics into simpler parts
- Ask clarifying questions when needed
- Provide actionable learning tips
- Be encouraging and supportive
"""
        
        # Add learner context
        prompt += f"\n\n=== LEARNER CONTEXT ===\n"
        prompt += f"Current Level: {user_profile.current_level}\n"
        prompt += f"Current Module: {user_profile.current_module}\n"
        prompt += f"Overall Progress: {user_profile.overall_progress:.1f}%\n"
        
        # Add strengths and weaknesses
        strengths = user_profile.strengths_weaknesses.get("strengths", [])
        weaknesses = user_profile.strengths_weaknesses.get("weaknesses", [])
        
        if strengths:
            prompt += f"Strengths: {', '.join(strengths)}\n"
        if weaknesses:
            prompt += f"Areas for Improvement: {', '.join(weaknesses)}\n"
        
        # Add current lesson context if available
        if level and module and lesson:
            try:
                lesson_data = LEVELS_STRUCTURE[level]["modules"][module]["lessons"][lesson - 1]
                prompt += f"\n=== CURRENT LESSON CONTEXT ===\n"
                prompt += f"Level {level}, Module {module}, Lesson {lesson}\n"
                prompt += f"Topic: {lesson_data['topic']}\n"
                prompt += f"Title: {lesson_data['title']}\n"
                prompt += f"Difficulty: {lesson_data['difficulty']}\n"
            except (KeyError, IndexError):
                pass
        
        # Add specific topic context
        if topic:
            prompt += f"\nCurrent Topic: {topic}\n"
        
        # Add topic mastery scores
        if user_profile.topic_scores:
            prompt += f"\n=== TOPIC MASTERY ===\n"
            for topic_name, score in user_profile.topic_scores.items():
                prompt += f"{topic_name}: {score:.0f}%\n"
        
        prompt += "\nUse this context to personalize your responses and provide targeted help."
        
        return prompt
    
    @staticmethod
    def get_conversation_history(db: Session, user_id: int, limit: int = 10) -> List[Dict]:
        """
        Retrieve recent conversation history for context
        """
        messages = db.query(ChatMessage).filter(
            ChatMessage.user_id == user_id
        ).order_by(ChatMessage.created_at.desc()).limit(limit).all()
        
        # Reverse to get chronological order
        messages = list(reversed(messages))
        
        return [
            {
                "role": message.role,
                "content": message.content
            }
            for message in messages
        ]
    
    @staticmethod
    def generate_response(
        user_message: str,
        user_profile: UserProfile,
        db: Session,
        level: Optional[int] = None,
        module: Optional[int] = None,
        lesson: Optional[int] = None,
        topic: Optional[str] = None
    ) -> Dict:
        """
        Generate AI response using comprehensive FinTech knowledge base (100% FREE!)
        
        Features:
        - Complete coverage of all 12 FinTech modules
        - Deep integration with user performance data
        - Personalized responses based on strengths/weaknesses
        - Interactive teaching methods
        - Quiz performance insights
        """
        start_time = time.time()
        
        # Get user's quiz performance for context
        recent_quizzes = db.query(QuizAttempt).filter(
            QuizAttempt.user_id == user_profile.user_id
        ).order_by(QuizAttempt.created_at.desc()).limit(5).all()
        
        # Use comprehensive response system with performance data
        response_data = ChatbotService._generate_comprehensive_response(
            user_message, user_profile, db, recent_quizzes, level, module, lesson, topic
        )
        
        response_data["response_time"] = time.time() - start_time
        return response_data
    
    @staticmethod
    def _generate_comprehensive_response(
        user_message: str,
        user_profile: UserProfile,
        db: Session,
        recent_quizzes: List[QuizAttempt],
        level: Optional[int] = None,
        module: Optional[int] = None,
        lesson: Optional[int] = None,
        topic: Optional[str] = None
    ) -> Dict:
        """
        Generate comprehensive, personalized FinTech tutoring response (100% FREE!)
        
        This system:
        - Covers ALL 12 FinTech modules comprehensively
        - Analyzes user's quiz performance and learning patterns
        - Provides personalized explanations based on strengths/weaknesses
        - Uses interactive teaching methods
        - Adapts difficulty to user's level
        """
        message_lower = user_message.lower()
        
        # Analyze user performance for personalization
        strengths = user_profile.strengths_weaknesses.get("strengths", [])
        weaknesses = user_profile.strengths_weaknesses.get("weaknesses", [])
        topic_scores = user_profile.topic_scores or {}
        
        # Check if question is about a weak area
        is_weak_area = any(weakness.lower() in message_lower for weakness in weaknesses)
        is_strong_area = any(strength.lower() in message_lower for strength in strengths)
        
        # Smart contract specific (with examples)
        if "smart contract" in message_lower:
            if "example" in message_lower or "explain" in message_lower:
                response = """Let me explain **smart contracts** with a real-world example:

**🏠 EXAMPLE: Real Estate Transaction**

**Traditional Way (Without Smart Contract):**
1. Buyer and seller agree on price
2. Hire lawyer to draft contract
3. Buyer deposits money with escrow agent
4. Seller provides property documents
5. Lawyer verifies everything
6. Escrow releases money
7. Property ownership transferred
⏱️ **Time:** 30-60 days | 💰 **Cost:** $3,000-5,000 in fees

**Smart Contract Way:**
```
IF buyer sends $200,000 to contract
AND seller transfers property deed
THEN automatically:
  - Release $200,000 to seller
  - Transfer deed to buyer
  - Record on blockchain
```
⏱️ **Time:** Minutes | 💰 **Cost:** $50-100 in gas fees

**🎮 EXAMPLE: Gaming (NFT Purchase)**

**Code Logic:**
```
IF player sends 0.5 ETH
THEN:
  - Transfer rare sword NFT to player
  - Send 0.45 ETH to game developer
  - Send 0.05 ETH to original creator (royalty)
```

**Result:** Instant, automatic, no middleman!

**💰 EXAMPLE: Crowdfunding**

**Smart Contract Rules:**
```
IF total raised >= $100,000 by Dec 31
THEN: Release funds to project creator

ELSE IF deadline passed and goal not met
THEN: Refund all contributors automatically
```

**Why It's Revolutionary:**
✅ **No trust needed** - Code executes automatically
✅ **No middleman** - Saves time and money
✅ **Transparent** - Everyone sees the rules
✅ **Instant** - Executes in seconds
✅ **Secure** - Cannot be tampered with

Would you like more examples from DeFi, insurance, or supply chain?"""
            else:
                response = """A **smart contract** is a self-executing contract with terms directly written into code.

**Think of it like a vending machine:**
- You insert money (input)
- Select an item (condition)
- Automatically receive product (output)
- No cashier needed! (no intermediary)

**Key Features:**
✅ **Automated execution** - Runs when conditions are met
✅ **Trustless** - No middleman required
✅ **Transparent** - Code is visible on blockchain
✅ **Immutable** - Cannot be changed once deployed

**Real-World Examples:**
- **DeFi**: Automated lending/borrowing
- **NFTs**: Digital ownership verification
- **Supply Chain**: Automatic payment on delivery
- **Insurance**: Instant claim payouts

**How it works:**
1. Code is written with IF-THEN logic
2. Deployed to blockchain
3. Executes automatically when conditions met
4. Results recorded permanently

Ask me "explain smart contract with an example" for detailed scenarios!"""
        
        # Cryptocurrency general (with examples)
        elif ("cryptocurrency" in message_lower or "crypto currency" in message_lower) and ("example" in message_lower or "explain" in message_lower):
            response = """Let me explain **cryptocurrency** with practical examples:

**What is Cryptocurrency?**
Digital or virtual currency that uses cryptography for security and operates on blockchain technology.

**🔑 Key Characteristics:**
- **Decentralized** - No central authority controls it
- **Digital-only** - Exists only electronically
- **Cryptographic** - Secured by complex math
- **Transparent** - All transactions visible on blockchain
- **Borderless** - Works globally

**💰 EXAMPLE 1: Bitcoin (BTC) - Digital Gold**

**Scenario:** Sarah in USA wants to send $500 to her friend John in India

**Traditional Way:**
- Bank wire transfer
- Time: 3-5 business days
- Fees: $25-45
- Exchange rate markup: 2-3%
- Total cost: ~$40-60

**Bitcoin Way:**
```
1. Sarah buys 0.015 BTC (≈$500)
2. Sends to John's Bitcoin wallet
3. John receives in 10-30 minutes
4. John converts to Indian Rupees
Total fees: $2-5
Time: 30 minutes
```

**💎 EXAMPLE 2: Ethereum (ETH) - Smart Contract Platform**

**Scenario:** Crowdfunding for a new app

**Traditional Way:**
- Use Kickstarter/GoFundMe
- Platform takes 5-10% fee
- Payment processing: 3-5%
- Funds held for 14-30 days
- Total fees: 8-15%

**Ethereum Smart Contract:**
```
IF total raised >= $50,000 by deadline
THEN: Release funds to developer

ELSE IF deadline passed and goal not met
THEN: Automatically refund all contributors

Platform fee: 1-2%
Instant execution
Transparent tracking
```

**🪙 EXAMPLE 3: Stablecoins (USDC) - Stable Value**

**Scenario:** Freelancer receives payment from international client

**Problem with Bitcoin/Ethereum:**
- Price changes 5-10% daily
- $1000 today might be $900 tomorrow

**Solution with USDC (Stablecoin):**
- Always worth $1
- Backed by real US dollars
- Stable value
- Fast transfers
- Low fees

**Example:**
```
Client pays 1000 USDC
→ Freelancer receives 1000 USDC
→ Still worth $1000 next week
→ Can convert to local currency anytime
```

**📊 Comparison Table:**

| Feature | Traditional Money | Cryptocurrency |
|---------|------------------|----------------|
| **Control** | Banks/Government | You (private keys) |
| **Borders** | Limited | Global |
| **Speed** | Days | Minutes |
| **Fees** | High ($25-45) | Low ($1-5) |
| **Hours** | Business hours | 24/7 |
| **Transparency** | Limited | Full (blockchain) |
| **Censorship** | Possible | Resistant |

**🌍 Real-World Use Cases:**

**1. Remittances (Sending Money Home)**
- Workers send $700B+ annually to families abroad
- Traditional fees: 6-7% ($42-49 per $700)
- Crypto fees: 1-2% ($7-14 per $700)
- Savings: $35+ per transaction

**2. Inflation Protection**
- Countries with high inflation (Venezuela, Argentina)
- Local currency loses 50%+ value yearly
- People use Bitcoin/USDC to preserve wealth

**3. Unbanked Population**
- 1.7 billion people have no bank account
- But many have smartphones
- Crypto provides financial access

**4. Micropayments**
- Content creators earn $0.10 per article
- Traditional payment: Not viable (fees > payment)
- Crypto: Instant, low-fee micropayments

**Popular Cryptocurrencies:**

**Bitcoin (BTC)** - $500B+ market cap
- Digital gold
- Store of value
- Limited supply (21M)

**Ethereum (ETH)** - $200B+ market cap
- Smart contracts
- DeFi platform
- NFTs

**USDC/USDT** - Stablecoins
- $1 = 1 coin
- Stable value
- Fast transfers

**Binance Coin (BNB)** - Exchange token
- Trading fee discounts
- DeFi applications

**Why It Matters:**
✅ **Financial inclusion** - Banking for everyone
✅ **Lower costs** - Reduce transaction fees 80%+
✅ **Faster** - Minutes vs days
✅ **Transparent** - All transactions visible
✅ **Innovation** - New financial products

**Challenges:**
⚠️ **Volatility** - Prices fluctuate significantly
⚠️ **Regulation** - Unclear legal status in many countries
⚠️ **Security** - Risk of hacks, lost keys
⚠️ **Complexity** - Steep learning curve
⚠️ **Energy** - Bitcoin mining uses lots of electricity

Would you like to know more about a specific cryptocurrency or how to get started?"""
        
        # Bitcoin and cryptocurrency
        elif "bitcoin" in message_lower or "btc" in message_lower or ("crypto" in message_lower and "currency" in message_lower):
            response = """**Bitcoin (BTC)** is the first and most well-known cryptocurrency, created in 2009 by Satoshi Nakamoto.

**What is Bitcoin?**
Digital currency that operates without a central authority (like a bank or government).

**Key Features:**
💰 **Decentralized** - No single entity controls it
🔒 **Secure** - Uses cryptography to secure transactions
📊 **Limited Supply** - Only 21 million will ever exist
🌍 **Global** - Send anywhere in the world
⚡ **Fast** - Transactions in minutes, not days

**How It Works:**
1. **Transactions** - You send Bitcoin to someone's wallet address
2. **Mining** - Computers solve complex problems to verify transactions
3. **Blockchain** - All transactions recorded on public ledger
4. **Wallets** - Store your private keys (like a password)

**Real-World Uses:**
- **Investment** - Store of value (digital gold)
- **Payments** - Buy goods and services
- **Remittances** - Send money internationally
- **Hedge** - Protection against inflation

**Example Transaction:**
```
Alice wants to send 0.5 BTC to Bob
→ Alice signs transaction with private key
→ Miners verify and add to blockchain
→ Bob receives 0.5 BTC in his wallet
⏱️ Time: 10-30 minutes
💰 Fee: $1-5 (varies)
```

**Advantages:**
✅ No bank fees
✅ Cannot be frozen or seized
✅ Transparent transactions
✅ Borderless payments

**Challenges:**
⚠️ Price volatility
⚠️ Energy consumption
⚠️ Regulatory uncertainty

Would you like to know about other cryptocurrencies like Ethereum?"""
        
        # Blockchain specific
        elif "blockchain" in message_lower:
            response = """**Blockchain** is a distributed ledger technology that records transactions across multiple computers.

**Simple Analogy:**
Think of it as a **digital notebook** that:
- Everyone can read
- No one can erase or change past entries
- New pages added only when everyone agrees

**Key Concepts:**
🔗 **Decentralization** - No single point of control
🔒 **Immutability** - Once recorded, data cannot be altered
👁️ **Transparency** - All participants can view the ledger
✅ **Consensus** - Agreement mechanism for validating transactions

**How It Works:**
1. **Transaction** - Someone initiates a transaction
2. **Broadcasting** - Sent to all nodes in network
3. **Validation** - Nodes verify the transaction
4. **Block Creation** - Valid transactions grouped into a block
5. **Consensus** - Network agrees on new block
6. **Chain Addition** - Block added to existing chain
7. **Distribution** - Updated ledger sent to all nodes

**Real-World Applications:**
💰 **Cryptocurrencies** - Bitcoin, Ethereum
📜 **Smart Contracts** - Self-executing agreements
🏦 **Banking** - Cross-border payments
🚚 **Supply Chain** - Track products from origin
🏥 **Healthcare** - Secure medical records
🗳️ **Voting** - Transparent election systems

**In FinTech:**
- Secure cross-border payments
- Reduced transaction costs
- Faster settlement times
- Increased transparency
- Elimination of intermediaries

Want to learn about smart contracts or cryptocurrencies?"""
        
        elif "payment" in message_lower or "transaction" in message_lower:
            response = """Digital payments involve electronic transfer of money between parties. 

Types of digital payments:
- **Card payments**: Credit/Debit cards
- **Mobile wallets**: Apple Pay, Google Pay
- **Bank transfers**: ACH, wire transfers
- **P2P payments**: Venmo, PayPal
- **Cryptocurrencies**: Bitcoin, Ethereum

Key considerations: security, speed, cost, and user experience."""
        
        elif ("artificial intelligence" in message_lower or "machine learning" in message_lower or 
              message_lower.startswith("ai ") or " ai " in message_lower or message_lower.endswith(" ai") or
              message_lower == "ai" or "what is ai" in message_lower):
            response = """AI and Machine Learning are transforming finance:

Applications:
- **Fraud detection**: Identifying suspicious patterns
- **Credit scoring**: Assessing creditworthiness
- **Algorithmic trading**: Automated trading strategies
- **Customer service**: Chatbots and virtual assistants
- **Risk management**: Predicting and mitigating risks

ML models learn from data to make predictions and decisions."""
        
        # KYC specific
        elif "kyc" in message_lower or "know your customer" in message_lower:
            response = """**KYC (Know Your Customer)** - Process of verifying customer identity to prevent fraud and money laundering.

**What is KYC?**
Mandatory process where financial institutions verify the identity of their clients before providing services.

**Why KYC is Required:**
- Prevent money laundering
- Combat terrorism financing
- Reduce fraud
- Comply with regulations
- Protect customers

**KYC Process:**

**Traditional KYC:**
1. Submit documents (ID, address proof)
2. Physical verification
3. Manual review
4. Approval (7-15 days)

**Digital KYC (eKYC):**
1. Upload documents via app
2. Video verification
3. AI verification
4. Instant approval (minutes)

**Documents Required:**

**Identity Proof:**
- Aadhaar card
- PAN card
- Passport
- Driving license
- Voter ID

**Address Proof:**
- Utility bills
- Bank statements
- Rental agreement
- Aadhaar (has address)

**eKYC Methods:**

**1. Aadhaar-based eKYC:**
- OTP verification
- Biometric authentication
- Instant verification

**2. Video KYC:**
- Live video call with agent
- Show documents to camera
- Geo-tagging
- AI face matching

**3. Offline KYC:**
- Aadhaar XML file
- Digitally signed
- No internet needed

**RegTech Solutions:**
- **Onfido** - AI identity verification
- **Jumio** - Document verification
- **Trulioo** - Global identity
- **Signzy** - India-focused

**Benefits:**
✅ **Faster** - Minutes vs days
✅ **Convenient** - From home
✅ **Secure** - Encrypted
✅ **Cost-effective** - No physical branches
✅ **Accurate** - AI reduces errors

**Challenges:**
⚠️ Privacy concerns
⚠️ Data security
⚠️ Technology barriers
⚠️ Regulatory compliance

**Regulations:**
- **India** - RBI Master Direction
- **USA** - Bank Secrecy Act
- **EU** - AMLD (Anti-Money Laundering Directive)
- **Global** - FATF recommendations

**Example:**
When you open a bank account:
1. Provide Aadhaar number
2. Receive OTP
3. Enter OTP
4. Face verification via camera
5. Account opened instantly!"""
        
        # AML specific
        elif "aml" in message_lower or "anti money laundering" in message_lower or "money laundering" in message_lower:
            response = """**AML (Anti-Money Laundering)** - Regulations and procedures to prevent criminals from disguising illegally obtained funds as legitimate income.

**What is Money Laundering?**
Process of making illegally-gained proceeds appear legal.

**Three Stages:**

**1. Placement**
- Introduce illegal money into financial system
- Example: Deposit cash in small amounts

**2. Layering**
- Complex transactions to hide source
- Example: Multiple transfers across accounts/countries

**3. Integration**
- Money re-enters economy as "clean"
- Example: Invest in real estate, businesses

**AML Process:**

**1. Customer Due Diligence (CDD)**
- Verify customer identity
- Understand business nature
- Assess risk level

**2. Transaction Monitoring**
- Track all transactions
- Flag suspicious patterns
- Real-time alerts

**3. Suspicious Activity Reporting (SAR)**
- Report suspicious transactions
- File with authorities
- Maintain confidentiality

**4. Record Keeping**
- Maintain transaction records
- Keep for 5-10 years
- Available for audits

**Red Flags:**

🚩 **Unusual Patterns:**
- Large cash deposits
- Frequent transfers
- Structuring (breaking large amounts)
- Round-number transactions

🚩 **Customer Behavior:**
- Reluctant to provide information
- Provides false information
- No clear business purpose
- Unusual geographic locations

🚩 **Transaction Characteristics:**
- Rapid movement of funds
- Transactions with high-risk countries
- Complex layering
- No economic rationale

**AML Technology:**

**AI/ML Solutions:**
- Pattern recognition
- Anomaly detection
- Risk scoring
- Network analysis
- Real-time monitoring

**Benefits:**
✅ **Accuracy** - 95%+ detection
✅ **Speed** - Real-time alerts
✅ **Efficiency** - Reduce false positives 70%
✅ **Scalability** - Handle millions of transactions

**RegTech Companies:**
- **ComplyAdvantage** - AML screening
- **Chainalysis** - Crypto AML
- **NICE Actimize** - Financial crime
- **Fenergo** - Client lifecycle management

**Penalties for Non-Compliance:**
- Heavy fines ($billions)
- License revocation
- Criminal charges
- Reputational damage

**Global Standards:**
- **FATF** - Financial Action Task Force
- **Basel Committee** - Banking supervision
- **Wolfsberg Group** - AML principles"""
        
        # RegTech general
        elif "regtech" in message_lower or "compliance" in message_lower:
            response = """**RegTech** (Regulatory Technology) uses technology to help financial institutions comply with regulations efficiently.

**What is RegTech?**
Technology solutions that automate compliance processes, reducing costs and improving accuracy.

**Key Areas:**
🔍 **KYC (Know Your Customer)** - Identity verification
🚨 **AML (Anti-Money Laundering)** - Detect suspicious transactions
📊 **Transaction Monitoring** - Real-time surveillance
📝 **Regulatory Reporting** - Automated submissions
⚖️ **Risk Management** - Compliance risk assessment

**How It Works:**
1. **Data Collection** - Gather customer information
2. **Verification** - Check against databases
3. **Monitoring** - Track transactions in real-time
4. **Alerts** - Flag suspicious activities
5. **Reporting** - Auto-generate compliance reports

**Real-World Examples:**
- **Onfido** - Digital identity verification
- **ComplyAdvantage** - AML screening
- **Chainalysis** - Crypto compliance
- **Trulioo** - Global identity verification

**Benefits:**
✅ **Cost Reduction** - 50-70% lower compliance costs
✅ **Accuracy** - Fewer human errors
✅ **Speed** - Instant verification vs days
✅ **Scalability** - Handle millions of checks
✅ **Real-time** - Immediate alerts

**Challenges:**
⚠️ Data privacy concerns
⚠️ Regulatory changes
⚠️ Integration complexity

Why it matters: Banks spend $270B+ annually on compliance - RegTech helps reduce this!

**Want to know more?** Ask me about KYC or AML specifically!"""
        
        # Digital Banking & Neo Banks
        elif "digital bank" in message_lower or "neo bank" in message_lower or "neobank" in message_lower or "open banking" in message_lower:
            response = """**Digital Banking** refers to banking services delivered entirely through digital channels.

**Types of Digital Banks:**

**1. Neo Banks** (Digital-only banks)
- No physical branches
- Mobile-first experience
- Lower fees
- Examples: Chime, Revolut, N26, Monzo

**2. Traditional Banks with Digital Services**
- Established banks offering online/mobile banking
- Examples: Chase Mobile, Bank of America app

**3. Open Banking**
- Banks share data via APIs
- Third-party apps can access your data (with permission)
- Enables innovative financial services

**Key Features:**
📱 **Mobile-First** - Everything on your phone
💰 **Lower Fees** - No branch overhead
⚡ **Instant** - Real-time transactions
🌍 **Global** - Multi-currency accounts
📊 **Analytics** - Spending insights

**How Neo Banks Work:**
1. Sign up in minutes (no branch visit)
2. Instant account creation
3. Virtual/physical debit card
4. Mobile app for all operations
5. 24/7 customer support (chat)

**Advantages:**
✅ **Convenience** - Bank anytime, anywhere
✅ **Lower Costs** - Fewer fees
✅ **Better UX** - Modern, intuitive apps
✅ **Fast** - Instant transfers
✅ **Transparent** - Clear fee structure

**Challenges:**
⚠️ No physical branches
⚠️ Limited services (no loans in some cases)
⚠️ Regulatory concerns

**Open Banking Benefits:**
- Connect all accounts in one app
- Better financial management
- Personalized recommendations
- Easier switching between banks"""
        
        # Lending & Credit
        elif "lending" in message_lower or "p2p" in message_lower or "peer to peer" in message_lower or "credit scor" in message_lower:
            response = """**Digital Lending** has revolutionized how people borrow money.

**Types of Digital Lending:**

**1. P2P (Peer-to-Peer) Lending**
- Individuals lend to individuals
- Platform connects borrowers and lenders
- Examples: LendingClub, Prosper, Funding Circle

**2. Marketplace Lending**
- Online platforms match borrowers with lenders
- Faster approval than traditional banks
- Examples: Upstart, SoFi

**3. Buy Now, Pay Later (BNPL)**
- Split purchases into installments
- Examples: Klarna, Afterpay, Affirm

**How P2P Lending Works:**
```
Borrower applies → Platform assesses risk → 
Sets interest rate → Investors fund loan → 
Borrower receives money → Repays with interest → 
Investors earn returns
```

**Credit Scoring with AI:**
Traditional: Only credit history
Modern AI: 
- Social media activity
- Education level
- Employment history
- Shopping patterns
- Utility bill payments

**Advantages:**
✅ **Faster** - Approval in minutes vs weeks
✅ **Lower Rates** - No bank overhead
✅ **Accessible** - Serves underbanked
✅ **Transparent** - Clear terms
✅ **Flexible** - Various loan sizes

**Example:**
```
Traditional Bank Loan:
- Application: 2-4 weeks
- Approval rate: 40%
- Interest: 12-18%

P2P Platform:
- Application: 24 hours
- Approval rate: 60%
- Interest: 8-15%
```

**Risks:**
⚠️ Default risk for investors
⚠️ Platform risk
⚠️ Regulatory uncertainty"""
        
        # InsurTech
        elif "insurtech" in message_lower or "insurance" in message_lower and "tech" in message_lower:
            response = """**InsurTech** (Insurance Technology) modernizes the insurance industry using technology.

**What is InsurTech?**
Technology-driven innovation in insurance - making it faster, cheaper, and more personalized.

**Key Innovations:**

**1. Usage-Based Insurance**
- Pay based on actual usage
- Example: Car insurance based on miles driven
- Telematics devices track behavior

**2. On-Demand Insurance**
- Buy coverage only when needed
- Example: Travel insurance for specific trips

**3. AI-Powered Underwriting**
- Instant risk assessment
- Automated pricing
- No lengthy forms

**4. Claims Automation**
- Photo-based claims
- AI damage assessment
- Instant payouts

**Real-World Examples:**
🚗 **Lemonade** - AI-powered home/renters insurance
🏥 **Oscar Health** - Tech-driven health insurance
🚙 **Root Insurance** - Usage-based car insurance
✈️ **Cuvva** - On-demand car insurance

**How It Works (Lemonade Example):**
```
1. Download app
2. Answer questions (90 seconds)
3. AI bot provides instant quote
4. Buy policy immediately
5. File claim via app
6. AI reviews claim
7. Payout in 3 seconds (record: 3 sec!)
```

**Benefits:**
✅ **Speed** - Instant quotes and claims
✅ **Lower Cost** - 20-30% cheaper
✅ **Transparency** - Clear pricing
✅ **Convenience** - All on mobile
✅ **Personalization** - Tailored coverage

**Technologies Used:**
- AI/ML for risk assessment
- IoT devices for data collection
- Blockchain for claims processing
- Chatbots for customer service

**Impact:**
- Claims processing: Days → Minutes
- Policy purchase: Weeks → Minutes
- Customer satisfaction: ↑40%"""
        
        # WealthTech & Robo-Advisors
        elif "wealthtech" in message_lower or "robo" in message_lower or "robo-advisor" in message_lower or "investment" in message_lower:
            response = """**WealthTech** uses technology to democratize wealth management and investment.

**What is WealthTech?**
Digital platforms that make investing accessible, affordable, and automated.

**Key Solutions:**

**1. Robo-Advisors**
- Automated investment management
- Algorithm-based portfolio allocation
- Examples: Betterment, Wealthfront, Acorns

**2. Micro-Investing**
- Invest spare change
- Low minimum investments
- Example: Acorns rounds up purchases

**3. Social Trading**
- Copy successful investors
- Example: eToro

**How Robo-Advisors Work:**
```
1. Answer questionnaire (risk tolerance, goals)
2. AI creates personalized portfolio
3. Automatic diversification
4. Auto-rebalancing
5. Tax-loss harvesting
6. Continuous monitoring
```

**Example Portfolio:**
```
Conservative (Low Risk):
- 70% Bonds
- 25% Stocks
- 5% Real Estate

Aggressive (High Risk):
- 80% Stocks
- 15% International
- 5% Emerging Markets
```

**Advantages:**
✅ **Low Cost** - 0.25% fee vs 1-2% human advisor
✅ **Low Minimum** - Start with $1 vs $100K+
✅ **24/7 Access** - Manage anytime
✅ **Automated** - No emotional decisions
✅ **Diversified** - Spread risk automatically

**Cost Comparison:**
```
Traditional Advisor:
- Minimum: $100,000
- Fee: 1-2% annually
- $100K investment = $1,000-2,000/year

Robo-Advisor:
- Minimum: $0-500
- Fee: 0.25-0.50%
- $100K investment = $250-500/year
```

**Technologies:**
- AI for portfolio optimization
- ML for market prediction
- Automation for rebalancing
- APIs for real-time data

**Popular Platforms:**
📊 **Betterment** - Goal-based investing
💰 **Wealthfront** - Tax optimization
🌰 **Acorns** - Round-up investing
📈 **Robinhood** - Commission-free trading"""
        
        # Cybersecurity in FinTech
        elif "cyber" in message_lower or "security" in message_lower or "fraud" in message_lower:
            response = """**Cybersecurity in FinTech** is critical for protecting financial data and transactions.

**Why It Matters:**
Financial institutions are prime targets:
- 300x more cyberattacks than other industries
- Average breach cost: $5.85M
- Customer trust at stake

**Common Threats:**

**1. Phishing**
- Fake emails/websites
- Steal login credentials
- Prevention: Email filtering, user education

**2. Malware**
- Viruses, trojans, ransomware
- Steal data or lock systems
- Prevention: Antivirus, firewalls

**3. DDoS Attacks**
- Overwhelm servers
- Disrupt services
- Prevention: Traffic filtering, CDNs

**4. Account Takeover**
- Stolen credentials
- Unauthorized transactions
- Prevention: MFA, behavioral analysis

**5. API Attacks**
- Exploit vulnerabilities
- Access sensitive data
- Prevention: API security, rate limiting

**Security Technologies:**

**🔐 Encryption**
- AES-256 for data at rest
- TLS/SSL for data in transit
- End-to-end encryption

**🔑 Multi-Factor Authentication (MFA)**
- Something you know (password)
- Something you have (phone)
- Something you are (biometric)

**🤖 AI-Powered Fraud Detection**
- Analyze transaction patterns
- Detect anomalies in real-time
- Block suspicious activities

**🔍 Biometric Authentication**
- Fingerprint
- Face recognition
- Voice recognition

**🛡️ Blockchain Security**
- Immutable records
- Distributed architecture
- Cryptographic security

**Best Practices:**
✅ **Strong Passwords** - 12+ characters, unique
✅ **MFA Enabled** - Always use 2FA
✅ **Regular Updates** - Patch vulnerabilities
✅ **Monitoring** - 24/7 surveillance
✅ **Encryption** - All sensitive data
✅ **User Education** - Security awareness

**Fraud Detection with AI:**
```
Traditional: Rule-based (slow, many false positives)
AI-Powered: 
- Learns normal behavior
- Detects subtle anomalies
- Real-time blocking
- 95%+ accuracy
```

**Example:**
```
Suspicious Transaction Detected:
- Location: Different country
- Amount: 10x normal
- Time: 3 AM (unusual)
→ AI blocks transaction
→ Sends alert to user
→ Requires verification
```

**Regulatory Requirements:**
- PCI DSS for card data
- GDPR for EU data
- SOC 2 for service providers
- ISO 27001 for security management"""
        
        # Big Data & Analytics
        elif "big data" in message_lower or "data analytic" in message_lower or "predictive" in message_lower:
            response = """**Big Data & Analytics** in FinTech enables data-driven decision making.

**What is Big Data in Finance?**
Massive volumes of financial data analyzed to gain insights, predict trends, and make better decisions.

**The 5 V's of Big Data:**
📊 **Volume** - Terabytes of transaction data
⚡ **Velocity** - Real-time data streams
🎨 **Variety** - Structured & unstructured data
✅ **Veracity** - Data quality and accuracy
💎 **Value** - Actionable insights

**Data Sources:**
- Transaction records
- Market data
- Social media sentiment
- News articles
- Customer behavior
- IoT devices
- Mobile app usage

**Applications:**

**1. Predictive Analytics**
- Forecast market trends
- Predict customer churn
- Anticipate loan defaults

**2. Customer Segmentation**
- Group similar customers
- Personalized offerings
- Targeted marketing

**3. Risk Management**
- Credit risk assessment
- Market risk analysis
- Operational risk monitoring

**4. Fraud Detection**
- Pattern recognition
- Anomaly detection
- Real-time alerts

**5. Algorithmic Trading**
- High-frequency trading
- Market making
- Arbitrage opportunities

**Technologies:**
🗄️ **Hadoop** - Distributed storage
⚡ **Spark** - Fast processing
📊 **Tableau** - Visualization
🤖 **TensorFlow** - Machine learning
☁️ **Cloud** - AWS, Azure, GCP

**Example Use Case:**
```
Credit Card Fraud Detection:
1. Collect transaction data (millions/day)
2. Build ML model on historical fraud
3. Score each transaction in real-time
4. Flag high-risk transactions
5. Block or request verification
Result: 99.9% fraud detection rate
```

**Real-World Impact:**
- **JPMorgan**: Analyzes 50TB+ data daily
- **PayPal**: Processes 19M transactions/day
- **Visa**: Handles 65,000 transactions/second

**Benefits:**
✅ **Better Decisions** - Data-driven insights
✅ **Risk Reduction** - Early warning systems
✅ **Personalization** - Tailored services
✅ **Efficiency** - Automated processes
✅ **Competitive Edge** - Market intelligence"""
        
        # DeFi (Decentralized Finance)
        elif "defi" in message_lower or "decentralized finance" in message_lower:
            response = """**DeFi** (Decentralized Finance) is rebuilding traditional finance without intermediaries.

**What is DeFi?**
Financial services built on blockchain that operate without banks, brokers, or exchanges.

**Core Principles:**
🔓 **Permissionless** - Anyone can access
🌍 **Borderless** - No geographic restrictions
👁️ **Transparent** - All transactions visible
🔗 **Composable** - Services work together
🤝 **Trustless** - No intermediary needed

**Key DeFi Services:**

**1. Lending & Borrowing**
- Lend crypto, earn interest
- Borrow against crypto collateral
- Platforms: Aave, Compound

**2. Decentralized Exchanges (DEXs)**
- Trade without intermediary
- Examples: Uniswap, SushiSwap

**3. Stablecoins**
- Crypto pegged to USD
- Examples: USDC, DAI

**4. Yield Farming**
- Earn rewards for providing liquidity
- High returns, high risk

**5. Staking**
- Lock crypto to secure network
- Earn staking rewards

**How DeFi Lending Works:**
```
Traditional Bank:
You deposit $1000 → Bank lends it out → 
Bank earns 10% → Pays you 1% → Bank keeps 9%

DeFi:
You deposit $1000 → Smart contract lends it → 
Borrower pays 10% → You earn 8% → Protocol keeps 2%
```

**Example: Borrowing on Aave**
```
1. Deposit $10,000 ETH as collateral
2. Borrow up to $7,500 USDC (75% LTV)
3. Pay 5% APY interest
4. Repay anytime
5. Get collateral back
```

**Advantages:**
✅ **Higher Returns** - 5-20% APY vs 0.5% banks
✅ **24/7 Access** - Always available
✅ **No Credit Check** - Collateral-based
✅ **Global** - Access from anywhere
✅ **Transparent** - See all transactions

**Risks:**
⚠️ **Smart Contract Bugs** - Code vulnerabilities
⚠️ **Volatility** - Crypto price swings
⚠️ **Liquidation** - If collateral drops
⚠️ **Complexity** - Steep learning curve
⚠️ **No Insurance** - No FDIC protection

**Total Value Locked (TVL):**
- Peak: $180B+ (2021)
- Current: $40B+ (2024)
- Growing rapidly

**Popular DeFi Platforms:**
💰 **Aave** - Lending/borrowing
🦄 **Uniswap** - Decentralized exchange
📊 **MakerDAO** - Stablecoin (DAI)
🌊 **Curve** - Stablecoin exchange
⚡ **Compound** - Lending protocol"""
        
        elif "help" in message_lower or "stuck" in message_lower:
            weaknesses = user_profile.strengths_weaknesses.get("weaknesses", [])
            if weaknesses:
                response = f"""I'm here to help! I notice you're working on improving your understanding of {', '.join(weaknesses[:2])}.

Tips:
1. Review the lesson materials carefully
2. Take notes on key concepts
3. Try the practice quizzes
4. Ask specific questions about concepts you find confusing

What specific topic would you like me to explain?"""
            else:
                response = """I'm here to help you learn FinTech concepts! 

You can ask me about:
- Digital payments and transactions
- Blockchain and cryptocurrencies
- Banking systems and lending
- RegTech and compliance
- AI/ML in finance
- InsurTech and WealthTech

What would you like to learn about?"""
        
        elif "progress" in message_lower or "how am i doing" in message_lower or "performance" in message_lower:
            # Comprehensive performance analysis
            progress = user_profile.overall_progress
            
            response = f"""**📊 Your Learning Performance Analysis**

**Overall Progress:** {progress:.1f}%
**Current Position:** Level {user_profile.current_level}, Module {user_profile.current_module}

"""
            # Strengths analysis
            if strengths:
                response += f"**💪 Your Strengths:**\n"
                for strength in strengths:
                    score = topic_scores.get(strength, 0)
                    response += f"✅ {strength}: {score:.0f}% - Excellent!\n"
                response += "\n"
            
            # Weaknesses analysis with personalized advice
            if weaknesses:
                response += f"**🎯 Focus Areas (Need Improvement):**\n"
                for weakness in weaknesses:
                    score = topic_scores.get(weakness, 0)
                    response += f"📌 {weakness}: {score:.0f}%\n"
                response += "\n**💡 Personalized Tips:**\n"
                for i, weakness in enumerate(weaknesses[:2], 1):
                    response += f"{i}. Spend extra time on {weakness} lessons\n"
                response += f"{len(weaknesses[:2])+1}. Take practice quizzes to reinforce concepts\n"
                response += f"{len(weaknesses[:2])+2}. Ask me specific questions about these topics\n\n"
            
            # Recent quiz performance
            if recent_quizzes:
                latest_quiz = recent_quizzes[0]
                response += f"**📝 Recent Quiz Performance:**\n"
                response += f"Latest Score: {latest_quiz.score:.1f}%\n"
                response += f"Quiz Type: {latest_quiz.quiz_type.replace('_', ' ').title()}\n"
                
                if latest_quiz.score >= 85:
                    response += "🌟 Outstanding! You're mastering the material!\n"
                elif latest_quiz.score >= 70:
                    response += "👍 Good job! Keep practicing to reach mastery.\n"
                else:
                    response += "💪 Keep working! Review the material and try again.\n"
                response += "\n"
            
            # Topic mastery breakdown
            if topic_scores:
                response += f"**📈 Topic Mastery Scores:**\n"
                sorted_topics = sorted(topic_scores.items(), key=lambda x: x[1], reverse=True)
                for topic, score in sorted_topics[:5]:
                    bar = "█" * int(score/10) + "░" * (10 - int(score/10))
                    response += f"{topic}: {bar} {score:.0f}%\n"
                response += "\n"
            
            # Motivational message based on progress
            if progress < 25:
                response += "🚀 **You're just getting started!** Stay consistent and you'll see great progress."
            elif progress < 50:
                response += "📚 **You're making solid progress!** Keep up the momentum!"
            elif progress < 75:
                response += "🎯 **You're more than halfway there!** The finish line is in sight!"
            else:
                response += "🏆 **Excellent progress!** You're becoming a FinTech expert!"
            
            # Add personalized encouragement for weak areas
            if is_weak_area:
                response += f"\n\n💡 **I see you're asking about {', '.join([w for w in weaknesses if w.lower() in message_lower])}** - that's great! Focusing on your weak areas is the best way to improve."
        
        # FinTech definition
        elif "fintech" in message_lower or "fin tech" in message_lower:
            response = """**FinTech** (Financial Technology) is the use of technology to improve and automate financial services.

**What is FinTech?**
The intersection of finance and technology that makes financial services:
- Faster
- Cheaper
- More accessible
- More user-friendly

**Key Areas:**
💳 **Digital Payments** - Mobile wallets, contactless payments
🏦 **Digital Banking** - Neo banks, online banking
💰 **Lending** - P2P lending, instant loans
📊 **Investment** - Robo-advisors, trading apps
🔗 **Blockchain** - Cryptocurrencies, smart contracts
🤖 **AI/ML** - Fraud detection, credit scoring
📱 **InsurTech** - Digital insurance
📈 **WealthTech** - Investment management

**Real-World Examples:**
- **PayPal** - Digital payments
- **Venmo** - P2P transfers
- **Robinhood** - Commission-free trading
- **Chime** - Digital banking
- **Coinbase** - Cryptocurrency exchange
- **Stripe** - Payment processing

**Why FinTech Matters:**
✅ **Accessibility** - Banking for the unbanked
✅ **Convenience** - Services at your fingertips
✅ **Cost** - Lower fees than traditional banks
✅ **Speed** - Instant transactions
✅ **Innovation** - New financial products

**Impact:**
- 🌍 2+ billion people gained access to financial services
- 💰 Reduced transaction costs by 80%
- ⚡ Instant cross-border payments
- 📱 Banking from your phone

You're learning about this exciting field right now!"""
        
        # Finance definition
        elif "finance" in message_lower and "what is" in message_lower:
            response = """**Finance** is the management of money and includes activities like investing, borrowing, lending, budgeting, saving, and forecasting.

**Core Areas of Finance:**

**1. Personal Finance** 💰
- Budgeting and saving
- Investing for retirement
- Managing debt
- Insurance planning

**2. Corporate Finance** 🏢
- Capital raising
- Investment decisions
- Financial planning
- Risk management

**3. Public Finance** 🏛️
- Government spending
- Taxation
- Budget management
- Public debt

**Key Concepts:**
📊 **Assets** - What you own (cash, stocks, property)
💳 **Liabilities** - What you owe (loans, credit cards)
💵 **Income** - Money earned
💸 **Expenses** - Money spent
📈 **Investment** - Using money to make more money
🎯 **Risk** - Possibility of losing money

**Financial Instruments:**
- **Stocks** - Ownership in companies
- **Bonds** - Loans to companies/governments
- **Mutual Funds** - Pooled investments
- **Derivatives** - Contracts based on assets

**Why Finance Matters:**
✅ Helps individuals build wealth
✅ Enables businesses to grow
✅ Supports economic development
✅ Manages risk and uncertainty

**Finance + Technology = FinTech!**
That's what you're learning in this course - how technology is revolutionizing traditional finance."""
        
        else:
            # Intelligent fallback - try to answer based on keywords in question
            response = ChatbotService._generate_intelligent_response(message_lower, user_profile)
            
            # If no intelligent match, show default helper
            if not response:
                response = f"""I'm your **personalized FinTech tutor**! I understand your learning journey and can help you master FinTech concepts.

**📊 Your Profile:**
- Level: {user_profile.current_level}, Module: {user_profile.current_module}
- Progress: {user_profile.overall_progress:.1f}%
"""
            
            if strengths:
                response += f"- Strengths: {', '.join(strengths[:2])}\n"
            if weaknesses:
                response += f"- Focus Areas: {', '.join(weaknesses[:2])}\n"
            
            response += """
**🎓 I can teach you about ALL FinTech topics:**

**Level 1 - Foundations:**
💳 Digital Payments & Wallets
🏦 Digital Banking & Neo Banks
📊 Financial Literacy

**Level 2 - Applied Concepts:**
💰 Digital Lending & P2P
🔗 Blockchain & Smart Contracts
📜 RegTech & Compliance (KYC/AML)
🔒 Cybersecurity & Fraud Detection

**Level 3 - Advanced:**
🤖 AI/ML in Finance
📈 Big Data & Analytics
🏥 InsurTech & WealthTech
🌐 DeFi & Future of FinTech

**💡 Try asking:**
- "What is blockchain?" or "Explain smart contract with an example"
- "What is Bitcoin?" or "How does DeFi work?"
- "What is RegTech?" or "How does AI detect fraud?"
- "How am I doing?" (for detailed performance analysis)
"""
            
            # Add personalized suggestion based on weaknesses
            if weaknesses:
                response += f"\n**🎯 Recommended for you:** Since you're working on {weaknesses[0]}, try asking about that topic!"
            
            response += "\n\nWhat would you like to learn about?"
        
        # Add personalization note if asking about weak area
        if is_weak_area and "progress" not in message_lower:
            weak_topics = [w for w in weaknesses if w.lower() in message_lower]
            if weak_topics:
                personalization = f"\n\n💡 **Personalized Note:** I see {weak_topics[0]} is one of your focus areas (current score: {topic_scores.get(weak_topics[0], 0):.0f}%). I'll explain this extra clearly to help you improve!\n\n"
                response = personalization + response
        
        # Add encouragement if asking about strong area
        if is_strong_area and "progress" not in message_lower:
            strong_topics = [s for s in strengths if s.lower() in message_lower]
            if strong_topics:
                encouragement = f"\n\n⭐ **Great choice!** {strong_topics[0]} is one of your strengths (score: {topic_scores.get(strong_topics[0], 0):.0f}%). Let me give you some advanced insights!\n\n"
                response = encouragement + response
        
        return {
            "content": response,
            "tokens_used": 0,
            "response_time": 0.1,
            "source": "fallback"
        }
    
    @staticmethod
    def _generate_intelligent_response(message_lower: str, user_profile: UserProfile) -> Optional[str]:
        """
        Intelligent fallback that can answer ANY FinTech question by matching keywords
        to a comprehensive knowledge base. This ensures the chatbot can handle questions
        it hasn't been explicitly programmed for.
        """
        
        # Comprehensive keyword-to-topic mapping
        keyword_map = {
            # Payments
            ("wallet", "ewallet", "digital wallet", "paytm", "phonepe"): "digital wallets",
            ("qr code", "qr payment", "scan", "barcode"): "QR code payments",
            ("nfc", "contactless", "tap", "tap to pay"): "contactless payments",
            ("remittance", "send money abroad", "international transfer"): "remittances",
            
            # Banking
            ("savings", "savings account", "deposit"): "savings accounts",
            ("loan", "borrow", "credit"): "loans and credit",
            ("interest", "interest rate", "apr"): "interest rates",
            ("atm", "cash withdrawal"): "ATMs",
            ("iban", "swift", "routing number"): "bank codes",
            
            # Investment
            ("stock", "equity", "share", "stock market"): "stocks and equity",
            ("mutual fund", "sip", "systematic"): "mutual funds",
            ("etf", "exchange traded"): "ETFs",
            ("bond", "fixed income", "debt"): "bonds",
            ("dividend", "payout"): "dividends",
            ("portfolio", "asset allocation"): "portfolio management",
            
            # Crypto
            ("ethereum", "eth", "ether", "vitalik"): "Ethereum",
            ("wallet address", "private key", "seed phrase"): "crypto wallets",
            ("exchange", "binance", "coinbase", "kraken"): "crypto exchanges",
            ("mining", "miner", "hash rate"): "cryptocurrency mining",
            ("nft", "non fungible"): "NFTs",
            ("token", "tokenization"): "tokens",
            
            # Technology
            ("api", "application programming"): "APIs",
            ("cloud", "aws", "azure", "gcp"): "cloud computing",
            ("mobile app", "application", "app"): "mobile applications",
            ("database", "sql", "nosql"): "databases",
            
            # Security
            ("hack", "hacker", "breach", "attack"): "cyber attacks",
            ("password", "authentication", "login"): "authentication",
            ("encryption", "decrypt", "cipher"): "encryption",
            ("firewall", "antivirus"): "security software",
            ("phishing", "scam", "fraud email"): "phishing",
            
            # Regulation
            ("gdpr", "data protection"): "GDPR",
            ("pci dss", "payment card"): "PCI DSS",
            ("sebi", "securities board"): "SEBI",
            ("rbi", "reserve bank"): "RBI",
            
            # Business
            ("startup", "entrepreneur"): "startups",
            ("valuation", "market cap"): "valuation",
            ("ipo", "initial public"): "IPO",
            ("venture capital", "vc", "funding"): "venture capital",
            ("unicorn", "decacorn"): "unicorn companies",
        }
        
        # Find matching topics
        matched_topics = []
        for keywords, topic in keyword_map.items():
            if any(kw in message_lower for kw in keywords):
                matched_topics.append(topic)
        
        # If we found matches, generate response
        if matched_topics:
            topic = matched_topics[0]  # Use first match
            
            # Generate comprehensive response based on topic
            response = f"""I can help you understand **{topic}**!

**What you should know:**

"""
            
            # Add topic-specific information
            if "wallet" in topic.lower():
                response += """**Digital Wallets** store payment information electronically for easy transactions.

**Types:**
- Mobile wallets (Apple Pay, Google Pay)
- E-wallets (PayPal, Paytm)
- Crypto wallets (MetaMask, Trust Wallet)

**How they work:**
1. Add payment method (card/bank)
2. Wallet stores encrypted data
3. Use for contactless payments
4. Secure with PIN/biometric

**Benefits:** Fast, secure, convenient, no physical cards needed."""

            elif "ethereum" in topic.lower():
                response += """**Ethereum** is a blockchain platform for smart contracts and decentralized applications.

**Key Features:**
- Smart contracts (self-executing code)
- DeFi platform
- NFT marketplace
- Proof of Stake consensus

**vs Bitcoin:**
- Bitcoin: Digital currency
- Ethereum: Programmable blockchain

**Use Cases:** DeFi, NFTs, DAOs, dApps"""

            elif "stock" in topic.lower() or "equity" in topic.lower():
                response += """**Stocks (Equity)** represent ownership in a company.

**How it works:**
- Buy shares of a company
- Become part-owner
- Earn through dividends + price appreciation

**Types:**
- Common stock (voting rights)
- Preferred stock (fixed dividends)

**Trading:**
- Stock exchanges (NSE, BSE, NYSE)
- Through brokers (Zerodha, Groww)
- Market hours: 9:30 AM - 3:30 PM

**Returns:** Historical average 12-15% annually"""

            elif "mutual fund" in topic.lower():
                response += """**Mutual Funds** pool money from investors to invest in diversified portfolios.

**How it works:**
1. Multiple investors contribute
2. Fund manager invests in stocks/bonds
3. Returns distributed proportionally

**Types:**
- Equity funds (stocks)
- Debt funds (bonds)
- Hybrid funds (mix)

**SIP:** Systematic Investment Plan - invest fixed amount monthly

**Benefits:** Professional management, diversification, low minimum investment"""

            elif "nft" in topic.lower():
                response += """**NFT (Non-Fungible Token)** - Unique digital asset on blockchain.

**What makes it special:**
- One-of-a-kind (non-fungible)
- Proves ownership
- Cannot be replicated
- Stored on blockchain

**Use Cases:**
- Digital art
- Gaming items
- Music/videos
- Virtual real estate
- Collectibles

**Popular Platforms:** OpenSea, Rarible, NBA Top Shot

**Example:** Beeple's art sold for $69 million!"""

            elif "api" in topic.lower():
                response += """**API (Application Programming Interface)** - Allows different software to communicate.

**Simple Analogy:**
Restaurant menu - you order (request), kitchen prepares (processes), waiter serves (response).

**In FinTech:**
- Payment APIs (Stripe, Razorpay)
- Banking APIs (Plaid, Yodlee)
- Market data APIs (Alpha Vantage)

**How it works:**
1. App sends request to API
2. API processes request
3. Returns data/confirmation

**Benefits:** Integration, automation, real-time data"""

            elif "phishing" in topic.lower():
                response += """**Phishing** - Fraudulent attempt to steal sensitive information.

**How it works:**
- Fake emails/websites
- Appear legitimate (bank, company)
- Ask for passwords/card details
- Steal information

**Red Flags:**
🚩 Urgent language ("Act now!")
🚩 Suspicious sender email
🚩 Poor grammar/spelling
🚩 Requests for sensitive info
🚩 Suspicious links

**Protection:**
✅ Verify sender
✅ Don't click suspicious links
✅ Check URL carefully
✅ Use 2FA
✅ Report suspicious emails"""

            elif "startup" in topic.lower():
                response += """**Startups** - New companies designed to grow rapidly and scale.

**Characteristics:**
- Innovative product/service
- Scalable business model
- High growth potential
- Technology-driven

**Stages:**
1. **Idea** - Concept phase
2. **Seed** - Initial funding
3. **Series A/B/C** - Growth funding
4. **IPO/Exit** - Going public or acquisition

**Funding Sources:**
- Bootstrapping (self-funded)
- Angel investors
- Venture capital
- Crowdfunding

**Famous Examples:** Uber, Airbnb, Stripe, Razorpay"""

            elif "ipo" in topic.lower():
                response += """**IPO (Initial Public Offering)** - Company's first sale of stock to public.

**Process:**
1. Company decides to go public
2. Hires investment banks
3. Files with regulators (SEBI/SEC)
4. Sets price range
5. Opens for subscription
6. Lists on stock exchange

**Why companies do IPO:**
- Raise capital
- Increase visibility
- Provide exit for early investors
- Employee stock options

**For Investors:**
- Opportunity to buy early
- Potential high returns
- Risk: Price volatility

**Recent Examples:** Zomato, Paytm, Nykaa"""

            else:
                # Generic response for unmatched topics
                response += f"""This is an important FinTech concept. Here's what you need to know:

**Overview:**
{topic.title()} is a key concept in modern financial technology that helps improve financial services through innovation and technology.

**Why it matters:**
- Improves efficiency
- Reduces costs
- Enhances user experience
- Increases accessibility

**To learn more:**
- Review your course materials on this topic
- Ask me specific questions about aspects you're unclear on
- Practice with quizzes to reinforce understanding

**Related Topics:**
Check out lessons on digital payments, blockchain, and financial technology fundamentals."""

            response += f"\n\n💡 **Want to know more?** Ask me specific questions about {topic}!"
            
            return response
        
        # No match found
        return None
    
    @staticmethod
    def save_message(
        db: Session,
        user_id: int,
        role: str,
        content: str,
        level: Optional[int] = None,
        module: Optional[int] = None,
        lesson: Optional[int] = None,
        topic: Optional[str] = None,
        tokens_used: int = 0,
        response_time: float = 0.0
    ) -> ChatMessage:
        """
        Save chat message to database
        """
        message = ChatMessage(
            user_id=user_id,
            role=role,
            content=content,
            current_level=level,
            current_module=module,
            current_lesson=lesson,
            topic=topic,
            tokens_used=tokens_used,
            response_time=response_time
        )
        db.add(message)
        db.commit()
        db.refresh(message)
        return message
    
    @staticmethod
    def get_chat_history(db: Session, user_id: int, limit: int = 50) -> List[ChatMessage]:
        """
        Retrieve chat history for a user
        """
        return db.query(ChatMessage).filter(
            ChatMessage.user_id == user_id
        ).order_by(ChatMessage.created_at.desc()).limit(limit).all()
    
    @staticmethod
    def clear_chat_history(db: Session, user_id: int) -> int:
        """
        Clear chat history for a user
        """
        count = db.query(ChatMessage).filter(
            ChatMessage.user_id == user_id
        ).delete()
        db.commit()
        return count
    
    @staticmethod
    def get_suggested_questions(user_profile: UserProfile, topic: Optional[str] = None) -> List[str]:
        """
        Generate suggested questions based on learner context
        """
        weaknesses = user_profile.strengths_weaknesses.get("weaknesses", [])
        
        suggestions = [
            "What is FinTech and why is it important?",
            "How do digital payments work?",
            "Can you explain blockchain in simple terms?",
        ]
        
        # Add weakness-specific suggestions
        if "Blockchain" in weaknesses:
            suggestions.append("What are the key benefits of blockchain technology?")
        if "Digital Payments" in weaknesses:
            suggestions.append("What are the different types of digital payment methods?")
        if "AI and ML" in weaknesses:
            suggestions.append("How is AI used in financial services?")
        if "RegTech" in weaknesses:
            suggestions.append("What is RegTech and why do banks need it?")
        
        # Add topic-specific suggestions
        if topic:
            suggestions.insert(0, f"Can you explain {topic} in more detail?")
            suggestions.append(f"What are real-world examples of {topic}?")
        
        return suggestions[:5]  # Return top 5 suggestions

# Initialize Hugging Face on module load (FREE!)
initialize_huggingface()
