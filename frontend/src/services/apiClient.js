import axios from "axios";

const api = axios.create({
  baseURL:
    import.meta.env.VITE_API_URL ||
    import.meta.env.VITE_API_BASE_URL ||
    "http://127.0.0.1:8000/api/v1",
});

export async function getDiseases() {
  return (await api.get("/diseases")).data;
}

export async function getTests() {
  return (await api.get("/tests")).data;
}

export async function getSeedCatalog() {
  return (await api.get("/catalog")).data;
}

export async function uploadReport(file, diseaseSelection, patientSex) {
  const body = new FormData();
  body.append("file", file);
  if (Array.isArray(diseaseSelection)) {
    if (diseaseSelection.length) {
      body.append("disease_codes", JSON.stringify(diseaseSelection));
      body.append("disease_code", diseaseSelection[0]);
    }
  } else if (diseaseSelection) {
    body.append("disease_code", diseaseSelection);
  }
  if (patientSex) body.append("patient_sex", patientSex);
  return (await api.post("/reports", body)).data;
}

export async function runOcr(reportId) {
  return (await api.post(`/reports/${reportId}/ocr`)).data;
}

export async function getReport(reportId) {
  return (await api.get(`/reports/${reportId}`)).data;
}

export async function getReports() {
  return (await api.get("/reports")).data;
}

export async function updateTest(reportId, testId, values) {
  return (await api.patch(`/reports/${reportId}/tests/${testId}`, values)).data;
}

export async function addTest(reportId, values) {
  return (await api.post(`/reports/${reportId}/tests`, values)).data;
}

export async function deleteTest(reportId, testId) {
  return api.delete(`/reports/${reportId}/tests/${testId}`);
}

export async function runAnalysis(reportId, diseaseSelection, patientSex) {
  const payload = Array.isArray(diseaseSelection)
    ? {
        disease_codes: diseaseSelection,
        disease_code: diseaseSelection[0],
      }
    : { disease_code: diseaseSelection };
  if (patientSex) payload.patient_sex = patientSex;
  return (await api.post(`/reports/${reportId}/analysis`, payload)).data;
}

export async function getAnalysis(reportId) {
  return (await api.get(`/reports/${reportId}/analysis`)).data;
}
