import { Navigate, Outlet, Route, Routes, useLocation } from "react-router-dom";
import { useAuth } from "./context/AuthContext";
import MainLayout from "./layouts/MainLayout";
import AnalysisResultsPage from "./pages/AnalysisResultsPage";
import SeedCatalogPage from "./pages/SeedCatalogPage";
import DashboardPage from "./pages/DashboardPage";
import DiseaseSelectionPage from "./pages/DiseaseSelectionPage";
import ExtractedReviewPage from "./pages/ExtractedReviewPage";
import HistoryPage from "./pages/HistoryPage";
import LandingPage from "./pages/LandingPage";
import LoginPage from "./pages/LoginPage";
import ReportDetailsPage from "./pages/ReportDetailsPage";
import UploadReportPage from "./pages/UploadReportPage";

function RequireSession() {
  const { user } = useAuth();
  const location = useLocation();

  if (!user) {
    return <Navigate to="/login" replace state={{ from: location }} />;
  }
  return <Outlet />;
}

export default function App() {
  const { user } = useAuth();

  return (
    <Routes>
      <Route
        path="/login"
        element={user ? <Navigate to="/dashboard" replace /> : <LoginPage />}
      />
      <Route element={<RequireSession />}>
        <Route element={<MainLayout />}>
          <Route index element={<LandingPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
          <Route path="/catalog" element={<SeedCatalogPage />} />
          <Route path="/diseases" element={<DiseaseSelectionPage />} />
          <Route path="/upload" element={<UploadReportPage />} />
          <Route path="/reports/:reportId/review" element={<ExtractedReviewPage />} />
          <Route path="/reports/:reportId/results" element={<AnalysisResultsPage />} />
          <Route path="/reports/:reportId" element={<ReportDetailsPage />} />
          <Route path="/history" element={<HistoryPage />} />
        </Route>
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
