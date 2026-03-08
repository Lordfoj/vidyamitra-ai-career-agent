import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../services/api";

function Login(){

  const navigate = useNavigate();

  const [username,setUsername] = useState("");
  const [password,setPassword] = useState("");

  const handleLogin = async (e) => {

    e.preventDefault();

    try{

      const res = await api.post("/auth/login",{
        username,
        password
      });

      const token = res.data;

      localStorage.setItem("token",token);

      // create user id for system
      const userId = crypto.randomUUID();
      localStorage.setItem("userId",userId);

      navigate("/resume");

    }catch(err){

      console.error(err);
      alert("Login failed");

    }

  };

  return(

    <div className="container">

      <div className="card">

        <h2 className="title">Login</h2>

        <form onSubmit={handleLogin}>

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
            Login
          </button>

        </form>

      </div>

    </div>

  );

}

export default Login;