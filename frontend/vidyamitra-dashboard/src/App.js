import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import Landing from "./pages/Landing";
import Login from "./pages/Login";
import Signup from "./pages/Signup";

import Dashboard from "./pages/Dashboard";
import Resume from "./pages/Resume";
import RoleSelect from "./pages/RoleSelect";
import Plan from "./pages/Plan";
import Quiz from "./pages/Quiz";
import Interview from "./pages/Interview";
import Progress from "./pages/Progress";

function App() {
  return (
    <Router>

      <Routes>

        {/* Landing */}
        <Route path="/" element={<Landing />} />

        {/* Auth */}
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<Signup />} />

        {/* App */}
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/resume" element={<Resume />} />
        <Route path="/roles" element={<RoleSelect />} />
        <Route path="/plan" element={<Plan />} />
        <Route path="/quiz" element={<Quiz />} />
        <Route path="/interview" element={<Interview />} />
        <Route path="/progress" element={<Progress />} />

      </Routes>

    </Router>
  );
}

export default App;