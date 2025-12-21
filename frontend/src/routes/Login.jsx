import "../styles/Login.css";
import { useState } from "react";

import {login} from "../endpoints/api";

const Login = () => {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

 const handleLogin = async (e) => {
  e.preventDefault();
  await login(username, password);
};

  return (
    <div className="login-container">
      <form className="login-card" onSubmit={handleLogin}>
        <input onChange={(e) => setUsername(e.target.value)} value={username} type="Username" />
        <input onChange={(e) => setPassword(e.target.value)} value={password} type="Password" />
        <button type = 'submit'>Login</button>
      </form>
    </div>
  );
};

export default Login;
