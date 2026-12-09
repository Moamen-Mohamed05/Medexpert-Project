import { ArrowRight, FileCheck2, ScanLine, ShieldCheck } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { getTests } from "../services/apiClient";

export default function LandingPage() {
  const [tests, setTests] = useState(null);
  const [catalogError, setCatalogError] = useState("");
  useEffect(() => {
    getTests()
      .then(setTests)
      .catch(() => {
        setCatalogError("Catalog data is unavailable.");
        setTests([]);
      });
  }, []);

  return (
    <div className="landing">
      <section className="hero">
        <div className="hero-copy">
          <div className="eyebrow"><span className="live-dot" /> LAB REPORT WORKSPACE</div>
          <h1>From lab report<br />to <span>verified data.</span></h1>
          <p>Extract laboratory values, review every result, and preview a seed-catalog screening workflow. Built for careful human verification.</p>
          <div className="hero-actions"><Link className="button primary" to="/diseases">Start a screening <ArrowRight size={17} /></Link><Link className="button plain" to="/history">View report history</Link></div>
          <div className="hero-proof"><span><ShieldCheck size={16} /> Private local storage</span><span><FileCheck2 size={16} /> Human-verified rows</span></div>
        </div>
        <div className="hero-visual">
          <div className="visual-glow" />
          <div className="preview-sheet">
            <div className="sheet-heading"><div><small>LABORATORY REPORT</small><strong>Seed catalog preview</strong></div><div className="sheet-stamp">{tests === null ? "LOADING" : tests.length ? "LIVE" : "OFFLINE"}</div></div>
            <div className="sheet-meta"><span>Catalog data</span><span>Loaded from database</span></div>
            <div className="sheet-line head"><span>TEST</span><span>RESULT</span><span>UNIT</span></div>
            {tests === null ? <div className="sheet-line"><span>Loading catalog…</span><b>—</b><span> </span></div> : tests.length ? tests.slice(0, 3).map((test) => <div className="sheet-line" key={test.test_code}><span>{test.name}</span><b>—</b><span>{test.supported_units[0] || ""}</span></div>) : <div className="sheet-line"><span>{catalogError || "No catalog tests available."}</span><b>—</b><span> </span></div>}
            <div className="scan-callout"><span className="callout-icon"><ScanLine size={17} /></span><span><b>Human review built in</b><small>Confirm extracted data before proceeding</small></span><span className="callout-check">✓</span></div>
          </div>
          <div className="floating-chip"><span className="live-dot" /> OCR ready</div>
        </div>
      </section>
      <section className="feature-strip"><div><b>01</b><span><strong>Upload securely</strong><small>PDF, JPEG or PNG</small></span></div><div><b>02</b><span><strong>Review extraction</strong><small>Verify each value</small></span></div><div><b>03</b><span><strong>Preview workflow</strong><small>No diagnosis or thresholds</small></span></div></section>
    </div>
  );
}
