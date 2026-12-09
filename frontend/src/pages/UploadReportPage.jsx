import { ArrowLeft, ArrowRight, LockKeyhole } from "lucide-react";
import { useState } from "react";
import { Link, Navigate, useNavigate } from "react-router-dom";
import DropzoneUploader from "../components/upload/DropzoneUploader";
import WorkflowSteps from "../components/common/WorkflowSteps";
import { useScreening } from "../context/ScreeningContext";
import { runOcr, uploadReport } from "../services/apiClient";

export default function UploadReportPage() {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const { selectedDiseases, patientSex, setReport } = useScreening();
  const navigate = useNavigate();
  async function handleFile(file) {
    if (!file) return;
    setError("");
    setBusy(true);
    try {
      const report = await uploadReport(
        file,
        selectedDiseases.map((disease) => disease.code),
        patientSex,
      );
      setReport(report);
      const extracted = await runOcr(report.id);
      setReport(extracted);
      navigate(`/reports/${report.id}/review`);
    } catch (reason) {
      setError(reason.response?.data?.detail || "Upload or OCR failed. Check the API connection and try again.");
    } finally {
      setBusy(false);
    }
  }
  if (!selectedDiseases.length || !patientSex) {
    return <Navigate to="/diseases" replace state={{ returnTo: "/upload" }} />;
  }
  return (
    <div className="page-wrap narrow">
      <WorkflowSteps currentStep={2} />
      <div className="page-heading compact"><div><div className="eyebrow">UPLOAD REPORT</div><h1>Add a laboratory report</h1><p>Conditions: <strong>{selectedDiseases.map((disease) => disease.name).join(", ")}</strong></p><p>Biological sex: <strong>{patientSex === "male" ? "Male" : "Female"}</strong></p></div></div>
      <DropzoneUploader onFile={handleFile} busy={busy} />
      {error && <div className="inline-error">{error}</div>}
      <div className="privacy-note"><LockKeyhole size={17} /><span><b>Your report stays local.</b> Files are stored privately on this machine and are not served as public static files.</span></div>
      <div className="page-actions"><Link className="button plain" to="/diseases"><ArrowLeft size={15} /> Back</Link></div>
    </div>
  );
}
