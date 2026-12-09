import { ScanLine } from "lucide-react";

export default function OcrStatusBanner({ status }) {
  return (
    <div className="ocr-status">
      <span className="ocr-icon"><ScanLine size={20} /></span>
      <div><strong>Document extraction complete</strong><small>{status === "no_rows_found" ? "No lab rows were recognized. Add rows manually or upload a clearer file." : "Check the extracted values against the original report before continuing."}</small></div>
      <span className="status-badge green">{status === "no_rows_found" ? "Review needed" : "Ready to review"}</span>
    </div>
  );
}
