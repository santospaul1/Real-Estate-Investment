// src/components/Sidebar.jsx
import React from "react";
import { NavLink } from "react-router-dom";

const items = [
  { to: "/", label: "Dashboard" },
  { to: "/distributions", label: "Distributions" },
  { to: "/documents", label: "Documents" },
  { to: "/investments", label: "Investments" },
  { to: "/investors", label: "Investors" },
  { to: "/leads", label: "Leads" },
  { to: "/metrics", label: "Metric snapshots" },
  { to: "/phases", label: "Phases" },
  { to: "/projects", label: "Projects" },
  { to: "/reservations", label: "Reservations" },
  { to: "/sales", label: "Sales" },
  { to: "/unit-types", label: "Unit types" },
  { to: "/units", label: "Units" },
];

export default function Sidebar() {
  return (
    <div className="col-md-3 col-lg-2 bg-dark text-white p-0">
      <div className="d-flex flex-column p-3 sticky-top" style={{ height: "100vh" }}>
        <h4 className="text-center py-3 border-bottom">PropelVista</h4>
        <ul className="nav nav-pills flex-column mb-auto">
          {items.map((it) => (
            <li key={it.to} className="nav-item">
              <NavLink to={it.to} className="nav-link text-white" end>
                {it.label}
              </NavLink>
            </li>
          ))}
        </ul>
        <hr />
        <div className="text-center small">© {new Date().getFullYear()}</div>
      </div>
    </div>
  );
}
