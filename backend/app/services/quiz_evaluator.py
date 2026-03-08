from app.services.supabase_client import supabase
from app.services.youtube_service import fetch_learning_videos


def evaluate_quiz(user_id, quiz_id, user_answers):

    response = supabase.table("quiz_questions") \
        .select("*") \
        .eq("quiz_id", quiz_id) \
        .execute()

    stored_questions = response.data

    correct = 0
    total = len(stored_questions)

    weak_topics = []

    for i in range(total):

        question = stored_questions[i]

        correct_answer = question["correct_answer"]
        topic = question.get("topic", "Python")

        if i < len(user_answers) and user_answers[i] == correct_answer:
            correct += 1
        else:
            weak_topics.append(topic)

    weak_topics = list(set(weak_topics))

    percentage = (correct / total) * 100 if total else 0

    # Step 2: Recommendation
    if weak_topics:
        recommendation = f"Review these topics: {', '.join(weak_topics)}"
    else:
        recommendation = "Great job! No weak topics detected."

    # Step 3 & 4: Fetch learning videos
    learning_resources = {}

    for topic in weak_topics:
        learning_resources[topic] = fetch_learning_videos(topic)

    return {
        "score": correct,
        "total": total,
        "percentage": percentage,
        "weak_topics": weak_topics,
        "recommendation": recommendation,
        "learning_resources": learning_resources
    }