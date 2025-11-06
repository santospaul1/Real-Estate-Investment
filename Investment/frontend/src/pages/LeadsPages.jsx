// src/pages/LeadsPage.jsx
import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";
import EntityModal from "../components/EntityModal";

export default function LeadsPage() {
  const [rows, setRows] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [editing, setEditing] = useState(null);

  const loadLeads = () =>
    api.listLeads().then((d) => setRows(d.results || d));

  useEffect(() => {
    loadLeads();
  }, []);

  const handleSave = async (data) => {
    if (editing) await api.updateLead(editing.id, data);
    else await api.createLead(data);
    await loadLeads();
  };

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-3">
        <h3>Leads</h3>
        <button className="btn btn-primary" onClick={() => setShowModal(true)}>
          + Add Lead
        </button>
      </div>

      <DataTable
        columns={[
          { key: "first_name", title: "First Name" },
          { key: "last_name", title: "Last Name" },
          { key: "email", title: "Email" },
          { key: "phone", title: "Phone" },
          { key: "source", title: "Source" },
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
          type="lead"
        />
      )}
    </div>
  );
}
