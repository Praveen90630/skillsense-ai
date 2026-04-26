import streamlit as st
import requests

st.title("SkillSense AI")

resume = st.text_area("Paste Resume")
jd = st.text_area("Paste Job Description")

if st.button("Start"):
    res = requests.post("http://localhost:8000/start", json={
        "resume": resume,
        "jd": jd
    })
    questions = res.json()

    answers = {}
    for q in questions:
        answers[q] = st.text_input(q)

    if st.button("Submit"):
        result = requests.post("http://localhost:8000/evaluate", json={
            "answers": answers
        })
        st.json(result.json())