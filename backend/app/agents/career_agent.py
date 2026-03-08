from app.services.resume_service import analyze_resume
from app.services.skills_service import get_user_skills
from app.services.progress_service import get_user_progress
from app.services.career_service import save_career_report
from app.services.resume_feedback_service import save_resume_feedback


ROLE_SKILLS = {

    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "Neural Networks"
    ],

    "Data Scientist": [
        "Python",
        "Statistics",
        "Data Analysis",
        "Machine Learning",
        "Pandas",
        "NumPy"
    ],

    "Backend Developer": [
        "Python",
        "Java",
        "SQL",
        "REST APIs",
        "Docker",
        "Databases"
    ],

    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "UI Design"
    ],

    "DevOps Engineer": [
        "Linux",
        "Docker",
        "Kubernetes",
        "CI/CD",
        "Cloud Computing"
    ],

    "Cloud Engineer": [
        "AWS",
        "Azure",
        "Docker",
        "Kubernetes",
        "Networking"
    ],

    "Cybersecurity Analyst": [
        "Networking",
        "Security",
        "Penetration Testing",
        "Cryptography",
        "Linux"
    ],

    "Network Engineer": [
        "Networking",
        "Routing",
        "Switching",
        "Firewalls",
        "Security"
    ]
}


def detect_skill_gap(user_skills, target_role):

    required_skills = ROLE_SKILLS.get(target_role, [])

    missing_skills = []

    # normalize user skills
    user_skill_names = [s["skill_name"].lower() for s in user_skills]

    # compare with required role skills
    for skill in required_skills:
        if skill.lower() not in user_skill_names:
            missing_skills.append(skill)

    return missing_skills


def generate_learning_plan(missing_skills):

    learning_plan = []

    step = 1

    for skill in missing_skills:

        if skill == "Python":
            learning_plan.append({
                "step": step,
                "skill": "Python",
                "goal": "Learn Python for backend and data tasks",
                "resource": "Python Programming Fundamentals",
                "type": "course"
            })

        elif skill == "Machine Learning":
            learning_plan.append({
                "step": step,
                "skill": "Machine Learning",
                "goal": "Understand ML algorithms and model training",
                "resource": "Machine Learning Fundamentals",
                "type": "course"
            })

        elif skill == "REST APIs":
            learning_plan.append({
                "step": step,
                "skill": "REST APIs",
                "goal": "Build and consume REST APIs",
                "resource": "FastAPI / REST API Development",
                "type": "course"
            })

        elif skill == "Databases":
            learning_plan.append({
                "step": step,
                "skill": "Databases",
                "goal": "Understand relational databases and queries",
                "resource": "SQL and Database Design",
                "type": "course"
            })

        else:
            learning_plan.append({
                "step": step,
                "skill": skill,
                "goal": f"Develop practical knowledge in {skill}",
                "resource": f"Learn {skill}",
                "type": "course"
            })

        step += 1

    return learning_plan


def run_career_agent(resume_text, user_id, target_role):

    resume_result = analyze_resume(resume_text)

    # Skills from database
    skills = get_user_skills(user_id)

    # Skills extracted from resume
    resume_skills = resume_result["detected_skills"]

    # Merge both sources
    combined_skills = skills + [{"skill_name": s} for s in resume_skills]

    # Detect skill gaps
    missing_skills = detect_skill_gap(combined_skills, target_role)

    # Get training progress
    progress = get_user_progress(user_id)

    # Generate learning roadmap
    learning_plan = generate_learning_plan(missing_skills)

    # Save report
    report_data = {
        "user_id": user_id,
        "resume_score": resume_result["score"],
        "missing_skills": missing_skills,
        "learning_plan": learning_plan
    }

    save_career_report(report_data)

    # Save feedback suggestions
    save_resume_feedback(user_id, resume_result["feedback"])

    return {
        "resume_analysis": resume_result,
        "skills": skills,
        "progress": progress,
        "missing_skills": missing_skills,
        "learning_plan": learning_plan
    }