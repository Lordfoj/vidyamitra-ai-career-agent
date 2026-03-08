from fastapi import APIRouter, UploadFile, File
import pdfplumber
import uuid
import io

from app.services.resume_service import analyze_resume
from app.services.supabase_client import supabase

router = APIRouter()


@router.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    text = ""

    contents = await file.read()

    with pdfplumber.open(io.BytesIO(contents)) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    if text.strip() == "":
        return {"error": "Could not extract text from resume"}

    result = analyze_resume(text)

    user_id = str(uuid.uuid4())

    # create user
    supabase.table("users").insert({
        "id": user_id
    }).execute()

    # save detected skills
    for skill in result.get("detected_skills", []):
        supabase.table("skills").insert({
            "user_id": user_id,
            "skill_name": skill,
            "level": 50
        }).execute()

    # ⭐ SAVE RESUME SCORE (THIS WAS MISSING)
    supabase.table("resume_scores").insert({
        "user_id": user_id,
        "score": result["score"]
    }).execute()

    return {
        "user_id": user_id,
        "analysis": result
    }