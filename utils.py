import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    model="HuggingFaceH4/zephyr-7b-beta",
    token=os.getenv("HF_TOKEN")
)

def call_llm(prompt):
    return client.text_generation(
        prompt,
        max_new_tokens=300,
        temperature=0.7
    ).strip()

def extract_skills(jd):
    prompt = f"Extract skills from: {jd}"
    return call_llm(prompt).split(",")

def generate_questions(skills):
    return [f"Explain your experience in {s}" for s in skills]

def evaluate_answer_llm(q, a):
    return call_llm(f"Evaluate answer: {a} for question: {q}")

def find_gaps(scores):
    return [k for k,v in scores.items() if "Beginner" in v]

def generate_learning_plan(gaps):
    return {g: f"Learn {g} with resources in 2 weeks" for g in gaps}