from sqlalchemy.orm import declarative_base
from sqlalchemy import Integer, String, JSON, create_engine
from sqlalchemy.orm import Mapped, mapped_column, sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

Base = declarative_base()

class Questions(Base):
    __tablename__ = "questions"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    difficulty: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, nullable=False)
    last_submitted: Mapped[str] = mapped_column(String, nullable=False)
    tags: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)

DATA_BASE_URL = os.getenv('DATABASE_URL')
if not DATA_BASE_URL:
    raise ValueError("In .env must be DATA_BASE_URL")

engine = create_engine(DATA_BASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def save_questions(questions: list[dict]):
    db = SessionLocal()
    try:
        for q in questions:
            question = Questions(
                id=q['id'],
                title=q['title'],
                difficulty=q['difficulty'],
                status=q['status'],
                last_submitted=q['last_submitted'],
                tags=q['tags']
            )
            db.merge(question)
        db.commit()
    finally:
        db.close()