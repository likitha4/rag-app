from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException
from ask import answer_question


app=FastAPI()

class Question(BaseModel):
    question:str= Field(min_length=1, max_length=500)

class Answer(BaseModel):
    answer:str
    sources:list[str]
    best_distance:float
    refused:bool


@app.get("/health")
def get_health():
    return {"status":"ok"}

@app.post("/answers", response_model= Answer)
def give_answer(body:Question):
    if not body.question.strip():
        raise HTTPException(status_code=422, detail="Question cannot be blank")
    return answer_question(body.question)
