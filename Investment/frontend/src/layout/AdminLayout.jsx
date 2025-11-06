import React from "react";
import { NavLink, Outlet } from "react-router-dom";

export default function AdminLayout() {
  const menu = [
    { name: "Dashboard", path: "/" },
  { name: "Distributions", path: "distributions" },
  { name: "Documents", path: "documents" },
  { name: "Investments", path: "investments" },
  { name: "Investors", path: "investors" },
  { name: "Leads", path: "leads" },
  { name: "Metric Snapshots", path: "metrics" },
  { name: "Phases", path: "phases" },
  { name: "Projects", path: "projects" },
  { name: "Reservations", path: "reservations" },
  { name: "Sales", path: "/sales" },
  { name: "Unit Types", path: "unit-types" },
  { name: "Units", path: "units" },
  ];

  return (
    <div className="container-fluid">
      <div className="row min-vh-100">
        {/* Sidebar */}
        <div className="col-md-3 col-lg-2 bg-dark text-white p-0">
          <div className="d-flex flex-column p-3 sticky-top" style={{ height: "100vh" }}>
            <h4 className="text-center py-3 border-bottom">PropelVista</h4>
            <ul className="nav nav-pills flex-column mb-auto">
              {menu.map((item) => (
                <li key={item.path} className="nav-item">
                  <NavLink
                    to={item.path}
                    className={({ isActive }) =>
                      `nav-link ${isActive ? "bg-light text-dark fw-bold" : "text-white"}`
                    }
                  >
                    <i className="bi bi-folder me-2"></i>
                    {item.name}
                  </NavLink>
                </li>
              ))}
            </ul>
            <hr />
            <div className="text-center small">
              <span>© {new Date().getFullYear()} PropelVista</span>
            </div>
          </div>
        </div>

        {/* Content area */}
        <div className="col-md-9 col-lg-10 bg-light p-4">
          <Outlet />
        </div>
      </div>
    </div>
  );
}
