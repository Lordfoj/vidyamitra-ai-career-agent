from app.services.supabase_client import supabase


def save_resume_feedback(user_id, feedback_list):

    rows = []

    for feedback in feedback_list:
        rows.append({
            "user_id": user_id,
            "suggestion": feedback
        })

    if rows:
        supabase.table("resume_feedback").insert(rows).execute()