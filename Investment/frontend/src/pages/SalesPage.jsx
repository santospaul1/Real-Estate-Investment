import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function SalesPage() {
  const [rows, setRows] = useState([]);
  useEffect(() => {
    api.listSales().then((d) => setRows(Array.isArray(d) ? d : d.results || []));
  }, []);
  const cols = [
    { key: "id", title: "ID" },
    { key: "sale_price", title: "Sale Price" },
    { key: "payment_status", title: "Payment Status" },
  ];
  return (
    <div>
      <h3>Sales</h3>
      <DataTable columns={cols} rows={rows} />
    </div>
  );
}
