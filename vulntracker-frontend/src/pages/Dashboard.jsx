import { useEffect, useState } from "react";
import api from "../api";
import Navbar from "../components/Navbar";
import "./Dashboard.css";

export default function Dashboard() {
  const [vulns, setVulns] = useState([]);

  useEffect(() => {
    const fetchV = async () => {
      const res = await api.get("/vulnerabilities");
      setVulns(res.data);
    };
    fetchV();
  }, []);

  return (
    <>
      <Navbar />
      <div className="dashboard-content">
        <h1>Vulnerabilities</h1>

        <div className="vuln-grid">
          {vulns.map((v) => (
            <div className="vuln-card" key={v.id}>
              <h3>{v.title}</h3>
              <p>
                <b>Severity:</b> {v.severity}
              </p>
              <p>
                <b>Status:</b> {v.status}
              </p>
            </div>
          ))}
        </div>
      </div>
    </>
  );
}
