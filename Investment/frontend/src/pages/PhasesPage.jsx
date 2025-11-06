import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function PhasesPage() {
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.listPhases().then((d) => setRows(Array.isArray(d) ? d : d.results || []));
  }, []);

  const cols = [
    { key: "name", title: "Name" },
    { key: "project_name", title: "Project" },  // ✅ Use project_name directly
    { key: "sequence", title: "Seq" },
    { key: "units_in_phase", title: "Units" },
  ];

  return (
    <div>
      <h3>Phases</h3>
      <DataTable columns={cols} rows={rows} />
    </div>
  );
}
