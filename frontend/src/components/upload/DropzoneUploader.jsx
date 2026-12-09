import { useRef, useState } from "react";
import { FileImage, FileText, LoaderCircle, UploadCloud } from "lucide-react";

export default function DropzoneUploader({ onFile, busy }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);
  const [selectedFile, setSelectedFile] = useState(null);
  const [validationError, setValidationError] = useState("");
  function choose(file) {
    if (!file) return;
    setSelectedFile(file);
    if (file.size > 15 * 1024 * 1024) {
      setValidationError("This file exceeds the 15 MB upload limit.");
      return;
    }
    setValidationError("");
    onFile(file);
  }
  return (
    <div
      className={`dropzone ${dragging ? "dragging" : ""} ${busy ? "busy" : ""}`}
      role="region"
      aria-label="Upload laboratory report"
      onDragOver={(event) => { event.preventDefault(); setDragging(true); }}
      onDragLeave={() => setDragging(false)}
      onDrop={(event) => { event.preventDefault(); setDragging(false); choose(event.dataTransfer.files[0]); }}
    >
      <input
        ref={inputRef}
        type="file"
        hidden
        onChange={(event) => {
          const file = event.target.files[0];
          event.target.value = "";
          choose(file);
        }}
      />
      <div className="upload-icon">{busy ? <LoaderCircle className="spinner-icon" size={26} /> : <UploadCloud size={26} />}</div>
      <h3>{busy ? "Extracting your report" : "Drop your lab report here"}</h3>
      <p>{busy ? "Uploading the report and reading its text…" : "PDF or image in any supported format · up to 15 MB"}</p>
      <button className="button secondary" type="button" disabled={busy} onClick={() => inputRef.current?.click()}>
        {busy ? "Please wait…" : "Browse files"}
      </button>
      {selectedFile && <div className="file-preview"><FileText size={15} /><span>{selectedFile.name}</span><small>{(selectedFile.size / (1024 * 1024)).toFixed(2)} MB</small></div>}
      {validationError && <p className="upload-validation" role="alert">{validationError}</p>}
      <div className="file-types"><span><FileText size={14} /> PDF</span><span><FileImage size={14} /> JPEG, PNG, TIFF, BMP, GIF, WebP, ICO, JPEG 2000</span></div>
    </div>
  );
}
