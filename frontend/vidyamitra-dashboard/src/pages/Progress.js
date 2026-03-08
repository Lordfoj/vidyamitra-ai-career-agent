import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

function Progress() {

  const navigate = useNavigate();

  const [data, setData] = useState(null);

  const role = localStorage.getItem("selectedJobRole");

  const resumeData = JSON.parse(localStorage.getItem("resumeAnalysis"));
  const quizScore = localStorage.getItem("quizScore");

  const resumeScore = resumeData ? resumeData.score : 0;
  const quiz = quizScore ? quizScore : 0;

  const readiness = Math.round((resumeScore + Number(quiz)) / 2);

  useEffect(() => {

    const userId = localStorage.getItem("userId");

    api.get(`/progress/${userId}`)
      .then(res => setData(res.data))
      .catch(() => console.log("Progress API not connected"));

  }, []);

return (
  <div className="container">

    <div className="card">

      <h1 className="title">Career Progress</h1>

      <h3>Selected Role: {role}</h3>

      <p>Resume Score: {resumeScore}</p>

      <p>Quiz Score: {quiz}%</p>

      <h2>Career Readiness: {readiness}%</h2>

      <br />

      <button onClick={() => navigate("/")}>
        Restart
      </button>

    </div>

  </div>
);
}

export default Progress;