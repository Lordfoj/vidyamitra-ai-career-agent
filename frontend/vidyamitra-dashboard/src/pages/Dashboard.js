import React, { useEffect, useState } from "react";
import api from "../services/api";
import "../styles/dashboard.css";

function Dashboard() {

  const userId = localStorage.getItem("userId");

  const [resumeScore, setResumeScore] = useState(null);
  const [skills, setSkills] = useState([]);
  const [training, setTraining] = useState(null);
  const [progress, setProgress] = useState(null);
  const [videos, setVideos] = useState([]);
  const [market, setMarket] = useState([]);
  const [jobs, setJobs] = useState([]);

  useEffect(() => {

    api.get(`/resume-score/${userId}`)
      .then(res => setResumeScore(res.data))
      .catch(err => console.log(err));

    api.get(`/skills/${userId}`)
      .then(res => setSkills(res.data))
      .catch(err => console.log(err));

    api.get(`/plan/${userId}`)
      .then(res => setTraining(res.data))
      .catch(err => console.log(err));

    api.get(`/training-progress/${userId}`)
      .then(res => setProgress(res.data))
      .catch(err => console.log(err));

    api.get(`/learning/videos?topic=programming`)
      .then(res => setVideos(res.data || []))
      .catch(err => console.log(err));

    api.get(`/market/news`)
      .then(res => setMarket(res.data.news || []))
      .catch(err => console.log(err));

    setJobs([
      { title: "Junior Backend Developer", company: "TechNova", location: "Remote" },
      { title: "Cloud Engineer Intern", company: "CloudScale", location: "Bangalore" },
      { title: "AI Engineer Trainee", company: "DataMind", location: "Pune" }
    ]);

  }, [userId]);

  return (
    <div className="dashboard">

      <h1 className="dashboard-title">Vidyamitra Dashboard</h1>

      {/* Resume Score */}
      <div className="card">
        <h2>Resume Score</h2>
        <p className="score">{resumeScore?.score || "Not Available"}%</p>
      </div>

      {/* Skills */}
      <div className="card">
        <h2>Your Skills</h2>

        {skills.map(skill => (
          <div key={skill.id} className="skill">

            <div className="skill-name">
              {skill.skill_name}
            </div>

            <div className="skill-bar">
              <div
                className="skill-fill"
                style={{ width: `${skill.level}%` }}
              ></div>
            </div>

          </div>
        ))}

      </div>

      {/* Training Plan */}
      <div className="card">
        <h2>Training Plan</h2>

        {training?.learning_plan?.map(step => (
          <div key={step.step} className="plan-step">

            <b>Step {step.step}</b>

            <p>{step.skill}</p>

            <small>{step.goal}</small>

          </div>
        ))}

      </div>

      {/* Jobs */}
      <div className="card">
        <h2>Recommended Jobs</h2>

        {jobs.map((job, i) => (
          <div key={i} className="job">

            <b>{job.title}</b>

            <p>{job.company} • {job.location}</p>

          </div>
        ))}

      </div>

<div className="card">
  <h2>Learning Videos</h2>

  <div className="video-grid">

    {videos.map((v, i) => (

      <a
        key={i}
        href={v.url}
        target="_blank"
        rel="noreferrer"
        className="video-card"
      >

        <img
          src={v.thumbnail}
          alt={v.title}
          className="video-thumb"
        />

        <p className="video-title">
          {v.title}
        </p>

      </a>

    ))}

  </div>
</div>

      {/* Market News */}
<div className="card">

<h2>Market News</h2>

<div className="news-grid">

{market.length === 0 ? (
  <p>No news available</p>
) : (

market.map((n, i) => (

<a
key={i}
href={n.url}
target="_blank"
rel="noreferrer"
className="news-card"
>

<img
src={n.image}
alt={n.title}
className="news-thumb"
/>

<p className="news-title">
{n.title}
</p>

</a>

))

)}

</div>

</div>
      

    </div>
  );
}

export default Dashboard;