import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api";
import "./Login.css"; // add this

export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");
  const navigate = useNavigate();

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const res = await api.post("/auth/login", {
        username,
        password,
      });

      localStorage.setItem("token", res.data.access_token);
      localStorage.setItem("username", res.data.username);

      navigate("/dashboard");
    } catch (err) {
      setMsg(err.response?.data?.detail || "Login Failed");
    }
  };

  return (
    <div className="login-wrapper">
      <div className="glass-card">
        <h2 className="title">Welcome Back</h2>

        <form onSubmit={handleLogin}>
          <input
            className="glass-input"
            placeholder="Username"
            onChange={(e) => setUsername(e.target.value)}
          />

          <input
            className="glass-input"
            type="password"
            placeholder="Password"
            onChange={(e) => setPassword(e.target.value)}
          />

          <button className="glass-btn" type="submit">
            Login
          </button>

          {msg && <p className="error-msg">{msg}</p>}
        </form>
      </div>
    </div>
  );
}
