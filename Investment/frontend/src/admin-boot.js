import React from "react";
import { createRoot } from "react-dom/client";
import AdminKpiDashboard from "./components/AdminKpiDashboard";

const rootEl = document.getElementById("admin-kpi-root");
if (rootEl) {
  const projectSlug = rootEl.getAttribute("data-project-slug") || null;
  const root = createRoot(rootEl);
  root.render(
    <React.StrictMode>
      <AdminKpiDashboard projectSlug={projectSlug} />
    </React.StrictMode>
  );
}
