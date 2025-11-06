import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function DistributionsPage() {
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.listDistributions().then((d) => setRows(Array.isArray(d) ? d : d.results || []));
  }, []);

  const cols = [
    { key: "investor_name", title: "Investor" },
    { key: "amount", title: "Amount", render: r => `$${Number(r.amount).toLocaleString()}` },
    { key: "distributed_on", title: "Date" },
  ];

  return (
    <div>
      <h3>Distributions</h3>
      <DataTable columns={cols} rows={rows} />
    </div>
  );
}
