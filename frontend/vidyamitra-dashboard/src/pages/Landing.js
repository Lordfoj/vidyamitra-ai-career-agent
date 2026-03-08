import { useNavigate } from "react-router-dom";

function Landing() {

  const navigate = useNavigate();

  const continueAsGuest = () => {
    let userId = crypto.randomUUID();
    localStorage.setItem("userId", userId);
    navigate("/resume");
  };

  return (
    <div style={{ padding:"40px", textAlign:"center" }}>

      <h1>Vidyamitra</h1>
      <h3>AI Career Agent</h3>

      <br/>

      <button onClick={() => navigate("/login")}>
        Login
      </button>

      <br/><br/>

      <button onClick={() => navigate("/signup")}>
        Sign Up
      </button>

      <br/><br/>

      <button onClick={continueAsGuest}>
        Continue as Guest
      </button>

    </div>
  );
}

export default Landing;