import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import AdminLayout from "./layout/AdminLayout";

// Pages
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

export default function App() {
  return (
    <Router>
      <Routes>
        {/* ✅ This wildcard layout matches / and all subpaths */}
        <Route path="/*" element={<AdminLayout />}>
          <Route index element={<AdminDashboard />} />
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

        {/* Catch-all fallback */}
        <Route
          path="*"
          element={<h1 className="text-center mt-5">404 — Page Not Found</h1>}
        />
      </Routes>
    </Router>
  );
}
