import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function InvestorsPage() {
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.listInvestors().then((d) => setRows(Array.isArray(d) ? d : d.results || []));
  }, []);

  const cols = [
    { key: "entity_name", title: "Entity" },
    { key: "contact_email", title: "Email" },
    { key: "user", title: "User" },
  ];

  return (
    <div>
      <h3>Investors</h3>
      <DataTable columns={cols} rows={rows} />
    </div>
  );
}
