import React, { useState } from "react";
import axios from "axios";

function Login() {
  const [email,setEmail]=useState("");
  const [password,setPassword]=useState("");

  const login=async()=>{
    const res=await axios.post("http://127.0.0.1:8000/login",{email,password});
    localStorage.setItem("token",res.data.access_token);
    alert("Login success");
  }

  return (
    <div>
      <h2>Login</h2>
      <input placeholder="email" onChange={e=>setEmail(e.target.value)} />
      <input placeholder="password" type="password" onChange={e=>setPassword(e.target.value)} />
      <button onClick={login}>Login</button>
    </div>
  );
}

export default Login;
