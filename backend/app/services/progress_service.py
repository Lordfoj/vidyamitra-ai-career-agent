from app.services.supabase_client import supabase


def update_training_progress(user_id, skill, percentage):

    # get current progress
    response = supabase.table("training_progress") \
        .select("*") \
        .eq("user_id", user_id) \
        .eq("skill", skill) \
        .execute()

    if response.data:

        current = response.data[0]["progress_percent"]

        new_progress = min(100, int((current + percentage) / 2))

        supabase.table("training_progress") \
            .update({
                "progress_percent": new_progress
            }) \
            .eq("user_id", user_id) \
            .eq("skill", skill) \
            .execute()

    else:

        supabase.table("training_progress").insert({
            "user_id": user_id,
            "skill": skill,
            "progress_percent": int(percentage)
        }).execute()

def get_user_progress(user_id):

    response = supabase.table("training_progress") \
        .select("*") \
        .eq("user_id", user_id) \
        .execute()

    return response.data