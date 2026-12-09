import { ArrowRight, Check, Search, Stethoscope, X } from "lucide-react";
import { useEffect, useMemo, useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import SearchHighlight from "../components/common/SearchHighlight";
import WorkflowSteps from "../components/common/WorkflowSteps";
import { useScreening } from "../context/ScreeningContext";
import { getDiseases } from "../services/apiClient";

export default function DiseaseSelectionPage() {
  const [diseases, setDiseases] = useState([]);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const {
    selectedDiseases,
    setSelectedDiseases,
    patientSex,
    setPatientSex,
  } = useScreening();
  const location = useLocation();
  const navigate = useNavigate();

  useEffect(() => {
    getDiseases()
      .then(setDiseases)
      .catch(() => setError("Could not load seed diseases. Is the API running?"))
      .finally(() => setLoading(false));
  }, []);

  const filteredDiseases = useMemo(() => {
    const search = query.trim().toLowerCase();
    if (!search) return diseases;
    return diseases.filter((disease) =>
      `${disease.name} ${disease.code} ${disease.description} ${disease.required_test_codes.join(" ")}`
        .toLowerCase()
        .includes(search),
    );
  }, [diseases, query]);
  const visibleDiseases = filteredDiseases.slice(0, 100);

  const selectedCodes = new Set(selectedDiseases.map((disease) => disease.code));
  function toggleDisease(disease) {
    const next = selectedCodes.has(disease.code)
      ? selectedDiseases.filter((item) => item.code !== disease.code)
      : [...selectedDiseases, disease];
    setSelectedDiseases(next);
  }
  function removeDisease(code) {
    setSelectedDiseases(selectedDiseases.filter((item) => item.code !== code));
  }
  function continueFlow() {
    if (!selectedDiseases.length || !patientSex) return;
    navigate(location.state?.returnTo || "/upload");
  }
  return (
    <div className="page-wrap narrow">
      <WorkflowSteps currentStep={1} />
      <div className="page-heading compact"><div><div className="eyebrow">SEED DATABASE</div><h1>Select conditions to screen</h1><p>Select one or more catalog findings. Required test coverage is combined across your selections; this does not diagnose.</p></div></div>
      <fieldset className="sex-selector panel">
        <legend>Biological sex <span>Required for sex-aware reference ranges</span></legend>
        <div className="sex-choices">
          {["male", "female"].map((sex) => (
            <label className={`sex-choice ${patientSex === sex ? "selected" : ""}`} key={sex}>
              <input
                type="radio"
                name="patient-sex"
                value={sex}
                checked={patientSex === sex}
                onChange={() => setPatientSex(sex)}
              />
              <span>{sex === "male" ? "Male" : "Female"}</span>
            </label>
          ))}
        </div>
      </fieldset>
      <section className="selected-summary panel" aria-live="polite">
        <div><strong>Selected conditions</strong><span className="selection-count">{selectedDiseases.length}</span></div>
        {selectedDiseases.length
          ? <div className="selection-chips">{selectedDiseases.map((item) => (
              <span className="selection-chip" key={item.code}>
                {item.name}
                <button type="button" onClick={() => removeDisease(item.code)} aria-label={`Remove ${item.name}`}><X size={14} /></button>
              </span>
            ))}</div>
          : <p className="helper-text">Choose at least one condition below.</p>}
      </section>
      {error && <div className="inline-error">{error}</div>}
      <label className="catalog-search">
        <Search size={17} aria-hidden="true" />
        <input
          aria-label="Search seed diseases"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Search by disease finding, test, or code"
        />
      </label>
      {!loading && !error && (
        <p className="catalog-count">
          {query.trim()
            ? `Showing ${visibleDiseases.length} of ${filteredDiseases.length} matching findings`
            : `Showing first ${visibleDiseases.length} of ${diseases.length} findings; search to narrow the list`}
        </p>
      )}
      {!loading && !error && filteredDiseases.length === 0 && (
        <div className="loading-card">No seed findings match that search.</div>
      )}
      <div className="disease-options">
        {visibleDiseases.map((disease) => (
          <button
            key={disease.code}
            className={`disease-option ${selectedCodes.has(disease.code) ? "selected" : ""}`}
            onClick={() => toggleDisease(disease)}
            aria-pressed={selectedCodes.has(disease.code)}
          >
            <span className="disease-symbol"><Stethoscope size={20} /></span>
            <span className="disease-copy">
              <strong><SearchHighlight text={disease.name} query={query} /></strong>
              <small>{disease.description}</small>
              <em>Required test: {disease.required_test_codes.join(", ")}</em>
              <small className="test-code">{disease.code}</small>
            </span>
            <span className="radio-check">{selectedCodes.has(disease.code) && <Check size={15} />}</span>
          </button>
        ))}
      </div>
      {loading && <div className="loading-card loading-state"><span className="spinner" /> Loading seed diseases…</div>}
      <div className="page-actions"><Link className="button plain" to="/dashboard">Back</Link><button className="button primary" disabled={!selectedDiseases.length || !patientSex} onClick={continueFlow}>Continue to upload <ArrowRight size={16} /></button></div>
      {!patientSex && <p className="helper-text right">Select biological sex to continue.</p>}
    </div>
  );
}
