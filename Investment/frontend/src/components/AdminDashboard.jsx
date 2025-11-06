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

        const investorsArray = Array.isArray(investorsData)
          ? investorsData
          : investorsData.results || [];

        setInvestors(investorsArray);
        setKpi(kpiData);
      } catch (err) {
        console.error("Failed to fetch investors or KPIs:", err);
        setError(err.message);
      }
    }

    fetchData();
  }, []);

  return (
    <div className="container-fluid">
      <div className="row min-vh-100">
        {/* Sidebar */}
        <div className="col-md-3 col-lg-2 bg-dark text-white p-0">
          <div className="d-flex flex-column p-3 sticky-top" style={{ height: "100vh" }}>
            <h4 className="text-center py-3 border-bottom">PropelVista</h4>
            <ul className="nav nav-pills flex-column mb-auto">
              {[
                
                "Dashboard",
                "Distributions",
                "Documents",
                "Investments",
                "Investors",
                "Leads",
                "Metric Snapshots",
                "Phases",
                "Projects",
                "Reservations",
                "Sales",
                "Unit Types",
                "Units",
              ].map((name) => (
                <li key={name} className="nav-item">
                  <a
                    href="#"
                    className="nav-link text-white"
                    onClick={(e) => e.preventDefault()}
                  >
                    <i className="bi bi-folder me-2"></i>
                    {name}
                  </a>
                </li>
              ))}
            </ul>
            <hr />
            <div className="text-center small">
              <span>© {new Date().getFullYear()} PropelVista</span>
            </div>
          </div>
        </div>

        {/* Main Dashboard */}
        <div className="col-md-9 col-lg-10 bg-light p-4">
          <h2 className="mb-4">Admin Investor Dashboard</h2>
          <p className="text-muted mb-4">
            Manage investor portfolios, track project KPIs, and generate PDF reports.
          </p>

          {error && (
            <div className="alert alert-danger">
              <strong>Error:</strong> {error}
            </div>
          )}

          {/* KPI Section */}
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
              <div className="col-md-3 mb-3">
                <div className="card text-bg-warning text-center shadow-sm">
                  <div className="card-body">
                    <h6>Revenue / Project</h6>
                    <h3>
                      $
                      {(
                        kpi.total_revenue /
                        (kpi.project_revenue?.length || 1)
                      ).toLocaleString()}
                    </h3>
                  </div>
                </div>
              </div>
            </div>
          )}

          {/* Investors Grid */}
          <div className="row">
            {investors.length === 0 ? (
              <div className="alert alert-secondary">
                No investors found.
              </div>
            ) : (
              investors.map((inv) => (
                <InvestorCard key={inv.id} investor={inv} />
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
