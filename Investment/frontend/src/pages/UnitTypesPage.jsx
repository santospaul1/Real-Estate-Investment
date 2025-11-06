import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";

export default function UnitTypesPage() {
  const [rows, setRows] = useState([]);
  useEffect(() => {
    api.listUnitTypes().then((d) => setRows(Array.isArray(d) ? d : d.results || []));
  }, []);
  const cols = [
    { key: "name", title: "Name" },
    { key: "min_sqft", title: "Min sqft" },
    { key: "max_sqft", title: "Max sqft" },
  ];
  return (<div><h3>Unit Types</h3><DataTable columns={cols} rows={rows} /></div>);
}
