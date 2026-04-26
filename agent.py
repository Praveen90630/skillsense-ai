from utils import *

class SkillAgent:
    def __init__(self, resume, jd):
        self.resume = resume
        self.jd = jd
        self.state = {
            "skills": [],
            "questions": [],
            "answers": {},
            "scores": {}
        }

    def extract(self):
        self.state["skills"] = extract_skills(self.jd)

    def plan_interview(self):
        self.state["questions"] = generate_questions(self.state["skills"])

    def evaluate(self, question, answer):
        score = evaluate_answer_llm(question, answer)
        self.state["answers"][question] = answer
        self.state["scores"][question] = score

    def finalize(self):
        gaps = find_gaps(self.state["scores"])
        plan = generate_learning_plan(gaps)

        return {
            "scores": self.state["scores"],
            "gaps": gaps,
            "learning_plan": plan
        }