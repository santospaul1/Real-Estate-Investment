import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function ReservationsPage() {
  const [rows, setRows] = useState([]);

  useEffect(() => {
    api.listReservations().then((d) =>
      setRows(Array.isArray(d) ? d : d.results || [])
    );
  }, []);

  // Safely flatten nested data
  const formattedRows = rows.map((r) => ({
    ...r,
    lead_name: r.lead
      ? `${r.lead.first_name || ""} ${r.lead.last_name || ""}`.trim()
      : "N/A",
    unit_label: r.unit ? r.unit.unit_number || r.unit.id : "N/A",
  }));

  const cols = [
    { key: "id", title: "ID" },
    { key: "lead_name", title: "Lead" },
    { key: "unit_label", title: "Unit" },
    { key: "deposit_amount", title: "Deposit" },
    { key: "expires_on", title: "Expires On" },
  ];

  return (
    <div>
      <h3>Reservations</h3>
      <DataTable columns={cols} rows={formattedRows} />
    </div>
  );
}
