from app.services.supabase_client import supabase


def create_quiz_session(user_id, skill):

    response = supabase.table("quizzes").insert({
        "user_id": user_id,
        "skill": skill
    }).execute()

    return response.data[0]["id"]


def save_quiz_questions(quiz_id, questions):

    for q in questions:

        print("Saving question:", q["q"])

        supabase.table("quiz_questions").insert({
            "quiz_id": quiz_id,
            "question": q["q"],
            "options": q["options"],
            "correct_answer": q["a"]
        }).execute()


def save_quiz_result(user_id, quiz_id, score, total):

    supabase.table("quiz_results").insert({
        "user_id": user_id,
        "quiz_id": quiz_id,
        "score": score,
        "total_questions": total
    }).execute()