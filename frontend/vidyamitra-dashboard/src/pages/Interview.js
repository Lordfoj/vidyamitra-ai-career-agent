import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

function Interview() {

  const navigate = useNavigate();

  const role = localStorage.getItem("selectedJobRole");

  const questions = [
    "Explain what machine learning is.",
    "What is the difference between supervised and unsupervised learning?",
    "How would you handle missing data in a dataset?"
  ];

  const [current, setCurrent] = useState(0);
  const [answer, setAnswer] = useState("");

  const handleNext = () => {

    if(answer.trim() === ""){
      alert("Please answer the question");
      return;
    }

    const next = current + 1;

    if(next < questions.length){
      setCurrent(next);
      setAnswer("");
    } else {

      alert("Interview completed!");

      navigate("/progress");
    }
  };

  return (
    <div style={{padding:"30px"}}>

      <h1>{role} Mock Interview</h1>

      <h3>{questions[current]}</h3>

      <textarea
        rows="5"
        cols="50"
        value={answer}
        onChange={(e)=>setAnswer(e.target.value)}
        placeholder="Type your answer here..."
      />

      <br/><br/>

      <button onClick={handleNext}>
        Next Question
      </button>

      <p>Question {current + 1} of {questions.length}</p>

    </div>
  );
}

export default Interview;