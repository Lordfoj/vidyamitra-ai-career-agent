from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import (
    auth,
    resume,
    evaluate,
    plan,
    quiz,
    interview,
    jobs,
    progress,
    youtube,
    skills,
    resume_score,
    progress_tracker,
    market_updates,
    pexels,
    agent
)

from app.routers.supabase_routes import router as supabase_router

app = FastAPI(title="Vidyamitra API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# core routes
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(resume.router, prefix="/resume", tags=["Resume"])
app.include_router(plan.router, prefix="/plan", tags=["Training Plan"])
app.include_router(evaluate.router, prefix="/evaluate", tags=["Skill Evaluation"])

# system routes
app.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
app.include_router(progress.router, prefix="/progress", tags=["Progress"])
app.include_router(quiz.router)
app.include_router(interview.router, prefix="/interview", tags=["Interview"])

# integrations
app.include_router(youtube.router, prefix="/learning", tags=["Learning Resources"])
app.include_router(pexels.router, prefix="/media", tags=["Visual Resources"])
app.include_router(market_updates.router, prefix="/market", tags=["Market Updates"])

# data routes
app.include_router(supabase_router, prefix="/db", tags=["Database"])
app.include_router(skills.router, prefix="/skills", tags=["Skills"])
app.include_router(resume_score.router, prefix="/resume-score", tags=["Resume Score"])
app.include_router(progress_tracker.router, prefix="/training-progress", tags=["Training Progress"])

# ai agent
app.include_router(agent.router, prefix="/agent", tags=["AI Agent"])

@app.get("/")
def root():
    return {"name": "Vidyamitra API", "status": "ok"}