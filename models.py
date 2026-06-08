from pydantic import BaseModel

class Question(BaseModel):
    id: str
    title: str
    difficulty: str
    status: str
    last_submitted: str
    tags: list[str]