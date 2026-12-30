from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse



import requests

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, get_db


# Create database tables
models.Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Local AI CRUD API",
    description="Notes CRUD API with Llama 3.2 AI integration",
    version="1.0.0"
)


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:0.5b"
# HOME ROUTE
@app.get("/")
def home():
    return {
        "message": "Local AI CRUD API is running successfully"
    }


# CREATE NOTE
@app.post("/notes/", response_model=schemas.NoteResponse)
def create_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    new_note = models.Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


# GET ALL NOTES
@app.get("/notes/")
def get_notes(db: Session = Depends(get_db)):
    return db.query(models.Note).all()


# GET SINGLE NOTE
@app.get("/notes/{note_id}", response_model=schemas.NoteResponse)
def get_note(
    note_id: int,
    db: Session = Depends(get_db)
):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


# UPDATE NOTE
@app.put("/notes/{note_id}", response_model=schemas.NoteResponse)
def update_note(
    note_id: int,
    updated_note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    note.title = updated_note.title
    note.content = updated_note.content

    db.commit()
    db.refresh(note)

    return note


# DELETE NOTE
@app.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db)
):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(note)
    db.commit()

    return {
        "message": "Note deleted successfully"
    }


# AI QUESTION ANSWER
@app.post("/ai/ask", response_model=schemas.AIResponse)
def ask_ai(
    data: schemas.AIAsk,
    db: Session = Depends(get_db)
):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": data.question,
                "stream": False
            },
            timeout=(10, 180)
        )

        response.raise_for_status()

        result = response.json()
        answer = result.get("response")

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="Ollama returned an empty response"
            )

        history = models.AIHistory(
            question=data.question,
            answer=answer
        )

        db.add(history)
        db.commit()

        return {
            "question": data.question,
            "answer": answer
        }

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="Ollama response timed out"
        )

    except requests.exceptions.ConnectionError as e:
        raise HTTPException(
            status_code=503,
            detail=f"Cannot connect to Ollama: {str(e)}"
        )

    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=502,
            detail=f"Ollama request failed: {str(e)}"
        ) 
# AI HISTORY
@app.get("/history/")
def get_history(db: Session = Depends(get_db)):
    return db.query(models.AIHistory).order_by(
        models.AIHistory.id.desc()
    ).all()

@app.get("/chat")
def chatbot_home():
    return FileResponse("static/index.html")
