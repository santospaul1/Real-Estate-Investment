import React from "react";

export default function InvestorCard({ investor }) {
  const pdfUrl = `/investor-report/${investor.id}/`;

  return (
    <div className="col-md-4 mb-4">
      <div className="card shadow-sm h-100">
        <div className="card-body">
          <h5 className="card-title mb-2">
            {investor.entity_name || investor.user}
          </h5>
          <p className="text-muted small mb-2">
            {investor.contact_email || "No email"}
          </p>
          <p className="mb-1">
            <strong>Total Investments:</strong>{" "}
            {investor.investments?.length || 0}
          </p>
          <p>
            <strong>Committed:</strong>{" "}
            {investor.total_committed
              ? `$${investor.total_committed.toLocaleString()}`
              : "$0"}
          </p>
        </div>
        <div className="card-footer bg-transparent border-top-0">
          <a
            href={pdfUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn-outline-primary btn-sm w-100"
          >
            Download Report (PDF)
          </a>
        </div>
      </div>
    </div>
  );
}
