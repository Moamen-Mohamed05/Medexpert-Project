import { ArrowRight, Clock3, FileText, Plus, Search, X } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import SearchHighlight from "../components/common/SearchHighlight";
import StatusBadge from "../components/common/StatusBadge";
import { getDiseases, getReports } from "../services/apiClient";

const tone = { analyzed_prolog: "green", analyzed_mock: "amber", needs_review: "green", no_rows_found: "amber", failed: "red" };

export default function HistoryPage() {
  const [reports, setReports] = useState([]);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [diseaseCatalog, setDiseaseCatalog] = useState([]);
  useEffect(() => {
    getReports()
      .then(setReports)
      .catch(() => setError("Could not load report history. Is the API running?"))
      .finally(() => setLoading(false));
    getDiseases()
      .then(setDiseaseCatalog)
      .catch(() => setError("Report condition names could not be loaded."));
  }, []);
  const diseaseNames = new Map(diseaseCatalog.map((disease) => [disease.code, disease.name]));
  function reportConditions(report) {
    const codes = report.disease_codes?.length
      ? report.disease_codes
      : report.disease_code ? [report.disease_code] : [];
    return codes.map((code) => diseaseNames.get(code) || code);
  }
  const filteredReports = reports.filter((report) =>
    `${report.original_filename} ${report.id} ${report.status} ${reportConditions(report).join(" ")}`
      .toLowerCase()
      .includes(query.trim().toLowerCase()),
  );
  return (
    <div className="page-wrap">
      <div className="page-heading"><div><div className="eyebrow">LOCAL WORKSPACE</div><h1>Report history</h1><p>Your uploaded reports and their review status.</p></div><Link className="button primary" to="/diseases"><Plus size={16} /> New report</Link></div>
      {error && <div className="inline-error">{error}</div>}
      <label className="catalog-search history-search">
        <Search size={17} aria-hidden="true" />
        <input
          aria-label="Search report history"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Search reports by filename, number, or status"
        />
        {query && <button className="clear-search" type="button" onClick={() => setQuery("")} aria-label="Clear report search"><X size={15} /></button>}
      </label>
      {!loading && !error && <p className="catalog-count">{filteredReports.length} of {reports.length} reports</p>}
      <section className="panel history-panel">
        {loading ? <div className="loading-card loading-state"><span className="spinner" /> Loading report history…</div>
          : filteredReports.length ? <div className="history-table"><div className="history-head"><span>REPORT</span><span>UPLOADED</span><span>ROWS</span><span>STATUS</span><span></span></div>{filteredReports.map((item) => <Link className="history-row" to={item.status.startsWith("analyzed_") ? `/reports/${item.id}/results` : `/reports/${item.id}/review`} key={item.id}><span className="history-file"><span className="file-icon"><FileText size={17} /></span><span><b><SearchHighlight text={item.original_filename} query={query} /></b><small>Report #{item.id}</small><small className="history-conditions">{reportConditions(item).length ? reportConditions(item).join(", ") : "No conditions selected"}</small></span></span><span>{new Date(item.created_at).toLocaleDateString()}</span><span>{item.tests.length} tests</span><span><StatusBadge tone={tone[item.status] || "blue"}>{item.status.replaceAll("_", " ")}</StatusBadge></span><ArrowRight size={17} /></Link>)}</div>
            : query ? <div className="empty-history"><span className="empty-icon"><Search size={24} /></span><h2>No matching reports</h2><p>Try another filename, report number, or status.</p><button className="button secondary" type="button" onClick={() => setQuery("")}>Clear search</button></div>
              : <div className="empty-history"><span className="empty-icon"><Clock3 size={24} /></span><h2>No reports yet</h2><p>Uploaded lab reports will appear here.</p><Link className="button primary" to="/diseases">Start a screening <ArrowRight size={16} /></Link></div>}
      </section>
    </div>
  );
}
