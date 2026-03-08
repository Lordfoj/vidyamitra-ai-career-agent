import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

function Signup() {

  const navigate = useNavigate();

  const [username,setUsername] = useState("");
  const [password,setPassword] = useState("");

  const handleSignup = async (e) => {

    e.preventDefault();

    try{

      await api.post("/auth/register",{
        username,
        password
      });

      alert("Account created");

      navigate("/login");

    }catch(err){

      console.error(err);
      alert("Signup failed");

    }

  };

  return (

    <div className="container">

      <div className="card">

        <h2 className="title">Sign Up</h2>

        <form onSubmit={handleSignup}>

          <input
            placeholder="Username"
            value={username}
            onChange={(e)=>setUsername(e.target.value)}
          />

          <br/><br/>

          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e)=>setPassword(e.target.value)}
          />

          <br/><br/>

          <button type="submit">
            Create Account
          </button>

        </form>

      </div>

    </div>

  );

}

export default Signup;