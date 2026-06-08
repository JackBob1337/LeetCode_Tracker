from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models import Question
from db import get_db, Questions
from sync import sync

router = APIRouter(prefix="/questions")

@router.get("/", response_model=list[Question])
def questions(db: Session = Depends(get_db)):
    questions = db.query(Questions).all()
    
    return questions

@router.post("/sync")
def sync_router():
    sync()

    return {"message": "synced"}

@router.get("/stats")
def stats(db: Session = Depends(get_db)):
    payload = {}

    payload["total"] = db.query(Questions).count()
    payload["solved"] = db.query(Questions).filter(Questions.status == 'SOLVED').count()
    payload["attempted"] = db.query(Questions).filter(Questions.status == 'ATTEMPTED').count()
    payload['easy'] = db.query(Questions).filter(Questions.difficulty == 'EASY').count()
    payload['medium'] = db.query(Questions).filter(Questions.difficulty == 'MEDIUM').count()
    payload['hard'] = db.query(Questions).filter(Questions.difficulty == 'HARD').count()

    return payload


