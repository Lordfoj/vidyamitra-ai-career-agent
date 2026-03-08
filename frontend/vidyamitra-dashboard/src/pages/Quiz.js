import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

function Quiz() {

  const navigate = useNavigate();

  const [questions, setQuestions] = useState([]);
  const [quizId, setQuizId] = useState(null);
  const [answers, setAnswers] = useState({});
  const [current, setCurrent] = useState(0);

  const userId = localStorage.getItem("userId");

  const generateQuiz = async () => {

    try {

      const res = await api.post("/quiz/generate", {
        user_id: userId
      });

      setQuestions(res.data.questions);
      setQuizId(res.data.quiz_id);

    } catch {

      alert("Quiz generation failed");

    }

  };

  useEffect(() => {
    generateQuiz();
  }, []);

  const selectAnswer = (option) => {

    const newAnswers = {
      ...answers,
      [current]: option
    };

    setAnswers(newAnswers);

    const next = current + 1;

    if (next < questions.length) {
      setCurrent(next);
    } else {
      submitQuiz(newAnswers);
    }

  };

  const submitQuiz = async (finalAnswers) => {

    try {

      const answersArray = questions.map((_, index) => finalAnswers[index]);

      const res = await api.post("/quiz/submit", {
        user_id: userId,
        quiz_id: quizId,
        answers: answersArray
      });

      localStorage.setItem("quizScore", res.data.score);

      navigate("/progress");

    } catch {

      alert("Quiz submission failed");

    }

  };

  if (questions.length === 0) {
    return (
      <div className="container">
        <div className="card">
          <h2>Loading quiz...</h2>
        </div>
      </div>
    );
  }

  return (
    <div className="container">

      <div className="card">

        <h1 className="title">Skill Quiz</h1>

        <h3>{questions[current].question}</h3>

        {questions[current].options.map((option, index) => (

          <button
            key={index}
            className="quiz-option"
            onClick={() => selectAnswer(option)}
          >
            {option}
          </button>

        ))}

        <p>
          Question {current + 1} of {questions.length}
        </p>

      </div>

    </div>
  );
}

export default Quiz;