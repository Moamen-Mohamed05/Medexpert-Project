import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getReport } from "../services/apiClient";

export default function ReportDetailsPage() {
  const { reportId } = useParams();
  const [report, setReport] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => { getReport(reportId).then(setReport).catch(() => setError("Unable to load report details.")); }, [reportId]);
  if (error) return <div className="page-wrap"><div className="inline-error">{error}</div></div>;
  if (!report) return <div className="page-wrap"><div className="loading-card">Loading report…</div></div>;
  return <div className="page-wrap"><div className="page-heading"><div><div className="eyebrow">REPORT #{report.id}</div><h1>{report.original_filename}</h1><p>{report.status.replaceAll("_", " ")} · {report.tests.length} extracted rows</p></div></div><div className="panel"><div className="table-scroll"><table className="lab-table"><thead><tr><th>Test</th><th>Value</th><th>Unit</th><th>Confidence</th><th>Verified</th></tr></thead><tbody>{report.tests.map((row) => <tr key={row.id}><td>{row.test_name}</td><td>{row.value ?? "—"}</td><td>{row.unit || "—"}</td><td>{row.confidence == null ? "Manual" : `${Math.round(row.confidence * 100)}%`}</td><td>{row.verified ? "Yes" : "No"}</td></tr>)}</tbody></table></div></div><div className="page-actions"><Link className="button plain" to="/history">Back to history</Link><Link className="button primary" to={`/reports/${report.id}/review`}>Open verification</Link></div></div>;
}
