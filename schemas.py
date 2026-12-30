from pydantic import BaseModel, ConfigDict
from typing import Optional


# CREATE NOTE SCHEMA
class NoteCreate(BaseModel):
    title: str
    content: Optional[str] = None


# NOTE RESPONSE SCHEMA
class NoteResponse(BaseModel):
    id: int
    title: str
    content: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


# AI QUESTION SCHEMA
class AIAsk(BaseModel):
    question: str


# AI ANSWER RESPONSE SCHEMA
class AIResponse(BaseModel):
    question: str
    answer: str
