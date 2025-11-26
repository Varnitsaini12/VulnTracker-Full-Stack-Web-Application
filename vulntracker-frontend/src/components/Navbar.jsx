import "./Navbar.css";

export default function Navbar() {
  const logout = () => {
    localStorage.clear();
    window.location.href = "/";
  };

  return (
    <div className="glass-nav">
      <h3 className="nav-logo">VulnTracker</h3>
      <button className="logout-btn" onClick={logout}>
        Logout
      </button>
    </div>
  );
}
