// src/api.js
const API_BASE =
  process.env.REACT_APP_API_BASE || "http://localhost:8000/api";

const defaultOptions = {
  credentials: "include", // include cookies for Django session auth
  headers: {
    "Content-Type": "application/json",
    Accept: "application/json",
  },
};

async function fetchJson(path, opts = {}) {
  const url = path.startsWith("http") ? path : `${API_BASE}${path}`;
  const res = await fetch(url, { ...defaultOptions, ...opts });

  if (!res.ok) {
    const text = await res.text();
    console.error("API Error:", res.status, res.statusText, text);
    throw new Error(`${res.status} ${res.statusText}: ${text}`);
  }

  return res.json();
}

// ----------------------------
// ✅ API ENDPOINT SHORTCUTS
// ----------------------------
export const api = {
  // ----- LISTS -----
  listProjects: (qs = "") => fetchJson(`/projects/${qs}`),
  listPhases: (qs = "") => fetchJson(`/phases/${qs}`),
  listUnitTypes: (qs = "") => fetchJson(`/unit-types/${qs}`),
  listUnits: (qs = "") => fetchJson(`/units/${qs}`),
  listLeads: (qs = "") => fetchJson(`/leads/${qs}`),
  listReservations: (qs = "") => fetchJson(`/reservations/${qs}`),
  listSales: (qs = "") => fetchJson(`/sales/${qs}`),
  listInvestors: (qs = "") => fetchJson(`/investors/${qs}`),
  listInvestments: (qs = "") => fetchJson(`/investments/${qs}`),
  listDistributions: (qs = "") => fetchJson(`/distributions/${qs}`),
  listDocuments: (qs = "") => fetchJson(`/documents/${qs}`),
  listMetricSnapshots: (qs = "") => fetchJson(`/metrics/${qs}`),

  // ----- PROJECTS -----
  getProject: (id) => fetchJson(`/projects/${id}/`),
  createProject: (data) =>
    fetchJson(`/projects/`, { method: "POST", body: JSON.stringify(data) }),
  updateProject: (id, data) =>
    fetchJson(`/projects/${id}/`, { method: "PUT", body: JSON.stringify(data) }),
  deleteProject: (id) => fetchJson(`/projects/${id}/`, { method: "DELETE" }),

  // ----- UNITS -----
  getUnit: (id) => fetchJson(`/units/${id}/`),
  createUnit: (data) =>
    fetchJson(`/units/`, { method: "POST", body: JSON.stringify(data) }),
  updateUnit: (id, data) =>
    fetchJson(`/units/${id}/`, { method: "PUT", body: JSON.stringify(data) }),
  deleteUnit: (id) => fetchJson(`/units/${id}/`, { method: "DELETE" }),

  // ----- INVESTORS -----
  getInvestor: (id) => fetchJson(`/investors/${id}/`),
  getInvestorPortfolio: (id) => fetchJson(`/investors/${id}/portfolio/`),

  // ----- CUSTOM ENDPOINTS -----
  getKpis: () => fetchJson(`/kpis/`),
};
