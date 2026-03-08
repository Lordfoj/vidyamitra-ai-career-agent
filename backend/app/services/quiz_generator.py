import os
import requests
import random
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_API_TOKEN")
MODEL = os.getenv("HF_MODEL")

API_URL = f"https://api-inference.huggingface.co/models/{MODEL}"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}


def generate_quiz(topic, num_questions=5):

    prompt = f"""
Generate {num_questions} quiz questions for computer science students.

Topic: {topic}

Rules:
- Each question must be clear.
- Only output the questions.
- One question per line.
"""

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 200,
            "temperature": 0.7
        },
        "options": {
            "wait_for_model": True
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        raise Exception(f"HuggingFace API Error: {response.text}")

    result = response.json()

    if isinstance(result, list):
        text = result[0].get("generated_text", "")
    elif isinstance(result, dict) and "generated_text" in result:
        text = result["generated_text"]
    else:
        raise Exception("Unexpected HuggingFace response")

    lines = text.split("\n")

    questions = []

    for q in lines:

        q = q.strip()

        if not q:
            continue

        # remove numbering like "1. "
        if q[0].isdigit():
            q = q.split(".", 1)[-1].strip()

        options = ["Python", "Java", "C++", "JavaScript"]
        random.shuffle(options)

        questions.append({
            "question": q,
            "options": options,
            "correct_answer": "Python",
            "topic": topic
        })

        if len(questions) >= num_questions:
            break

    return questions