import React, { useEffect, useState } from "react";
import { api } from "../api";

export default function InvestorList() {
  const [investors, setInvestors] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.listInvestors()
      .then((data) => {
        // handle paginated vs. non-paginated
        setInvestors(Array.isArray(data) ? data : data.results || []);

      })
      .catch((err) => console.error("Error loading investors:", err))
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <p>Loading...</p>;

  return (
    <div>
      <h2>Investors</h2>
      {investors.length === 0 ? (
        <p>No investors found.</p>
      ) : (
        <ul>
          {investors.map((inv) => (
            <li key={inv.id}>
              {inv.entity_name || inv.user} — {inv.contact_email}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
