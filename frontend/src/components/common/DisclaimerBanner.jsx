import { Info } from "lucide-react";

export default function DisclaimerBanner() {
  return (
    <div className="disclaimer">
      <Info size={17} />
      <span>For workflow demonstration only. OCR may be inaccurate; verify every result. This tool does not diagnose or replace a clinician.</span>
    </div>
  );
}
