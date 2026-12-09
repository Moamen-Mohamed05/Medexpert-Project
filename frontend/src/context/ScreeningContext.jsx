import { createContext, useContext, useState } from "react";

const ScreeningContext = createContext(null);

export function ScreeningProvider({ children }) {
  const [selectedDiseases, setSelectedDiseases] = useState([]);
  const [patientSex, setPatientSex] = useState("");
  const [report, setReport] = useState(null);
  const [analysis, setAnalysis] = useState(null);
  const disease = selectedDiseases[0] || null;
  function setDisease(value) {
    setSelectedDiseases(value ? [value] : []);
  }
  return (
    <ScreeningContext.Provider
      value={{
        disease,
        setDisease,
        selectedDiseases,
        setSelectedDiseases,
        patientSex,
        setPatientSex,
        report,
        setReport,
        analysis,
        setAnalysis,
      }}
    >
      {children}
    </ScreeningContext.Provider>
  );
}

export function useScreening() {
  const context = useContext(ScreeningContext);
  if (!context) throw new Error("useScreening must be used within ScreeningProvider");
  return context;
}
