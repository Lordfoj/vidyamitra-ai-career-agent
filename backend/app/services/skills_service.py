from app.services.supabase_client import supabase


def add_skill(data):
    response = supabase.table("skills").insert(data).execute()
    return response.data


def get_user_skills(user_id):
    response = supabase.table("skills").select("*").eq("user_id", user_id).execute()
    return response.data