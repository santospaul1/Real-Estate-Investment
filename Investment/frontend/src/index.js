import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import "bootstrap/dist/css/bootstrap.min.css";
import "bootstrap-icons/font/bootstrap-icons.css";

import AdminLayout from "./layout/AdminLayout";
import AdminDashboard from "./pages/AdminDashboard";
import ProjectsPage from "./pages/ProjectsPage";
import UnitsPage from "./pages/UnitsPage";
import LeadsPage from "./pages/LeadsPages";
import InvestorsPage from "./pages/InvestorsPage";
import InvestmentsPage from "./pages/InvestmentsPage";
import DistributionsPage from "./pages/DistributionsPage";
import DocumentsPage from "./pages/DocumentsPage";
import ReservationsPage from "./pages/ReservationsPage";
import SalesPage from "./pages/SalesPage";
import UnitTypesPage from "./pages/UnitTypesPage";
import PhasesPage from "./pages/PhasesPage";
import MetricsPage from "./pages/MetricsPage";

const root = ReactDOM.createRoot(document.getElementById("root"));

root.render(
  <BrowserRouter>
    <Routes>
      <Route path="/" element={<AdminLayout />}>
        {/* Dashboard */}
        <Route index element={<AdminDashboard />} />

        {/* All entity pages */}
        <Route path="projects" element={<ProjectsPage />} />
        <Route path="units" element={<UnitsPage />} />
        <Route path="leads" element={<LeadsPage />} />
        <Route path="investors" element={<InvestorsPage />} />
        <Route path="investments" element={<InvestmentsPage />} />
        <Route path="distributions" element={<DistributionsPage />} />
        <Route path="documents" element={<DocumentsPage />} />
        <Route path="reservations" element={<ReservationsPage />} />
        <Route path="sales" element={<SalesPage />} />
        <Route path="unit-types" element={<UnitTypesPage />} />
        <Route path="phases" element={<PhasesPage />} />
        <Route path="metrics" element={<MetricsPage />} />
      </Route>

      {/* Fallback 404 */}
      <Route path="*" element={<h1 className="text-center mt-5">404 — Page Not Found</h1>} />
    </Routes>
  </BrowserRouter>
);
