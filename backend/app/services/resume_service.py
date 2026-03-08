from app.services.supabase_client import supabase


KEY_SKILLS = [
    "Python",
    "Java",
    "Machine Learning",
    "Deep Learning",
    "SQL",
    "Docker",
    "AWS",
    "React",
    "JavaScript",
    "Linux",
    "TensorFlow",
    "PyTorch",
    "Data Analysis",
    "Statistics"
]


def add_resume_score(data):
    response = supabase.table("resume_scores").insert(data).execute()
    return response.data


def get_resume_scores(user_id):
    response = supabase.table("resume_scores").select("*").eq("user_id", user_id).execute()
    return response.data


def analyze_resume(text):

    score = 0
    feedback = []

    text_lower = text.lower()

    detected_skills = []

    for skill in KEY_SKILLS:

        if skill.lower() in text_lower:
            score += 5
            detected_skills.append(skill)

    # Check important sections
    if "project" not in text_lower:
        feedback.append("Add project section")

    if "internship" not in text_lower:
        feedback.append("Add internship experience")

    if len(detected_skills) < 3:
        feedback.append("Add more technical skills")

    return {
        "score": min(score, 100),
        "feedback": feedback,
        "detected_skills": detected_skills
    } 