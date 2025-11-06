// src/pages/UnitsPage.jsx
import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";
import EntityModal from "../components/EntityModal";

export default function UnitsPage() {
  const [rows, setRows] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [editing, setEditing] = useState(null);

  const loadUnits = () =>
    api.listUnits().then((d) => setRows(d.results || d));

  useEffect(() => {
    loadUnits();
  }, []);

  const handleSave = async (data) => {
    if (editing) await api.updateUnit(editing.id, data);
    else await api.createUnit(data);
    await loadUnits();
  };

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-3">
        <h3>Units</h3>
        <button className="btn btn-primary" onClick={() => setShowModal(true)}>
          + Add Unit
        </button>
      </div>

      <DataTable
        columns={[
          { key: "unit_number", title: "Unit" },
          { key: "status", title: "Status" },
          { key: "price", title: "Price" },
        ]}
        rows={rows}
      />

      {showModal && (
        <EntityModal
          show={showModal}
          onClose={() => {
            setShowModal(false);
            setEditing(null);
          }}
          onSave={handleSave}
          entity={editing}
          type="unit"
        />
      )}
    </div>
  );
}
