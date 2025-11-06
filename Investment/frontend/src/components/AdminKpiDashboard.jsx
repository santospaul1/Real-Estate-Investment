import React, { useEffect, useState } from "react";
import "../styles/dashboard.css";

function Money({ value }) {
  if (value === null || value === undefined) return "—";
  return new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(value);
}

export default function AdminKpiDashboard({ projectSlug }) {
  const [kpis, setKpis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchKpis = async () => {
    setLoading(true);
    try {
      const url = projectSlug ? `/api/kpis/${projectSlug}/` : "/api/kpis/";
      const res = await fetch(url, { credentials: "include" });
      if (!res.ok) throw new Error("Failed to fetch KPIs");
      const data = await res.json();
      setKpis(projectSlug ? [data] : data);
    } catch (err) {
      console.error(err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchKpis();
    const id = setInterval(fetchKpis, 90000); // refresh every 90 seconds
    return () => clearInterval(id);
  }, [projectSlug]);

  if (loading) return <div className="dashboard-msg">Loading KPIs…</div>;
  if (error) return <div className="dashboard-msg error">Error: {error}</div>;
  if (!kpis || kpis.length === 0) return <div className="dashboard-msg">No projects found.</div>;

  return (
    <div className="kpi-dashboard">
      {kpis.map((p) => (
        <div key={p.project} className="kpi-card">
          <h2>{p.name}</h2>
          <div className="kpi-tiles">
            <div className="tile"><div className="tile-title">Total Units</div><div className="tile-value">{p.total_units}</div></div>
            <div className="tile"><div className="tile-title">Units Sold</div><div className="tile-value">{p.units_sold}</div></div>
            <div className="tile"><div className="tile-title">Reserved</div><div className="tile-value">{p.units_reserved}</div></div>
            <div className="tile"><div className="tile-title">Available</div><div className="tile-value">{p.available_units}</div></div>
            <div className="tile"><div className="tile-title">Revenue</div><div className="tile-value">{Money(p.revenue)}</div></div>
            <div className="tile"><div className="tile-title">IRR</div><div className="tile-value">{p.irr ? `${p.irr}%` : "—"}</div></div>
            <div className="tile"><div className="tile-title">Cash Multiple</div><div className="tile-value">{p.cash_multiple ? `${p.cash_multiple}x` : "—"}</div></div>
          </div>
        </div>
      ))}
    </div>
  );
}
