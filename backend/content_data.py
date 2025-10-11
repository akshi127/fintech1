"""
Complete content structure for all 3 levels, 12 modules, and lessons
"""

LEVELS_STRUCTURE = {
    1: {
        "title": "Beginner: Foundations of FinTech",
        "description": "Understand the basics of finance, digital payments, and financial technology",
        "modules": {
            1: {
                "title": "Introduction to FinTech",
                "description": "Learn what FinTech is and how it's transforming finance",
                "topics": ["Introduction to FinTech"],
                "lessons": [
                    {
                        "title": "What is FinTech? (History and Evolution)",
                        "content": "FinTech, short for Financial Technology, represents the integration of technology into offerings by financial services companies to improve their use and delivery to consumers. It primarily works by unbundling offerings by such firms and creating new markets for them. The evolution began in the 1950s with credit cards, progressed through ATMs in the 1960s, online banking in the 1990s, and has now reached mobile payments, blockchain, and AI-driven financial services.",
                        "topic": "Introduction to FinTech",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Traditional Finance vs FinTech",
                        "content": "Traditional finance relies on physical branches, paper-based processes, and face-to-face interactions. FinTech disrupts this model by offering digital-first solutions, automated processes, 24/7 accessibility, and personalized services. Key differences include: speed (instant vs days), cost (low vs high fees), accessibility (global vs local), and innovation (rapid vs slow).",
                        "topic": "Introduction to FinTech",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Major FinTech Domains (Payments, Lending, WealthTech, etc.)",
                        "content": "FinTech encompasses multiple domains: 1) Payments (digital wallets, UPI, payment gateways), 2) Lending (P2P lending, digital loans), 3) WealthTech (robo-advisors, investment platforms), 4) InsurTech (digital insurance), 5) RegTech (compliance automation), 6) Blockchain (cryptocurrencies, smart contracts), 7) Banking (neobanks, digital banking).",
                        "topic": "Introduction to FinTech",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Benefits and Risks of FinTech",
                        "content": "Benefits: Financial inclusion, reduced costs, improved efficiency, better user experience, innovation, and accessibility. Risks: Cybersecurity threats, data privacy concerns, regulatory challenges, digital divide, fraud, and system failures. Understanding both aspects is crucial for responsible FinTech adoption.",
                        "topic": "Introduction to FinTech",
                        "difficulty": "easy"
                    },
                    {
                        "title": "FinTech Ecosystem Overview",
                        "content": "The FinTech ecosystem consists of: 1) Startups (innovators), 2) Traditional financial institutions (banks, insurers), 3) Technology providers (cloud, AI, blockchain), 4) Regulators (RBI, SEBI, central banks), 5) Customers (individuals, businesses), 6) Investors (VCs, PE firms), 7) Infrastructure providers (payment networks, data centers). These stakeholders collaborate and compete to drive financial innovation.",
                        "topic": "Introduction to FinTech",
                        "difficulty": "easy"
                    }
                ]
            },
            2: {
                "title": "Digital Payments and Wallets",
                "description": "Explore how digital payments are revolutionizing transactions",
                "topics": ["Digital Payments"],
                "lessons": [
                    {
                        "title": "Introduction to Digital Payments",
                        "content": "Digital payments enable electronic transfer of money without physical cash or checks. Types include: credit/debit cards, mobile wallets, UPI, NEFT/RTGS, QR codes, and contactless payments. The shift to digital payments is driven by convenience, security, speed, and the push for a cashless economy.",
                        "topic": "Digital Payments",
                        "difficulty": "easy"
                    },
                    {
                        "title": "UPI, Mobile Wallets, and Payment Gateways",
                        "content": "UPI (Unified Payments Interface) enables instant bank-to-bank transfers using mobile phones. Mobile wallets (Paytm, PhonePe, Google Pay) store money digitally for quick payments. Payment gateways (Razorpay, Stripe) facilitate online transactions for e-commerce. Each serves different use cases but all aim to make payments seamless.",
                        "topic": "Digital Payments",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Security in Digital Transactions",
                        "content": "Security measures include: encryption (protecting data in transit), tokenization (replacing card details with tokens), two-factor authentication (2FA), biometric verification, SSL certificates, PCI-DSS compliance, and fraud detection systems. Users should also practice safe habits like not sharing OTPs and using secure networks.",
                        "topic": "Digital Payments",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Case Studies: Paytm, Google Pay, Razorpay",
                        "content": "Paytm pioneered mobile wallets in India, expanding to payments bank and financial services. Google Pay leveraged UPI to gain massive adoption through simple interface and rewards. Razorpay focused on enabling businesses with payment gateway solutions, APIs, and financial products. Each demonstrates different FinTech strategies.",
                        "topic": "Digital Payments",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Future Trends in Digital Payments",
                        "content": "Emerging trends include: Central Bank Digital Currencies (CBDCs), cryptocurrency payments, biometric authentication, IoT-enabled payments, voice-activated transactions, blockchain-based settlements, and AI-powered fraud detection. The future promises even faster, more secure, and more inclusive payment systems.",
                        "topic": "Digital Payments",
                        "difficulty": "easy"
                    }
                ]
            },
            3: {
                "title": "Banking in the Digital Era",
                "description": "Understand how banking is being transformed by technology",
                "topics": ["Banking"],
                "lessons": [
                    {
                        "title": "What is Digital Banking?",
                        "content": "Digital banking is the digitization of all traditional banking activities and programs. It involves online and mobile platforms that allow customers to access banking services anytime, anywhere. Unlike traditional banking, digital banking eliminates the need for physical branches, offering services like account opening, transfers, loans, and investments entirely online.",
                        "topic": "Banking",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Core Banking vs Neo Banking",
                        "content": "Core banking systems are centralized systems used by traditional banks to manage accounts, transactions, and customer data across branches. Neo banks are digital-only banks with no physical branches, offering streamlined services through apps. Neo banks are more agile, customer-centric, and tech-driven, while core banking provides comprehensive services but with legacy systems.",
                        "topic": "Banking",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Internet and Mobile Banking",
                        "content": "Internet banking allows customers to perform transactions via web browsers, while mobile banking uses smartphone apps. Services include balance inquiry, fund transfers, bill payments, loan applications, and investment management. Mobile banking has higher adoption due to smartphone penetration and superior user experience.",
                        "topic": "Banking",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Open Banking & APIs",
                        "content": "Open banking allows third-party developers to access bank data (with customer consent) through APIs. This enables innovative services like account aggregation, personalized financial advice, and seamless payments. Open banking promotes competition, innovation, and better customer experiences while maintaining security through regulated API access.",
                        "topic": "Banking",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Customer Data & Privacy in Digital Banking",
                        "content": "Banks collect vast amounts of customer data for services and personalization. Privacy concerns include data breaches, unauthorized access, and misuse. Regulations like GDPR and data protection laws mandate secure storage, encryption, customer consent, and transparency. Banks must balance data utilization with privacy protection to maintain trust.",
                        "topic": "Banking",
                        "difficulty": "easy"
                    }
                ]
            },
            4: {
                "title": "Financial Literacy Essentials",
                "description": "Master the fundamentals of personal finance",
                "topics": ["Financial Literacy"],
                "lessons": [
                    {
                        "title": "Basics of Savings, Investments, and Credit",
                        "content": "Savings involve setting aside money for future needs in low-risk instruments. Investments aim to grow wealth through stocks, bonds, mutual funds, or real estate. Credit allows borrowing money to be repaid with interest. Understanding the interplay between these three is fundamental to financial health and wealth creation.",
                        "topic": "Financial Literacy",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Budgeting and Managing Personal Finance",
                        "content": "Budgeting involves tracking income and expenses to ensure financial stability. The 50/30/20 rule suggests: 50% for needs, 30% for wants, 20% for savings. Tools like expense trackers, budgeting apps, and spreadsheets help manage finances. Regular review and adjustment of budgets ensure financial goals are met.",
                        "topic": "Financial Literacy",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Interest Rates and Compound Interest",
                        "content": "Interest is the cost of borrowing or the reward for saving. Simple interest is calculated on principal only, while compound interest is calculated on principal plus accumulated interest. The power of compounding means money grows exponentially over time. Understanding interest rates is crucial for loans, investments, and savings decisions.",
                        "topic": "Financial Literacy",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Understanding Financial Statements",
                        "content": "Financial statements include: 1) Balance Sheet (assets, liabilities, equity), 2) Income Statement (revenue, expenses, profit), 3) Cash Flow Statement (cash inflows and outflows). These documents provide insights into financial health, performance, and sustainability of individuals or businesses.",
                        "topic": "Financial Literacy",
                        "difficulty": "easy"
                    },
                    {
                        "title": "Tools for Financial Management",
                        "content": "Modern tools include: budgeting apps (Mint, YNAB), investment platforms (Zerodha, Groww), expense trackers, robo-advisors, financial calculators, and personal finance software. These tools automate tracking, provide insights, and help make informed financial decisions. Choosing the right tools depends on individual needs and goals.",
                        "topic": "Financial Literacy",
                        "difficulty": "easy"
                    }
                ]
            }
        }
    },
    2: {
        "title": "Intermediate: Applied FinTech Concepts",
        "description": "Dive into financial products, lending, blockchain, and security",
        "modules": {
            1: {
                "title": "Digital Lending and Credit",
                "description": "Learn how technology is transforming lending",
                "topics": ["Digital Lending"],
                "lessons": [
                    {
                        "title": "How Digital Lending Works",
                        "content": "Digital lending uses technology to automate loan origination, underwriting, and disbursement. The process involves: online application, automated credit assessment using algorithms, instant approval, and digital disbursement. Benefits include faster processing, lower costs, better accessibility, and data-driven decisions.",
                        "topic": "Digital Lending",
                        "difficulty": "medium"
                    },
                    {
                        "title": "P2P Lending Platforms",
                        "content": "Peer-to-peer lending connects borrowers directly with lenders through online platforms, bypassing traditional banks. Platforms like LendingClub and Faircent facilitate this by assessing borrower creditworthiness, setting interest rates, and managing repayments. P2P lending offers higher returns for lenders and lower rates for borrowers.",
                        "topic": "Digital Lending",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Credit Scoring and Alternative Data",
                        "content": "Traditional credit scoring uses credit history, income, and debt. Alternative data includes mobile phone usage, utility payments, social media, e-commerce behavior, and rental payments. This enables lending to underserved populations without traditional credit history. AI and ML models analyze alternative data for more inclusive credit assessment.",
                        "topic": "Digital Lending",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Regulatory Landscape for Digital Lending",
                        "content": "Regulations govern interest rates, data privacy, fair lending practices, and consumer protection. In India, RBI regulates digital lending through guidelines on lending apps, data security, and transparency. Compliance with KYC, AML, and data protection laws is mandatory. Regulations balance innovation with consumer safety.",
                        "topic": "Digital Lending",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Case Study: LendingClub, IndiaStack",
                        "content": "LendingClub pioneered P2P lending in the US, later becoming a bank. IndiaStack (Aadhaar, UPI, eKYC) created digital infrastructure enabling instant, paperless lending in India. These case studies demonstrate how technology and infrastructure can democratize access to credit and transform lending ecosystems.",
                        "topic": "Digital Lending",
                        "difficulty": "medium"
                    }
                ]
            },
            2: {
                "title": "Blockchain and Cryptocurrencies",
                "description": "Explore decentralized finance and blockchain technology",
                "topics": ["Blockchain"],
                "lessons": [
                    {
                        "title": "What is Blockchain?",
                        "content": "Blockchain is a distributed ledger technology that records transactions across multiple computers in a way that makes them immutable and transparent. Each block contains transaction data, a timestamp, and a cryptographic hash of the previous block, creating a chain. Key features: decentralization, transparency, immutability, and security.",
                        "topic": "Blockchain",
                        "difficulty": "hard"
                    },
                    {
                        "title": "How Transactions Work in Blockchain",
                        "content": "Transaction process: 1) User initiates transaction, 2) Transaction broadcast to network, 3) Nodes validate using consensus mechanism (Proof of Work, Proof of Stake), 4) Validated transaction added to block, 5) Block added to chain, 6) Transaction complete. This process ensures security without central authority.",
                        "topic": "Blockchain",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Cryptocurrencies — Bitcoin, Ethereum, Stablecoins",
                        "content": "Bitcoin is the first cryptocurrency, designed as digital gold and store of value. Ethereum enables smart contracts and decentralized applications. Stablecoins (USDT, USDC) are pegged to fiat currencies for price stability. Each serves different purposes in the crypto ecosystem, from payments to programmable finance.",
                        "topic": "Blockchain",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Smart Contracts and DeFi (Decentralized Finance)",
                        "content": "Smart contracts are self-executing contracts with terms written in code. DeFi uses smart contracts to recreate financial services (lending, trading, insurance) without intermediaries. Benefits include accessibility, transparency, and composability. Risks include smart contract bugs, regulatory uncertainty, and volatility.",
                        "topic": "Blockchain",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Risks, Regulations, and the Future of Blockchain",
                        "content": "Risks: volatility, security vulnerabilities, scalability issues, energy consumption, and fraud. Regulations vary globally, from bans to embrace. Future trends: CBDCs, enterprise blockchain, NFTs, Web3, and integration with traditional finance. Blockchain's potential extends beyond finance to supply chain, healthcare, and governance.",
                        "topic": "Blockchain",
                        "difficulty": "hard"
                    }
                ]
            },
            3: {
                "title": "RegTech and Compliance",
                "description": "Understand regulatory technology and compliance automation",
                "topics": ["RegTech"],
                "lessons": [
                    {
                        "title": "What is RegTech?",
                        "content": "RegTech (Regulatory Technology) uses technology to help financial institutions comply with regulations efficiently. It automates compliance processes, reduces costs, improves accuracy, and enables real-time monitoring. RegTech solutions address KYC, AML, fraud detection, risk management, and regulatory reporting.",
                        "topic": "RegTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "KYC (Know Your Customer) & AML (Anti-Money Laundering)",
                        "content": "KYC verifies customer identity to prevent fraud and ensure legitimacy. AML detects and prevents money laundering activities. RegTech automates these through: digital identity verification, biometric authentication, AI-powered transaction monitoring, and pattern recognition. This improves efficiency while maintaining compliance.",
                        "topic": "RegTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Regulatory Frameworks (RBI, SEBI, GDPR, etc.)",
                        "content": "Key frameworks: RBI regulates banking and payments in India, SEBI oversees securities markets, GDPR protects data privacy in EU, PCI-DSS secures payment card data. Each framework has specific requirements for data protection, reporting, consumer protection, and operational standards. Compliance is mandatory and enforced through penalties.",
                        "topic": "RegTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Role of AI in Compliance Automation",
                        "content": "AI enhances compliance through: automated document processing (NLP), anomaly detection in transactions (ML), predictive risk assessment, real-time monitoring, and intelligent reporting. AI reduces manual effort, improves accuracy, and enables proactive compliance. However, it requires quality data and human oversight.",
                        "topic": "RegTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Global FinTech Regulations",
                        "content": "Regulations vary by region: US has state-level and federal regulations, EU emphasizes data protection and consumer rights, Asia focuses on innovation with regulatory sandboxes, India balances growth with consumer protection. Global coordination is increasing through organizations like FSB and FATF to address cross-border challenges.",
                        "topic": "RegTech",
                        "difficulty": "medium"
                    }
                ]
            },
            4: {
                "title": "Cybersecurity in FinTech",
                "description": "Learn to protect financial systems from cyber threats",
                "topics": ["Cybersecurity"],
                "lessons": [
                    {
                        "title": "Types of Cyber Threats",
                        "content": "Common threats include: phishing (fraudulent emails), malware (viruses, ransomware), DDoS attacks (overwhelming systems), SQL injection (database attacks), man-in-the-middle attacks (intercepting communications), and social engineering. FinTech companies are prime targets due to valuable financial data.",
                        "topic": "Cybersecurity",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Encryption, Authentication, and Data Protection",
                        "content": "Encryption converts data into unreadable format using algorithms (AES, RSA). Authentication verifies user identity through passwords, biometrics, or tokens. Data protection involves secure storage, access controls, data masking, and regular backups. Multi-layered security (defense in depth) is essential for FinTech.",
                        "topic": "Cybersecurity",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Fraud Detection Systems",
                        "content": "Fraud detection uses ML to identify suspicious patterns: unusual transaction amounts, locations, frequencies, or behaviors. Systems employ rule-based engines, anomaly detection, network analysis, and behavioral biometrics. Real-time monitoring and automated alerts enable quick response to potential fraud.",
                        "topic": "Cybersecurity",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Real-world Security Breaches in FinTech",
                        "content": "Notable breaches: Equifax (2017, 147M records), Capital One (2019, 100M customers), PayPal phishing attacks. Causes include unpatched vulnerabilities, weak access controls, insider threats, and social engineering. Lessons: importance of security audits, employee training, incident response plans, and regulatory compliance.",
                        "topic": "Cybersecurity",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Building a Secure FinTech App",
                        "content": "Security best practices: secure coding, regular security audits, penetration testing, encryption at rest and in transit, strong authentication, least privilege access, security monitoring, incident response plan, compliance with standards (ISO 27001, PCI-DSS), and security awareness training. Security must be built-in, not bolted-on.",
                        "topic": "Cybersecurity",
                        "difficulty": "hard"
                    }
                ]
            }
        }
    },
    3: {
        "title": "Advanced: Innovation and Intelligence in FinTech",
        "description": "Explore AI, ML, Big Data, and future innovations driving FinTech",
        "modules": {
            1: {
                "title": "AI and Machine Learning in FinTech",
                "description": "Discover how AI is revolutionizing financial services",
                "topics": ["AI and ML"],
                "lessons": [
                    {
                        "title": "AI Applications in Finance",
                        "content": "AI applications include: algorithmic trading, credit scoring, fraud detection, customer service chatbots, personalized recommendations, risk management, portfolio optimization, and regulatory compliance. AI processes vast data, identifies patterns, and makes predictions faster and more accurately than humans.",
                        "topic": "AI and ML",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Credit Risk Modeling",
                        "content": "ML models predict default probability using features like credit history, income, employment, and alternative data. Techniques include logistic regression, decision trees, random forests, gradient boosting, and neural networks. Models are trained on historical data, validated, and continuously updated. AI enables more accurate, fair, and inclusive credit decisions.",
                        "topic": "AI and ML",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Fraud Detection using ML",
                        "content": "ML detects fraud through supervised learning (labeled fraud cases), unsupervised learning (anomaly detection), and semi-supervised approaches. Features include transaction patterns, device fingerprints, location, and behavioral biometrics. Real-time scoring and adaptive models improve detection while reducing false positives.",
                        "topic": "AI and ML",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Chatbots and Personalized Finance",
                        "content": "AI chatbots provide 24/7 customer support, answer queries, and assist with transactions using NLP. Personalization engines analyze user behavior to recommend products, optimize pricing, and tailor experiences. These technologies improve customer satisfaction, reduce costs, and increase engagement.",
                        "topic": "AI and ML",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Ethical AI and Bias in Financial Systems",
                        "content": "AI can perpetuate biases from training data, leading to unfair outcomes. Ethical concerns include discrimination, lack of transparency, privacy violations, and accountability. Solutions: diverse training data, bias detection and mitigation, explainable AI, fairness metrics, human oversight, and ethical guidelines. Responsible AI is crucial for trust and equity.",
                        "topic": "AI and ML",
                        "difficulty": "hard"
                    }
                ]
            },
            2: {
                "title": "Big Data and Analytics",
                "description": "Harness the power of data in financial decision-making",
                "topics": ["Big Data"],
                "lessons": [
                    {
                        "title": "Importance of Data in FinTech",
                        "content": "Data is the foundation of modern FinTech, enabling personalization, risk assessment, fraud detection, and strategic decisions. Sources include transactions, customer interactions, market data, social media, and IoT devices. Data-driven companies gain competitive advantages through better insights and faster innovation.",
                        "topic": "Big Data",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Data Collection, Storage, and Processing",
                        "content": "Collection methods: APIs, web scraping, sensors, user inputs. Storage: data warehouses (structured), data lakes (unstructured), cloud platforms. Processing: batch processing (Hadoop), stream processing (Kafka, Spark), ETL pipelines. Proper data architecture ensures scalability, reliability, and performance.",
                        "topic": "Big Data",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Predictive Analytics in Finance",
                        "content": "Predictive analytics forecasts future outcomes using historical data and statistical models. Applications: stock price prediction, customer churn, loan defaults, market trends. Techniques: regression, time series analysis, ML algorithms. Accuracy depends on data quality, feature engineering, and model selection.",
                        "topic": "Big Data",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Visualization and Dashboards for Decision Making",
                        "content": "Data visualization transforms complex data into understandable charts, graphs, and dashboards. Tools: Tableau, Power BI, D3.js. Effective visualizations highlight trends, patterns, and anomalies, enabling quick, informed decisions. Dashboards provide real-time monitoring of KPIs, performance metrics, and business health.",
                        "topic": "Big Data",
                        "difficulty": "hard"
                    },
                    {
                        "title": "Case Study: How FinTechs Use Data to Drive Growth",
                        "content": "Examples: PayPal uses data for fraud detection and personalization, Robinhood analyzes user behavior for product improvements, Ant Financial leverages data for credit scoring and risk management. Data-driven strategies enable customer acquisition, retention, product innovation, and operational efficiency.",
                        "topic": "Big Data",
                        "difficulty": "hard"
                    }
                ]
            },
            3: {
                "title": "InsurTech and WealthTech",
                "description": "Explore technology's impact on insurance and wealth management",
                "topics": ["InsurTech", "WealthTech"],
                "lessons": [
                    {
                        "title": "What is InsurTech?",
                        "content": "InsurTech applies technology to insurance, making it more accessible, affordable, and efficient. Innovations include: on-demand insurance, usage-based pricing, AI-powered underwriting, automated claims processing, and digital distribution. InsurTech improves customer experience and operational efficiency.",
                        "topic": "InsurTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "AI in Insurance — Claims, Risk, and Underwriting",
                        "content": "AI automates claims processing through image recognition and NLP, assesses risk using predictive models, and streamlines underwriting with automated decision-making. Benefits: faster processing, reduced costs, improved accuracy, and fraud detection. AI enables personalized pricing and proactive risk management.",
                        "topic": "InsurTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Robo-Advisors and Automated Investing",
                        "content": "Robo-advisors provide automated investment advice using algorithms. They assess risk tolerance, create diversified portfolios, rebalance automatically, and optimize for taxes. Examples: Betterment, Wealthfront. Benefits: low fees, accessibility, consistency. Limitations: lack of human judgment for complex situations.",
                        "topic": "WealthTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Wealth Management Platforms",
                        "content": "Digital wealth platforms offer comprehensive financial planning, investment management, and advisory services. Features: goal-based planning, portfolio tracking, tax optimization, retirement planning. Platforms democratize wealth management, making it accessible beyond high-net-worth individuals. Hybrid models combine technology with human advisors.",
                        "topic": "WealthTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Future of Insurance and WealthTech",
                        "content": "Trends: parametric insurance (automatic payouts), embedded insurance (integrated into purchases), blockchain for claims, AI-driven personalization, ESG investing, fractional ownership, and social trading. Technology will continue to democratize access, reduce costs, and improve outcomes in insurance and wealth management.",
                        "topic": "InsurTech",
                        "difficulty": "medium"
                    }
                ]
            },
            4: {
                "title": "Future of FinTech and Global Trends",
                "description": "Look ahead to emerging innovations in financial technology",
                "topics": ["Future of FinTech"],
                "lessons": [
                    {
                        "title": "Embedded Finance and Banking-as-a-Service",
                        "content": "Embedded finance integrates financial services into non-financial platforms (e.g., Uber offering insurance, Shopify providing loans). Banking-as-a-Service (BaaS) allows non-banks to offer banking products via APIs. This trend blurs industry boundaries and creates seamless customer experiences.",
                        "topic": "Future of FinTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Metaverse Banking & Digital Identity",
                        "content": "Metaverse banking involves virtual branches, digital assets, and financial services in virtual worlds. Digital identity solutions (biometrics, blockchain-based IDs) enable secure, portable identity verification. These innovations promise new customer engagement models and enhanced security.",
                        "topic": "Future of FinTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "Sustainability and Green FinTech",
                        "content": "Green FinTech promotes environmental sustainability through: green bonds, carbon credit trading, ESG investing platforms, sustainable lending, and climate risk assessment. Technology enables transparency, measurement, and incentivization of sustainable financial behaviors. Growing investor and regulatory focus drives this trend.",
                        "topic": "Future of FinTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "FinTech Startups and Investment Trends",
                        "content": "Investment in FinTech continues to grow, focusing on: embedded finance, crypto/blockchain, AI/ML, RegTech, and financial inclusion. Successful startups demonstrate: clear value proposition, scalability, regulatory compliance, and strong unit economics. Trends: consolidation, partnerships with incumbents, and geographic expansion.",
                        "topic": "Future of FinTech",
                        "difficulty": "medium"
                    },
                    {
                        "title": "The Future Workforce in FinTech",
                        "content": "Future skills needed: data science, AI/ML, cybersecurity, blockchain, UX design, and regulatory knowledge. Roles evolving: from manual to automated, from generalist to specialist. Continuous learning is essential. FinTech offers diverse career opportunities at intersection of finance, technology, and innovation.",
                        "topic": "Future of FinTech",
                        "difficulty": "medium"
                    }
                ]
            }
        }
    }
}


def get_all_topics():
    """Extract all unique topics from the content structure"""
    topics = set()
    for level_data in LEVELS_STRUCTURE.values():
        for module_data in level_data["modules"].values():
            topics.update(module_data["topics"])
    return list(topics)
