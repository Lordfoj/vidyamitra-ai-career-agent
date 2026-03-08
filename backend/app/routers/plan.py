from fastapi import APIRouter
from app.services.supabase_client import supabase
from app.agents.career_agent import detect_skill_gap, generate_learning_plan, ROLE_SKILLS

router = APIRouter()


@router.get("/{user_id}")
def get_learning_plan(user_id: str):

    # get user skills
    skills_res = (
        supabase.table("skills")
        .select("skill_name")
        .eq("user_id", user_id)
        .execute()
    )

    user_skills = skills_res.data if skills_res.data else []

    # get selected role
    role_res = (
        supabase.table("users")
        .select("selected_role")
        .eq("id", user_id)
        .execute()
    )

    if not role_res.data:
        return {"learning_plan": []}

    role = role_res.data[0]["selected_role"]

    # detect missing skills
    missing_skills = detect_skill_gap(user_skills, role)

    # generate plan
    learning_plan = generate_learning_plan(missing_skills)

    return {
        "role": role,
        "user_skills": user_skills,
        "missing_skills": missing_skills,
        "learning_plan": learning_plan
    }