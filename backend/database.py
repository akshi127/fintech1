from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

# Database setup - using SQLite for development (no installation needed)
# For production, change to PostgreSQL in .env file
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./fintech_learning.db")

# SQLite needs check_same_thread=False for FastAPI
connect_args = {"check_same_thread": False} if SQLALCHEMY_DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# MongoDB setup
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
MONGODB_DB = os.getenv("MONGODB_DB", "fintech_learning")

mongodb_client = AsyncIOMotorClient(MONGODB_URL)
mongodb = mongodb_client[MONGODB_DB]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_mongodb():
    return mongodb
