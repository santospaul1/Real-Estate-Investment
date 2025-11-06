import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function MetricsPage() {
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.listMetricSnapshots().then((d) => setRows(Array.isArray(d) ? d : d.results || []));
  }, []);

  const cols = [
    { key: "project_name", title: "Project" },
    { key: "date", title: "Date" },
    { key: "units_sold", title: "Units sold" },
    { key: "revenue", title: "Revenue" },
  ];

  return (
    <div>
      <h3>Metric Snapshots</h3>
      <DataTable columns={cols} rows={rows} />
    </div>
  );
}
