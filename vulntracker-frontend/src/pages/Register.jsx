import { useState } from "react";
import api from "../api";
import { useNavigate } from "react-router-dom";
import "./Auth.css";

function Register() {
  const [email, setEmail] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");
  const navigate = useNavigate();

  const handleRegister = async (e) => {
    e.preventDefault();
    try {
      const res = await api.post("/auth/register", {
        email,
        username,
        password,
      });
      navigate("/login");
      setMsg(res.data.message);
    } catch (err) {
      setMsg(err.response?.data?.detail || "Registration Failed");
    }
  };

  return (
    <div className="auth-wrapper">
      <div className="glass-card">
        <h2 className="title">Create Account</h2>

        <form onSubmit={handleRegister}>
          <input
            className="glass-input"
            placeholder="email"
            onChange={(e) => setEmail(e.target.value)}
          />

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
            Register
          </button>
          {msg && <p className="error-msg">{msg}</p>}
        </form>
      </div>
    </div>
  );
}

export default Register;
