from app.services.supabase_client import supabase


def save_career_report(data):

    response = supabase.table("career_reports").insert(data).execute()

    return response.data