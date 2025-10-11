"""
Migration script to add preferred_topic column to user_profiles table
"""
from sqlalchemy import create_engine, text
from database import SQLALCHEMY_DATABASE_URL

def migrate():
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    
    with engine.connect() as conn:
        # Check if column exists
        try:
            result = conn.execute(text("SELECT preferred_topic FROM user_profiles LIMIT 1"))
            print("Column 'preferred_topic' already exists. No migration needed.")
        except Exception as e:
            # Column doesn't exist, add it
            print("Adding 'preferred_topic' column to user_profiles table...")
            try:
                conn.execute(text("ALTER TABLE user_profiles ADD COLUMN preferred_topic VARCHAR"))
                conn.commit()
                print("✓ Successfully added 'preferred_topic' column")
            except Exception as add_error:
                print(f"Error adding column: {add_error}")
                raise

if __name__ == "__main__":
    migrate()
