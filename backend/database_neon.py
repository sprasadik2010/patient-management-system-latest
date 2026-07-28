from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .app.models.models import Base
import os

APP_DATA_DIR = os.path.join(
    os.environ["LOCALAPPDATA"],
    "PMSLite"
)

# Neon PostgreSQL connection string
DATABASE_URL = "postgresql://neondb_owner:npg_Dvx2gmqK6REl@ep-super-recipe-axpo2ekp-pooler.c-4.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

os.makedirs(APP_DATA_DIR, exist_ok=True)

# Create engine for PostgreSQL
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Set to False in production
    pool_size=5,  # Optional: connection pooling
    max_overflow=10  # Optional: max connections beyond pool_size
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_tables():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()