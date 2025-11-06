import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function InvestmentsPage() {
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.listInvestments().then((d) =>
      setRows(Array.isArray(d) ? d : d.results || [])
    );
  }, []);

  const cols = [
    {
      key: "investor_name",
      title: "Investor",
      render: (r) => r.investor_name || "—",
    },
    {
      key: "project_name",
      title: "Project",
      render: (r) => r.project_name || "—",
    },
    {
      key: "amount",
      title: "Amount",
      render: (r) =>
        r.amount ? `$${Number(r.amount).toLocaleString()}` : "$0",
    },
    { key: "committed_on", title: "Committed" },
  ];

  return (
    <div>
      <h3>Investments</h3>
      <DataTable columns={cols} rows={rows} />
    </div>
  );
}
