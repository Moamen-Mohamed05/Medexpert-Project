import { ArrowLeft, History } from "lucide-react";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import DiseaseResultCard from "../components/results/DiseaseResultCard";
import WorkflowSteps from "../components/common/WorkflowSteps";
import { useScreening } from "../context/ScreeningContext";
import { getAnalysis, getDiseases, getReport, runAnalysis } from "../services/apiClient";

export default function AnalysisResultsPage() {
  const { reportId } = useParams();
  const {
    selectedDiseases,
    setSelectedDiseases,
    patientSex,
    setPatientSex,
    report,
    analysis,
    setAnalysis,
    setReport,
  } = useScreening();
  const [diseaseCatalog, setDiseaseCatalog] = useState([]);
  const [error, setError] = useState("");
  useEffect(() => {
    let active = true;
    async function load() {
      try {
        setAnalysis(null);
        const fresh = await getReport(reportId);
        if (!active) return;
        setReport(fresh);
        const catalog = await getDiseases();
        if (!active) return;
        setDiseaseCatalog(catalog);
        const codes = fresh.disease_codes?.length
          ? fresh.disease_codes
          : fresh.disease_code
            ? [fresh.disease_code]
            : selectedDiseases.map((item) => item.code);
        const selected = catalog.filter((item) => codes.includes(item.code));
        if (!selected.length) {
          setError("Choose at least one screening condition before running the analysis.");
          return;
        }
        setSelectedDiseases(selected);
        const selectedSex = fresh.patient_sex || patientSex || null;
        if (fresh.patient_sex) setPatientSex(fresh.patient_sex);
        if (fresh.status === "analyzed_mock" || fresh.status === "analyzed_prolog") {
          const result = await getAnalysis(reportId);
          if (active) setAnalysis(result);
          return;
        }
        const result = await runAnalysis(reportId, codes, selectedSex);
        if (active) setAnalysis(result);
      } catch (reason) {
        setError(reason.response?.data?.detail || "Unable to run the screening analysis.");
      }
    }
    load();
    return () => { active = false; };
  }, [reportId, setAnalysis, setPatientSex, setReport, setSelectedDiseases]);
  if (error) return <div className="page-wrap"><div className="inline-error">{error}</div><Link className="button plain" to="/diseases">Choose workflow</Link></div>;
  if (!analysis) return <div className="page-wrap"><div className="loading-card loading-state"><span className="spinner" /> Running SWI-Prolog screening…<span className="skeleton-line" /></div></div>;
  const diseaseResults = analysis.result.disease_results?.length
    ? analysis.result.disease_results
    : [analysis.result];
  const selectedSex = analysis.result.patient_sex || report?.patient_sex || patientSex;
  return (
    <div className="page-wrap results-page">
      <WorkflowSteps currentStep={4} />
      <div className="page-heading compact"><div><div className="eyebrow">SCREENING RESULTS · REPORT #{report?.id || reportId}</div><h1>Preliminary screening</h1><p>Only verified rows were included in this laboratory-reference review.</p></div></div>
      <section className="panel result-summary">
        <strong>{analysis.result.screened_count || diseaseResults.length} conditions screened</strong>
        <span>Biological sex: <b>{selectedSex === "male" ? "Male" : selectedSex === "female" ? "Female" : "Not provided"}</b></span>
      </section>
      <div className={`disease-result-list ${diseaseResults.length === 1 ? "single-result" : ""}`}>
        {diseaseResults.map((diseaseResult) => (
          <DiseaseResultCard
            key={diseaseResult.disease_code}
            analysis={analysis}
            diseaseResult={diseaseResult}
            disease={diseaseCatalog.find((item) => item.code === diseaseResult.disease_code)
              || selectedDiseases.find((item) => item.code === diseaseResult.disease_code)}
          />
        ))}
      </div>
      <section className="panel result-detail"><div className="result-stat"><b>{analysis.result.verified_row_count ?? 0}</b><span>verified rows included</span></div></section>
      <div className="page-actions"><Link className="button plain" to={`/reports/${reportId}/review`}><ArrowLeft size={15} /> Back to verification</Link><Link className="button primary" to="/history">Report history <History size={16} /></Link></div>
    </div>
  );
}
