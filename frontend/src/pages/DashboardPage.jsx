import { ArrowRight, Clock3, FilePlus2, ShieldCheck } from "lucide-react";
import { Link } from "react-router-dom";

export default function DashboardPage() {
  return (
    <div className="page-wrap">
      <div className="page-heading"><div><div className="eyebrow">YOUR WORKSPACE</div><h1>Good work starts with good data.</h1><p>Upload a report to extract, verify, and review its lab values.</p></div><Link className="button primary" to="/diseases"><FilePlus2 size={17} /> New screening</Link></div>
      <div className="dashboard-grid">
        <Link to="/diseases" className="action-card"><span className="action-icon blue-icon"><FilePlus2 /></span><h2>Start a new screening</h2><p>Select a finding from the seed database, then upload a lab report for extraction.</p><span className="card-link">Start now <ArrowRight size={15} /></span></Link>
        <Link to="/history" className="action-card"><span className="action-icon mint-icon"><Clock3 /></span><h2>Report history</h2><p>Review reports previously uploaded in this local workspace.</p><span className="card-link">Browse history <ArrowRight size={15} /></span></Link>
      </div>
      <div className="notice-card"><ShieldCheck size={20} /><div><strong>Human verification is required</strong><p>OCR results can be incomplete or incorrect. Verify values against the original lab report. Screening provides preliminary laboratory-reference support, not a diagnosis.</p></div></div>
    </div>
  );
}
