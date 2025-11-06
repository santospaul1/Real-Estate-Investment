import React, { useEffect, useState } from "react";
import { api } from "../api";
import { Bar, Pie } from "react-chartjs-2";
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(CategoryScale, LinearScale, BarElement, ArcElement, Tooltip, Legend);

export default function InvestorDetail({ investorId }) {
  const [portfolio, setPortfolio] = useState(null);
  const [investments, setInvestments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (!investorId) return;
    setLoading(true);
    setError(null);

    async function load() {
      try {
        const p = await api.getInvestorPortfolio(investorId);
        setPortfolio(p);
        // Optionally fetch investments list for this investor from /api/investments/?investor=<id>
        // For now we show the aggregated portfolio response
      } catch (e) {
        setError(e.message);
      } finally {
        setLoading(false);
      }
    }
    load();
  }, [investorId]);

  if (loading) return <div className="msg">Loading investor data…</div>;
  if (error) return <div className="msg error">Error: {error}</div>;
  if (!portfolio) return <div className="msg">No portfolio data</div>;

  const labels = portfolio.active_projects.map((p) => p["project__name"] || p.name);
  const amounts = portfolio.active_projects.map((p) => p.total || 0);

  const barData = {
    labels,
    datasets: [
      {
        label: "Allocation (USD)",
        data: amounts,
        backgroundColor: "rgba(54,162,235,0.7)",
      },
    ],
  };

  return (
    <div className="investor-detail">
      <div className="top-row">
        <div>
          <h2>{portfolio.investor}</h2>
          <p className="muted">Total invested: ${Number(portfolio.total_invested).toLocaleString()}</p>
        </div>
        <div className="actions">
          <a
            className="btn"
            href={`/admin/investor-report/${investorId}/`} // proxied in dev via setupProxy
            target="_blank"
            rel="noopener noreferrer"
          >
            Download PDF Report
          </a>
        </div>
      </div>

      <section className="charts">
        <div className="chart-card">
          <h4>Investment Allocation by Project</h4>
          {labels.length ? <Bar data={barData} /> : <div className="muted">No project allocations</div>}
        </div>

        <div className="chart-card">
          <h4>Summary</h4>
          <table className="summary-table">
            <tbody>
              <tr><td>Total Invested</td><td>${Number(portfolio.total_invested).toLocaleString()}</td></tr>
              <tr><td>Total Distributed</td><td>${Number(portfolio.total_distributed).toLocaleString()}</td></tr>
              <tr><td>Active Projects</td><td>{portfolio.active_projects.length}</td></tr>
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
