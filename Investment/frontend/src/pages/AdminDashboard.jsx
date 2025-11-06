import React, { useEffect, useState } from "react";
import { api } from "../api";
import InvestorCard from "../components/InvestorCard";

export default function AdminDashboard() {
  const [investors, setInvestors] = useState([]);
  const [kpi, setKpi] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchData() {
      try {
        const [investorsData, kpiData] = await Promise.all([
          api.listInvestors(),
          api.getKpis(),
        ]);
        setInvestors(Array.isArray(investorsData) ? investorsData : investorsData.results || []);
        setKpi(kpiData);
      } catch (err) {
        setError(err.message);
      }
    }
    fetchData();
  }, []);

  return (
    <div>
      <h2 className="mb-4">Admins Investor Dashboard</h2>
      <p className="text-muted mb-4">
        Manage investor portfolios, track project KPIs, and generate PDF reports.
      </p>

      {error && <div className="alert alert-danger">{error}</div>}

      {kpi && (
        <div className="row mb-4">
          <div className="col-md-3 mb-3">
            <div className="card text-bg-primary text-center shadow-sm">
              <div className="card-body">
                <h6>Total Revenue</h6>
                <h3>${kpi.total_revenue.toLocaleString()}</h3>
              </div>
            </div>
          </div>
          <div className="col-md-3 mb-3">
            <div className="card text-bg-success text-center shadow-sm">
              <div className="card-body">
                <h6>Active Projects</h6>
                <h3>{kpi.project_revenue?.length || 0}</h3>
              </div>
            </div>
          </div>
          <div className="col-md-3 mb-3">
            <div className="card text-bg-info text-center shadow-sm">
              <div className="card-body">
                <h6>Total Investors</h6>
                <h3>{investors.length}</h3>
              </div>
            </div>
          </div>
        </div>
      )}

      <div className="row">
        {investors.length === 0 ? (
          <div className="alert alert-secondary">No investors found.</div>
        ) : (
          investors.map((inv) => <InvestorCard key={inv.id} investor={inv} />)
        )}
      </div>
    </div>
  );
}
