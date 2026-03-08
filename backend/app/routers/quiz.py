from fastapi import APIRouter
from pydantic import BaseModel

from app.services.supabase_client import supabase
from app.services.question_bank.loader import get_questions_for_skills
from app.services.progress_service import update_training_progress
from app.services.quiz_service import create_quiz_session, save_quiz_result
from app.services.quiz_evaluator import evaluate_quiz

from app.services.skills_service import get_user_skills
from app.agents.career_agent import detect_skill_gap

router = APIRouter()


# -------------------------
# REQUEST MODELS
# -------------------------

class QuizRequest(BaseModel):
    user_id: str


class QuizSubmitRequest(BaseModel):
    user_id: str
    quiz_id: str
    answers: list[str]


# -------------------------
# GENERATE QUIZ
# -------------------------

@router.post("/quiz/generate")
def create_quiz(data: QuizRequest):

    user_id = data.user_id

    # get selected role
    role_res = supabase.table("users") \
        .select("selected_role") \
        .eq("id", user_id) \
        .execute()

    role = role_res.data[0]["selected_role"]

    # get user skills
    user_skills = get_user_skills(user_id)

    # detect missing skills
    missing_skills = detect_skill_gap(user_skills, role)

    # fallback if no gaps
    if not missing_skills:
        missing_skills = ["General"]

    # load questions
    questions = get_questions_for_skills(missing_skills, 5)

    if not questions:
        return {
            "quiz_id": None,
            "questions": []
        }

    # create quiz session
    quiz_id = create_quiz_session(user_id, missing_skills[0])

    clean_questions = []

    for q in questions:

        question_text = q.get("question") or q.get("text")
        options = q.get("options") or q.get("choices")
        correct = q.get("correct_answer") or q.get("answer")
        topic = q.get("topic") or "general"

        supabase.table("quiz_questions").insert({
            "quiz_id": quiz_id,
            "question": question_text,
            "options": options,
            "correct_answer": correct,
            "topic": topic
        }).execute()

        clean_questions.append({
            "question": question_text,
            "options": options
        })

    return {
        "quiz_id": quiz_id,
        "questions": clean_questions
    }


# -------------------------
# SUBMIT QUIZ
# -------------------------

@router.post("/quiz/submit")
def submit_quiz(data: QuizSubmitRequest):

    result = evaluate_quiz(
        data.user_id,
        data.quiz_id,
        data.answers
    )

    skill = "General"

    update_training_progress(
        data.user_id,
        skill,
        result["percentage"]
    )

    save_quiz_result(
        data.user_id,
        data.quiz_id,
        result["score"],
        result["total"]
    )

    return result