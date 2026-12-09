import { Check, Plus, Save, Trash2 } from "lucide-react";
import { useEffect, useState } from "react";
import { addTest, deleteTest, getTests, updateTest } from "../../services/apiClient";
import ConfidenceBadge from "./ConfidenceBadge";

export default function EditableLabTable({ report, onChange, onSavingChange, onDirtyChange }) {
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [tests, setTests] = useState([]);
  const [manualTestCode, setManualTestCode] = useState("");
  const [manualValue, setManualValue] = useState("");
  const [manualUnit, setManualUnit] = useState("");

  useEffect(() => {
    let active = true;
    getTests()
      .then((catalogTests) => {
        if (active) setTests(catalogTests);
      })
      .catch((reason) => {
        if (active) {
          setError(reason.response?.data?.detail || "Unable to load catalog tests and units.");
        }
      });
    return () => { active = false; };
  }, []);

  function setBusy(value) {
    setSaving(value);
    onSavingChange(value);
  }

  async function saveRow(row, values) {
    setBusy(true);
    setError("");
    try {
      await updateTest(report.id, row.id, values);
      onDirtyChange(row.id, false);
      await onChange();
      return true;
    } catch (reason) {
      setError(reason.response?.data?.detail || "Unable to save this row.");
      return false;
    } finally {
      setBusy(false);
    }
  }
  async function verifyRow(row, values, verified) {
    setBusy(true);
    setError("");
    try {
      if (verified && (!values.test_code || values.value === null)) {
        setError("Choose a catalog test and enter a numeric result before verifying this row.");
        return false;
      }
      await updateTest(report.id, row.id, { ...values, verified });
      onDirtyChange(row.id, false);
      await onChange();
      return true;
    } catch (reason) {
      setError(reason.response?.data?.detail || "Unable to save verification.");
      return false;
    } finally {
      setBusy(false);
    }
  }
  async function addManualRow(event) {
    event.preventDefault();
    const selectedTest = tests.find((test) => test.test_code === manualTestCode);
    const parsedValue = Number(manualValue);
    if (!selectedTest || manualValue.trim() === "" || !Number.isFinite(parsedValue)) {
      setError("Choose a catalog test and enter a valid numeric result.");
      return;
    }

    setBusy(true);
    setError("");
    try {
      await addTest(report.id, {
        test_name: selectedTest.name,
        test_code: selectedTest.test_code,
        value: parsedValue,
        unit: manualUnit || selectedTest.supported_units[0] || null,
        reference_range: null,
        verified: true,
        source_text: "Manually entered",
      });
      await onChange();
      setManualValue("");
    } catch (reason) {
      setError(reason.response?.data?.detail || "Unable to add a test row.");
    } finally {
      setBusy(false);
    }
  }
  async function removeRow(rowId) {
    setBusy(true);
    setError("");
    try {
      await deleteTest(report.id, rowId);
      onDirtyChange(rowId, false);
      await onChange();
    } catch (reason) {
      setError(reason.response?.data?.detail || "Unable to delete this row.");
    } finally {
      setBusy(false);
    }
  }

  const selectedManualTest = tests.find((test) => test.test_code === manualTestCode);

  return (
    <section className="panel table-panel">
      <div className="section-title"><div><h3>Extracted lab values</h3><p>Review and verify each row before preliminary rule-based screening.</p></div><span className="row-count">{report.tests.length} rows</span></div>
      {error && <div className="inline-error">{error}</div>}
      <datalist id="test-catalog">{tests.map((test) => <option key={test.test_code} value={test.name} />)}</datalist>
      <div className="table-scroll">
        <table className="lab-table">
          <thead><tr><th>Test name</th><th>Result</th><th>Unit</th><th>Reference range</th><th>OCR confidence</th><th>Verified</th><th></th></tr></thead>
          <tbody>
            {report.tests.map((row) => <EditableRow key={row.id} row={row} tests={tests} busy={saving} onSave={saveRow} onVerify={verifyRow} onDelete={removeRow} onDirtyChange={onDirtyChange} />)}
            {report.tests.length === 0 && <tr><td className="empty-row" colSpan="7">No rows detected. Enter a catalog test and result below.</td></tr>}
          </tbody>
        </table>
      </div>
      <form className="manual-row-form" onSubmit={addManualRow}>
        <label>Catalog test
          <select
            aria-label="Manual test"
            value={manualTestCode}
            onChange={(event) => {
              const code = event.target.value;
              const selected = tests.find((test) => test.test_code === code);
              setManualTestCode(code);
              setManualUnit(selected?.supported_units[0] || "");
            }}
            disabled={saving}
          >
            <option value="">Select a test</option>
            {tests.map((test) => <option key={test.test_code} value={test.test_code}>{test.name}</option>)}
          </select>
        </label>
        <label>Result
          <input
            aria-label="Manual result"
            type="number"
            step="any"
            value={manualValue}
            onChange={(event) => setManualValue(event.target.value)}
            disabled={saving}
          />
        </label>
        <label>Unit
          <select
            aria-label="Manual unit"
            value={manualUnit}
            onChange={(event) => setManualUnit(event.target.value)}
            disabled={saving || !selectedManualTest}
          >
            {(selectedManualTest?.supported_units || []).map((unit) => <option key={unit} value={unit}>{unit}</option>)}
          </select>
        </label>
        <button className="button text-button" type="submit" disabled={saving || !selectedManualTest || manualValue.trim() === ""}>
          <Plus size={16} /> Add verified result
        </button>
      </form>
    </section>
  );
}

