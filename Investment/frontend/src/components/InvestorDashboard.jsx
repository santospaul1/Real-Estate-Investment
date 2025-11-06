import React, { useState, useEffect } from "react";
import { api } from "../api";

export default function InvestorDashboard() {
  const [investors, setInvestors] = useState([]);
  const [selectedInvestor, setSelectedInvestor] = useState(null);
  const [portfolio, setPortfolio] = useState(null);
  const [loading, setLoading] = useState(false);
  const [kpi, setKpi] = useState(null);
  const [error, setError] = useState(null);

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

  async function handleSelectInvestor(investorId) {
    setLoading(true);
    try {
      const data = await api.getInvestorPortfolio(investorId);
      setPortfolio(data);
      const investor = investors.find((i) => i.id === investorId);
      setSelectedInvestor(investor);
    } catch (err) {
      console.error("Failed to load portfolio:", err);
    } finally {
      setLoading(false);
    }
  }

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

        {/* Main Content */}
        <div className="col-md-9 col-lg-10 bg-light p-4">
          <h1 className="h3 mb-3">Investor Dashboard</h1>
          <p className="text-muted mb-4">
            Manage investor portfolios and download reports.
          </p>

          {error && (
            <div className="alert alert-danger" role="alert">
              {error}
            </div>
          )}

          <div className="row">
            {/* Investors List */}
            <div className="col-md-4">
              <div className="card shadow-sm mb-4">
                <div className="card-header bg-primary text-white">
                  <h5 className="mb-0">Investors</h5>
                </div>
                <div className="card-body" style={{ maxHeight: "65vh", overflowY: "auto" }}>
                  {investors.length === 0 ? (
                    <p className="text-muted mb-0">No investors found.</p>
                  ) : (
                    <ul className="list-group list-group-flush">
                      {investors.map((inv) => (
                        <li
                          key={inv.id}
                          className={`list-group-item list-group-item-action ${
                            selectedInvestor?.id === inv.id ? "active" : ""
                          }`}
                          onClick={() => handleSelectInvestor(inv.id)}
                          style={{ cursor: "pointer" }}
                        >
                          <div className="fw-bold">
                            {inv.entity_name || inv.user || "Unnamed Investor"}
                          </div>
                          <div className="small text-muted">
                            {inv.contact_email || "No email"}
                          </div>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              </div>
            </div>

            {/* Portfolio View */}
            <div className="col-md-8">
              {!portfolio ? (
                <div className="alert alert-secondary">Select an investor to view details.</div>
              ) : loading ? (
                <div className="text-center py-5">Loading portfolio...</div>
              ) : (
                <div className="card shadow-sm">
                  <div className="card-header bg-white">
                    <h5 className="mb-0">
                      Portfolio —{" "}
                      {selectedInvestor?.entity_name || selectedInvestor?.user}
                    </h5>
                  </div>
                  <div className="card-body">
                    <div className="row text-center mb-4">
                      <div className="col-md-4">
                        <div className="border rounded p-3 bg-light">
                          <h6>Total Invested</h6>
                          <p className="fw-bold text-primary mb-0">
                            ${Number(portfolio.total_invested).toLocaleString()}
                          </p>
                        </div>
                      </div>
                      <div className="col-md-4">
                        <div className="border rounded p-3 bg-light">
                          <h6>Total Distributed</h6>
                          <p className="fw-bold text-success mb-0">
                            ${Number(portfolio.total_distributed).toLocaleString()}
                          </p>
                        </div>
                      </div>
                      <div className="col-md-4">
                        <div className="border rounded p-3 bg-light">
                          <h6>Active Projects</h6>
                          <p className="fw-bold text-warning mb-0">
                            {portfolio.active_projects?.length || 0}
                          </p>
                        </div>
                      </div>
                    </div>

                    <h6>Active Projects</h6>
                    <table className="table table-striped table-hover align-middle">
                      <thead className="table-light">
                        <tr>
                          <th>Project</th>
                          <th className="text-end">Amount</th>
                        </tr>
                      </thead>
                      <tbody>
                        {portfolio.active_projects?.map((p, idx) => (
                          <tr key={idx}>
                            <td>{p.project__name}</td>
                            <td className="text-end">
                              ${Number(p.total).toLocaleString()}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
