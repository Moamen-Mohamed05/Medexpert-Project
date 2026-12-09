import { ShieldAlert } from "lucide-react";
import StatusBadge from "../common/StatusBadge";
import MissingTestsList from "./MissingTestsList";

export default function DiseaseResultCard({ analysis, disease, diseaseResult }) {
  const result = diseaseResult || analysis.result || {};
  const isSwiProlog = result.engine_mode === "swi-prolog";
  const riskLevel = result.risk_level || "incomplete_data";
  const riskTone = {
    normal: "green",
    borderline: "amber",
    elevated: "red",
    incomplete_data: "amber",
  }[riskLevel] || "blue";

  return (
    <section className="result-card result-card-fill">
      <div className="result-card-top"><div className="result-symbol"><ShieldAlert size={23} /></div><StatusBadge tone={isSwiProlog ? "green" : "amber"}>{isSwiProlog ? "SWI-Prolog Expert Screening" : "Mock workflow"}</StatusBadge></div>
      <div className="mock-label">{analysis.engine_label}</div>
      <h2>{disease?.name || result.disease_name || "Screening workflow"}</h2>
      <div className="screening-risk"><span>Preliminary risk level</span><StatusBadge tone={riskTone}>{riskLevel.replaceAll("_", " ")}</StatusBadge></div>
      <p className="screening-summary">{result.summary || result.message || "No screening summary is available."}</p>
      {result.abnormal_markers?.length > 0 && (
        <div className="screening-section">
          <h3>Abnormal laboratory markers</h3>
          <div className="screening-marker-list">
            {result.abnormal_markers.map((marker, index) => (
              <div className="screening-marker" key={`${marker.test_code}-${index}`}>
                <div><strong>{marker.test_name}</strong><small>{marker.test_code}</small></div>
                <span>{marker.value} {marker.unit}</span>
                <StatusBadge tone={marker.flag === "normal" ? "green" : "red"}>{marker.flag}</StatusBadge>
                <small className="marker-range">Reference: {marker.reference_range}</small>
              </div>
            ))}
          </div>
        </div>
      )}
      {result.triggered_rules?.length > 0 && (
        <div className="screening-section">
          <h3>Triggered screening rules</h3>
          <div className="screening-rule-list">
            {result.triggered_rules.map((rule) => (
              <article className="screening-rule" key={rule.rule_id}>
                <strong>{rule.rule_id.replaceAll("_", " ")}</strong>
                <p>{rule.description}</p>
                {rule.evidence?.length > 0 && <ul>{rule.evidence.map((item, index) => <li key={`${rule.rule_id}-${index}`}>{item}</li>)}</ul>}
              </article>
            ))}
          </div>
        </div>
      )}
      <div className="screening-section">
        <h3>Required-test coverage</h3>
        <p className="coverage-total">
          {Math.max(
            (disease?.required_test_codes || []).length - (result.missing_test_codes || []).length,
            0,
          )} / {(disease?.required_test_codes || []).length} required tests verified
        </p>
        <MissingTestsList result={result} />
      </div>
      <p className="screening-disclaimer">{result.disclaimer || "Preliminary laboratory screening support only; this is not a diagnosis. Review results with a qualified clinician."}</p>
    </section>
  );
}