function EditableRow({ row, tests, busy, onSave, onVerify, onDelete, onDirtyChange }) {
  const [saved, setSaved] = useState(false);
  const [values, setValues] = useState({
    test_name: row.test_name,
    test_code: row.test_code || "",
    value: row.value ?? "",
    unit: row.unit || "",
    reference_range: row.reference_range || "",
    verified: row.verified,
  });
  const selectedTest = tests.find((test) => test.test_code === values.test_code);
  const dirty = values.test_name !== row.test_name
    || values.test_code !== (row.test_code || "")
    || String(values.value) !== String(row.value ?? "")
    || values.unit !== (row.unit || "")
    || values.reference_range !== (row.reference_range || "");
  useEffect(() => {
    setValues({
      test_name: row.test_name,
      test_code: row.test_code || "",
      value: row.value ?? "",
      unit: row.unit || "",
      reference_range: row.reference_range || "",
      verified: row.verified,
    });
  }, [row.test_name, row.test_code, row.value, row.unit, row.reference_range, row.verified]);
  useEffect(() => {
    onDirtyChange(row.id, dirty);
  }, [dirty, onDirtyChange, row.id]);

  const set = (key, value) => setValues((current) => ({ ...current, [key]: value }));
  function updateValue(key, value) {
    setSaved(false);
    set(key, value);
  }
  function payloadFor(current) {
    const parsedValue = current.value === "" ? null : Number(current.value);
    return {
      test_name: current.test_name,
      test_code: current.test_code || null,
      value: Number.isFinite(parsedValue) ? parsedValue : null,
      unit: current.unit || null,
      reference_range: current.reference_range || null,
    };
  }
  function setTestName(value) {
    setSaved(false);
    const selected = tests.find((test) => test.name.toLocaleLowerCase() === value.trim().toLocaleLowerCase());
    setValues((current) => ({
      ...current,
      test_name: value,
      test_code: selected?.test_code || "",
      unit: selected?.supported_units[0] || current.unit,
    }));
  }
  async function toggleVerified() {
    setSaved(false);
    const verified = !values.verified;
    if (await onVerify(row, payloadFor(values), verified)) {
      set("verified", verified);
    }
  }

  async function save() {
    if (await onSave(row, payloadFor(values))) setSaved(true);
  }

  return (
    <tr className={row.verified ? "verified-row" : "unverified-row"}>
      <td><input aria-label="Test name" list="test-catalog" value={values.test_name} onChange={(e) => setTestName(e.target.value)} /><small className="test-code">{values.test_code || "Unmapped"}</small>{row.suggestions?.length > 0 && !values.test_code && <div className="suggestion-list">{row.suggestions.map((suggestion) => { const test = tests.find((item) => item.test_code === suggestion.test_code); return <button key={suggestion.test_code} type="button" onClick={() => { setSaved(false); setValues((current) => ({ ...current, test_code: suggestion.test_code, test_name: suggestion.canonical_name, unit: test?.supported_units[0] || current.unit })); }}>{suggestion.canonical_name} · {Math.round(suggestion.score * 100)}%</button>; })}</div>}{row.unit_conversion && <small className="conversion-note">Converted: {row.unit_conversion}</small>}{row.unit_warning && <small className="unit-warning">{row.unit_warning}</small>}</td>
      <td><input aria-label="Result" type="number" step="any" value={values.value} onChange={(e) => updateValue("value", e.target.value)} /></td>
      <td><input aria-label="Unit" list={`unit-catalog-${row.id}`} value={values.unit} onChange={(e) => updateValue("unit", e.target.value)} /><datalist id={`unit-catalog-${row.id}`}>{(selectedTest?.supported_units || []).map((unit) => <option key={unit} value={unit} />)}</datalist></td>
      <td><input aria-label="Reference range" value={values.reference_range} onChange={(e) => updateValue("reference_range", e.target.value)} /></td>
      <td><ConfidenceBadge confidence={row.confidence} /></td>
      <td><button className={`verify-button ${values.verified ? "verified" : ""}`} aria-label={values.verified ? "Unverify row" : "Verify row"} aria-pressed={values.verified} title={values.verified ? "Verified" : "Mark verified"} disabled={busy} onClick={toggleVerified}>{values.verified && <Check size={14} />}</button></td>
      <td className="row-actions">{saved && <span className="saved-indicator">Saved</span>}<button type="button" title="Save row" aria-label="Save row" disabled={busy} onClick={save}><Save size={15} /></button><button type="button" title="Delete row" aria-label="Delete row" disabled={busy} onClick={() => onDelete(row.id)}><Trash2 size={15} /></button></td>
    </tr>
  );
}
