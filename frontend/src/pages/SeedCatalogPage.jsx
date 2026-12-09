import { Search } from "lucide-react";
import { useEffect, useMemo, useState } from "react";
import { getSeedCatalog } from "../services/apiClient";

export default function SeedCatalogPage() {
  const [groups, setGroups] = useState([]);
  const [query, setQuery] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getSeedCatalog()
      .then(setGroups)
      .catch(() => setError("Could not load the seed catalog. Is the API running?"))
      .finally(() => setLoading(false));
  }, []);

  const filteredGroups = useMemo(() => {
    const search = query.trim().toLowerCase();
    if (!search) return groups;
    return groups
      .map((group) => {
        const testMatches = `${group.test_code} ${group.test_name}`
          .toLowerCase()
          .includes(search);
        return {
          ...group,
          findings: testMatches
            ? group.findings
            : group.findings.filter((finding) =>
                `${finding.code} ${finding.name} ${finding.direction} ${finding.sex || ""}`
                  .toLowerCase()
                  .includes(search),
              ),
        };
      })
      .filter((group) => group.findings.length);
  }, [groups, query]);

  const findingCount = filteredGroups.reduce(
    (total, group) => total + group.findings.length,
    0,
  );

  return (
    <div className="page-wrap">
      <div className="page-heading">
        <div>
          <div className="eyebrow">REFERENCE CATALOG</div>
          <h1>Seed findings by lab test</h1>
          <p>Browse the reference entries loaded from the Prolog seed file.</p>
        </div>
      </div>
      <div className="catalog-notice">
        These seed ranges are shown for catalog browsing only. They are not medical
        advice, diagnoses, or the output of the analysis workflow.
      </div>
      {error && <div className="inline-error">{error}</div>}
      <label className="catalog-search">
        <Search size={17} aria-hidden="true" />
        <input
          aria-label="Search seed findings"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Search a test, finding, or code"
        />
      </label>
      {!loading && !error && (
        <p className="catalog-count">
          Showing {findingCount} findings across {filteredGroups.length} tests
        </p>
      )}
      {loading && <div className="loading-card">Loading seed catalog…</div>}
      {!loading && !error && !filteredGroups.length && (
        <div className="loading-card">No matching seed findings.</div>
      )}
      <div className="catalog-groups">
        {filteredGroups.map((group) => (
          <details className="catalog-test" key={group.test_code}>
            <summary>
              <span>
                <strong>{group.test_name}</strong>
                <small>{group.test_code}</small>
              </span>
              <span className="catalog-test-count">
                {group.findings.length} findings · {group.unit}
              </span>
            </summary>
            <div className="table-scroll">
              <table className="lab-table catalog-table">
                <thead>
                  <tr>
                    <th>Finding code</th>
                    <th>Direction</th>
                    <th>Seed range</th>
                    <th>Sex</th>
                  </tr>
                </thead>
                <tbody>
                  {group.findings.map((finding, index) => (
                    <tr key={`${finding.code}-${finding.sex || "all"}-${index}`}>
                      <td>
                        {finding.name}
                        <small className="test-code">{finding.code}</small>
                      </td>
                      <td>{finding.direction}</td>
                      <td>
                        {finding.low}–{finding.high} {group.unit}
                      </td>
                      <td>{finding.sex || "Any"}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </details>
        ))}
      </div>
    </div>
  );
}
