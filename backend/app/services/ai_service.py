import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

def analyze_resume(resume_text: str):

    prompt = f"""
    Analyze the following resume and provide:

    1. Key skills
    2. Strengths
    3. Weaknesses
    4. Suggestions for improvement

    Resume:
    {resume_text}
    """

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return {
        "analysis": response.choices[0].message.content
    }