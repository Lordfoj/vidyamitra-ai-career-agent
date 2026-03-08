def build_resume(data):

    summary = f"{data['name']} is a computer science student skilled in {', '.join(data['skills'])}."

    return {
        "name": data["name"],
        "email": data["email"],
        "summary": summary,
        "skills": data["skills"],
        "projects": data["projects"],
        "education": data["education"]
    }