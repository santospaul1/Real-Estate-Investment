// src/components/EntityModal.jsx
import React, { useState, useEffect } from "react";

export default function EntityModal({ show, onClose, onSave, entity, type }) {
  const [formData, setFormData] = useState({});
  const [error, setError] = useState("");

  useEffect(() => {
    if (entity) setFormData(entity);
  }, [entity]);

  if (!show) return null;

  // --- Fields for each entity type ---
  const fields = {
    project: [
      { key: "name", label: "Project Name", required: true },
      { key: "location", label: "Location" },
      { key: "description", label: "Description" },
    ],
    unit: [
      { key: "unit_number", label: "Unit Number", required: true },
      { key: "status", label: "Status (available/reserved/sold)", required: true },
      { key: "price", label: "Price" },
    ],
    lead: [
      { key: "first_name", label: "First Name", required: true },
      { key: "last_name", label: "Last Name" },
      { key: "email", label: "Email" },
      { key: "phone", label: "Phone" },
      { key: "source", label: "Source" },
    ],
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await onSave(formData);
      setFormData({});
      setError("");
      onClose();
    } catch (err) {
      console.error("Save failed:", err);
      setError(err.message || "Failed to save data.");
    }
  };

  return (
    <div className="modal show d-block" tabIndex="-1" style={{ backgroundColor: "rgba(0,0,0,0.5)" }}>
      <div className="modal-dialog">
        <div className="modal-content shadow-lg">
          <div className="modal-header bg-primary text-white">
            <h5 className="modal-title">
              {entity ? "Edit" : "Add"} {type.charAt(0).toUpperCase() + type.slice(1)}
            </h5>
            <button type="button" className="btn-close" onClick={onClose}></button>
          </div>

          <div className="modal-body">
            {error && <div className="alert alert-danger">{error}</div>}
            <form onSubmit={handleSubmit}>
              {fields[type].map((f) => (
                <div className="mb-3" key={f.key}>
                  <label className="form-label">
                    {f.label}
                    {f.required && <span className="text-danger">*</span>}
                  </label>
                  <input
                    type="text"
                    className="form-control"
                    name={f.key}
                    value={formData[f.key] || ""}
                    onChange={handleChange}
                    required={f.required}
                  />
                </div>
              ))}
              <div className="d-flex justify-content-end">
                <button type="button" className="btn btn-secondary me-2" onClick={onClose}>
                  Cancel
                </button>
                <button type="submit" className="btn btn-primary">
                  Save
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  );
}
