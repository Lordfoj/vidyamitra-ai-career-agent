import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

function RoleSelect() {

  const navigate = useNavigate();
  const [selectedRole, setSelectedRole] = useState("");

  const roles = [
    "AI Engineer",
    "Data Scientist",
    "Backend Developer",
    "Network Engineer",
    "Cloud Engineer"
  ];

  // get user id
  let userId = localStorage.getItem("userId");

  if (!userId) {
    userId = crypto.randomUUID();
    localStorage.setItem("userId", userId);
  }

  const handleNext = async () => {

    if (!selectedRole) {
      alert("Please select a role");
      return;
    }

    try {

      // encode role for URL
      const roleEncoded = encodeURIComponent(selectedRole);

      const res = await api.get(
        `/agent/eligibility/${userId}/${roleEncoded}`
      );

      // store locally
      localStorage.setItem(
        "eligibilityResult",
        JSON.stringify(res.data)
      );

      localStorage.setItem(
        "selectedJobRole",
        selectedRole
      );

      // go to plan page
      navigate("/plan");

    } catch (err) {

      console.error(err);
      alert("Eligibility check failed");

    }
  };

return (
  <div className="container">

    <div className="card">

      <h1 className="title">Select Career Role</h1>

      {roles.map((role, index) => (

        <div key={index} className="role-option">

          <label>
            <input
              type="radio"
              name="role"
              value={role}
              onChange={(e) => setSelectedRole(e.target.value)}
            />

            {" "} {role}
          </label>

        </div>

      ))}

      <br />

      <button onClick={handleNext}>
        Continue
      </button>

    </div>

  </div>
);
}

export default RoleSelect;