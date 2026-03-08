import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

function Plan() {

  const navigate = useNavigate();

  const [plan, setPlan] = useState(null);

  let userId = localStorage.getItem("userId");

  if (!userId) {
    userId = crypto.randomUUID();
    localStorage.setItem("userId", userId);
  }

  useEffect(() => {

    api.get(`/plan/${userId}`)
      .then(res => setPlan(res.data))
      .catch(err => console.log(err));

  }, [userId]);

  if (!plan) {
    return <h2>Loading plan...</h2>;
  }

  return (
    <div style={{ padding: "30px" }}>

      <h1>Training Plan</h1>

      <pre>{JSON.stringify(plan, null, 2)}</pre>

      <br />

      <button onClick={() => navigate("/dashboard")}>
        Open Dashboard
      </button>

    </div>
  );
}

export default Plan;