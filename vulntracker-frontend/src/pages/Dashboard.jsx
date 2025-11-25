import { useEffect, useState } from "react";
import api from "../api";

export default function Dashboard() {
  const [vulns, setVulns] = useState([]);

  useEffect(() => {
    const fetchVulns = async () => {
      try {
        const res = await api.get("/vulnerabilities");
        setVulns(res.data);
      } catch (err) {
        console.error("Error fetching vulnerabilities:", err);
      }
    };

    fetchVulns();
  }, []);

  return (
    <div>
      <h1>Vulnerabilities</h1>
      {vulns.map((v) => (
        <div key={v.id}>
          <h3>{v.title}</h3>
          <p>Severity: {v.severity}</p>
        </div>
      ))}
    </div>
  );
}
