// src/pages/ProjectsPage.jsx
import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";
import EntityModal from "../components/EntityModal";

export default function ProjectsPage() {
  const [rows, setRows] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [editing, setEditing] = useState(null);

  const loadProjects = () =>
    api.listProjects().then((d) => setRows(d.results || d));

  useEffect(() => {
    loadProjects();
  }, []);

  const handleSave = async (data) => {
    if (editing) await api.updateProject(editing.id, data);
    else await api.createProject(data);
    await loadProjects();
  };

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-3">
        <h3>Projects</h3>
        <button className="btn btn-primary" onClick={() => setShowModal(true)}>
          + Add Project
        </button>
      </div>

      <DataTable
        columns={[
          { key: "id", title: "ID" },
          { key: "name", title: "Name" },
          { key: "address", title: "Location" },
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
          type="project"
        />
      )}
    </div>
  );
}
