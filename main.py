from fastapi import FastAPI
from pydantic import BaseModel
from agent import SkillAgent

app = FastAPI()

class InputData(BaseModel):
    resume: str
    jd: str

class AnswerData(BaseModel):
    answers: dict

agent_instance = None

@app.post("/start")
def start(data: InputData):
    global agent_instance
    agent_instance = SkillAgent(data.resume, data.jd)
    agent_instance.extract()
    agent_instance.plan_interview()
    return agent_instance.state["questions"]

@app.post("/evaluate")
def evaluate(data: AnswerData):
    global agent_instance

    for q, ans in data.answers.items():
        agent_instance.evaluate(q, ans)

    return agent_instance.finalize()