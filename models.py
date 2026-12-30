from sqlalchemy import Column, Integer, String, Text
from database import Base


# NOTES TABLE
class Note(Base):
    __tablename__ = "notes"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String(100),
        nullable=False
    )

    content = Column(
        Text,
        nullable=True
    )


# AI HISTORY TABLE
class AIHistory(Base):
    __tablename__ = "ai_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    question = Column(
        Text,
        nullable=False
    )

    answer = Column(
        Text,
        nullable=False
    )
