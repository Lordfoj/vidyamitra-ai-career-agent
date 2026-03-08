from app.services.supabase_client import supabase


def check_eligibility(user_id, role):

    # get user progress
    response = supabase.table("training_progress") \
        .select("*") \
        .eq("user_id", user_id) \
        .execute()

    skills = {item["skill"]: item["progress_percent"] for item in response.data}

    if role == "backend_developer":

        python_score = skills.get("Python", 0)
        dsa_score = skills.get("DSA", 0)

        if python_score >= 70 and dsa_score >= 60:
            return {
                "eligible": True,
                "message": "You are eligible for Backend Developer roles."
            }

        return {
            "eligible": False,
            "message": "Improve Python or DSA to become eligible."
        }

    return {
        "eligible": False,
        "message": "Role not configured yet."
    }