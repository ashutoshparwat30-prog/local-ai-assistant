from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# SQLITE DATABASE URL
SQLALCHEMY_DATABASE_URL = "sqlite:///./local_ai.db"


# CREATE DATABASE ENGINE
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# CREATE SESSION
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# BASE CLASS
Base = declarative_base()


# DATABASE CONNECTION
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
