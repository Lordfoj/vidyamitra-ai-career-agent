from fastapi import APIRouter
from pydantic import BaseModel
from app.agents.career_agent import run_career_agent
from app.services.eligibility_service import check_eligibility
from app.services.supabase_client import supabase   # <-- ADD THIS

router = APIRouter()


class AgentRequest(BaseModel):
    user_id: str
    resume_text: str
    target_role: str


@router.post("/career-agent")
def career_agent(data: AgentRequest):
    return run_career_agent(
        data.resume_text,
        data.user_id,
        data.target_role
    )


@router.get("/eligibility/{user_id}/{role}")
def eligibility(user_id: str, role: str):

    # Save selected role
    supabase.table("users").update({
        "selected_role": role
    }).eq("id", user_id).execute()

    return {
        "user_id": user_id,
        "selected_role": role
    }