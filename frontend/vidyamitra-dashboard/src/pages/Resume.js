import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

function Resume() {

  const navigate = useNavigate();

  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async (e) => {

    e.preventDefault();

    if (!file) {
      alert("Please select a resume file");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();
      formData.append("file", file);

      const res = await api.post("/resume/analyze", formData, {
        headers: { "Content-Type": "multipart/form-data" }
      });

      localStorage.setItem("userId", res.data.user_id);

      localStorage.setItem(
        "resumeAnalysis",
        JSON.stringify(res.data.analysis)
      );

      setResult(res.data.analysis);

      alert("Resume analyzed successfully");

      navigate("/roles");

    } catch (err) {

      console.error(err);
      alert("Resume analysis failed");

    } finally {
      setLoading(false);
    }

  };

  return (
    <div className="container">

      <div className="card">

        <h1 className="title">Upload Resume</h1>

        <form onSubmit={handleUpload}>

          <input
            type="file"
            accept=".pdf,.doc,.docx"
            onChange={(e) => setFile(e.target.files[0])}
          />

          <br /><br />

          <button type="submit">
            {loading ? "Analyzing..." : "Analyze Resume"}
          </button>

        </form>

      </div>

      {result && (
        <div className="card">

          <h2 className="subtitle">Analysis Result</h2>

          <pre>
            {JSON.stringify(result, null, 2)}
          </pre>

        </div>
      )}

    </div>
  );
}

export default Resume;