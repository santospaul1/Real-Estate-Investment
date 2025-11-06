// src/pages/DocumentsPage.jsx
import React, { useEffect, useState } from "react";
import { api } from "../api";
import DataTable from "../components/DataTable";
import "bootstrap/dist/js/bootstrap.bundle.min.js";

export default function DocumentsPage() {
  const [rows, setRows] = useState([]);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [previewTitle, setPreviewTitle] = useState("");

  useEffect(() => {
    api
      .listDocuments()
      .then((d) => setRows(Array.isArray(d) ? d : d.results || []))
      .catch((err) => console.error("Failed to load documents", err));
  }, []);

  // Column definitions for DataTable
  const cols = [
    { key: "title", title: "Title" },
    { key: "project_name", title: "Project" },
    { key: "investor_name", title: "Investor" },
    { key: "category_name", title: "Category" },
    { key: "visibility_display", title: "Visibility" },
    {
      key: "file_url",
      title: "Preview",
      render: (row) =>
        row.file_url ? (
          row.file_url.match(/\.(jpeg|jpg|png|gif|webp)$/i) ? (
            <img
              src={row.file_url}
              alt={row.title}
              style={{
                width: "60px",
                height: "60px",
                objectFit: "cover",
                borderRadius: "6px",
                cursor: "pointer",
              }}
              onClick={() => handlePreview(row.file_url, row.title)}
            />
          ) : (
            <a
              href={row.file_url}
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-sm btn-outline-primary"
            >
              Download
            </a>
          )
        ) : (
          "No file"
        ),
    },
  ];

  const handlePreview = (url, title) => {
    setPreviewUrl(url);
    setPreviewTitle(title);
    const modal = new window.bootstrap.Modal(
      document.getElementById("previewModal")
    );
    modal.show();
  };

  return (
    <div>
      <h3 className="mb-3">Documents</h3>
      <DataTable columns={cols} rows={rows} />

      {/* Modal for image preview */}
      <div
        className="modal fade"
        id="previewModal"
        tabIndex="-1"
        aria-labelledby="previewModalLabel"
        aria-hidden="true"
      >
        <div className="modal-dialog modal-dialog-centered modal-lg">
          <div className="modal-content">
            <div className="modal-header">
              <h5 className="modal-title" id="previewModalLabel">
                {previewTitle}
              </h5>
              <button
                type="button"
                className="btn-close"
                data-bs-dismiss="modal"
                aria-label="Close"
              ></button>
            </div>
            <div className="modal-body text-center">
              {previewUrl ? (
                <img
                  src={previewUrl}
                  alt={previewTitle}
                  className="img-fluid rounded shadow"
                />
              ) : (
                <p>No preview available</p>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
