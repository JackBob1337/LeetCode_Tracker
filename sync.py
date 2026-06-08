from leetcode import makeRequest, parse_questions
from db import save_questions

def sync():
    raw = makeRequest()
    questions = parse_questions(raw)
    save_questions(questions)