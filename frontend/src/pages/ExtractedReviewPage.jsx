import { ArrowLeft, ArrowRight, FileText } from "lucide-react";
import { useCallback, useEffect, useMemo, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import OcrStatusBanner from "../components/upload/OcrStatusBanner";
import EditableLabTable from "../components/review/EditableLabTable";
import PatientContextForm from "../components/review/PatientContextForm";
import WorkflowSteps from "../components/common/WorkflowSteps";
import { useScreening } from "../context/ScreeningContext";
import { getDiseases, getReport } from "../services/apiClient";

export default function ExtractedReviewPage() {
  const { reportId } = useParams();
  const [report, setReportLocal] = useState(null);
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);
  const [dirtyRows, setDirtyRows] = useState([]);
  const {
    setReport,
    selectedDiseases,
    setSelectedDiseases,
    setPatientSex,
  } = useScreening();
  const navigate = useNavigate();
  const refresh = useCallback(async () => {
    try {
      const data = await getReport(reportId);
      setReportLocal(data);
      setReport(data);
    } catch (reason) {
      setError(reason.response?.data?.detail || "Unable to load this report.");
    }
  }, [reportId, setReport]);
  const onDirtyChange = useCallback((rowId, dirty) => {
    setDirtyRows((current) => {
      if (dirty) return current.includes(rowId) ? current : [...current, rowId];
      return current.filter((id) => id !== rowId);
    });
  }, []);
  useEffect(() => { refresh(); }, [refresh]);
  const reportDiseaseCodes = report?.disease_codes?.length
    ? report.disease_codes
    : report?.disease_code ? [report.disease_code] : [];
  const activeDiseaseCodes = reportDiseaseCodes.length
    ? reportDiseaseCodes
    : selectedDiseases.map((item) => item.code);
  const reportDiseaseKey = reportDiseaseCodes.join("|");
  const selectedCodesMatchReport = reportDiseaseCodes.length === selectedDiseases.length
    && reportDiseaseCodes.every((code) => selectedDiseases.some((item) => item.code === code));
  useEffect(() => {
    if (!report) return;
    if (report.patient_sex) setPatientSex(report.patient_sex);
    if (!reportDiseaseCodes.length) return;
    if (selectedCodesMatchReport) return;
    let active = true;
    getDiseases()
      .then((catalog) => {
        if (active) {
          setSelectedDiseases(catalog.filter((item) => reportDiseaseCodes.includes(item.code)));
        }
      })
      .catch((reason) => {
        if (active) setError(reason.response?.data?.detail || "Unable to load selected condition details.");
      });
    return () => { active = false; };
  }, [reportDiseaseKey, report?.patient_sex, selectedCodesMatchReport, setPatientSex, setSelectedDiseases]);
  const conditions = selectedDiseases.filter((item) => activeDiseaseCodes.includes(item.code));
  const coverageRows = useMemo(() => {
    const coverage = new Map();
    for (const condition of conditions) {
      for (const testCode of condition.required_test_codes || []) {
        const row = coverage.get(testCode) || { testCode, conditions: [] };
        row.conditions.push(condition.name);
        coverage.set(testCode, row);
      }
    }
    const verifiedCodes = new Set(
      (report?.tests || []).filter((row) => row.verified && row.test_code).map((row) => row.test_code),
    );
    return [...coverage.values()].map((row) => ({
      ...row,
      verified: verifiedCodes.has(row.testCode),
    }));
  }, [conditions, report?.tests]);
  if (error) return <div className="page-wrap"><div className="inline-error">{error}</div></div>;
  if (!report) return <div className="page-wrap"><div className="loading-card loading-state"><span className="spinner" /> Loading extracted report…</div></div>;
  const allVerified = report.tests.length > 0 && report.tests.every((row) => row.verified === true);
  const hasUnsavedChanges = dirtyRows.length > 0;
  function previewScreening() {
    if (selectedDiseases.length || report.disease_code || report.disease_codes?.length) {
      navigate(`/reports/${report.id}/results`);
    } else {
      navigate("/diseases", {
        state: { returnTo: `/reports/${report.id}/review` },
      });
    }
  }
  return (
    <div className="page-wrap">
      <WorkflowSteps currentStep={3} />
      <div className="page-heading"><div><div className="eyebrow">OCR REVIEW</div><h1>Verify extracted values</h1><p>Check each value against the source document and mark accurate rows as verified.</p><p>Biological sex: <strong>{report.patient_sex === "male" ? "Male" : report.patient_sex === "female" ? "Female" : "Not provided"}</strong></p><p>Conditions: <strong>{conditions.map((item) => item.name).join(", ") || "Select conditions before screening"}</strong></p></div><div className="file-chip"><FileText size={17} /><span>{report.original_filename}</span></div></div>
      <OcrStatusBanner status={report.status} />
      {conditions.length > 0 && (
        <section className="panel combined-coverage">
          <div className="section-title"><div><h3>Combined required-test coverage</h3><p>Tests are deduplicated across all selected conditions.</p></div><span className="row-count">{coverageRows.filter((row) => row.verified).length}/{coverageRows.length} verified</span></div>
          <div className="coverage-list">
            {coverageRows.map((row) => (
              <div className={`coverage-row ${row.verified ? "covered" : "uncovered"}`} key={row.testCode}>
                <span><strong>{row.testCode.replaceAll("_", " ")}</strong><small>Required for {row.conditions.join(", ")}</small></span>
                <span className={`coverage-state ${row.verified ? "complete" : ""}`}>{row.verified ? "Verified" : "Missing"}</span>
              </div>
            ))}
            {!coverageRows.length && <p className="helper-text">No required tests are mapped for these conditions.</p>}
          </div>
        </section>
      )}
      <EditableLabTable report={report} onChange={refresh} onSavingChange={setSaving} onDirtyChange={onDirtyChange} />
      <PatientContextForm />
      <div className="page-actions"><Link className="button plain" to="/upload"><ArrowLeft size={15} /> New upload</Link><button className="button primary" disabled={!allVerified || saving || hasUnsavedChanges} onClick={previewScreening}>Preview screening <ArrowRight size={16} /></button></div>
      {!allVerified && report.tests.length > 0 && <p className="helper-text right">Verify every row before continuing.</p>}
      {hasUnsavedChanges && <p className="helper-text right">Save edited rows before running screening.</p>}
      {allVerified && !selectedDiseases.length && !report.disease_code && !report.disease_codes?.length && <p className="helper-text right">Choose a workflow before previewing this report.</p>}
    </div>
  );
}
