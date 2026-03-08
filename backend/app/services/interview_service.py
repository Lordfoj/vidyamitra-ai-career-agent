from app.services.interview_bank import INTERVIEW_BANK


def get_interview_questions(role: str):

    role = role.lower()

    if role in INTERVIEW_BANK:
        return {
            "role": role,
            "questions": INTERVIEW_BANK[role]
        }

    return {
        "role": role,
        "questions": [
            "Tell me about yourself.",
            "Explain a challenging project you worked on.",
            "What technologies are you most comfortable with?"
        ]
    }