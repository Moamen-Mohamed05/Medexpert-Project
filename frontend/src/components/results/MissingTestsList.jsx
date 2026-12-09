import { CircleCheck, CircleDashed } from "lucide-react";

export default function MissingTestsList({ result }) {
  const missing = result?.missing_required_tests?.length
    ? result.missing_required_tests
    : (result?.missing_test_codes || []).map((test_code) => ({ test_code, test_name: test_code.replaceAll("_", " ") }));
  return (
    <div className="missing-list">
      <h3>Required test coverage</h3>
      <p>Required tests are determined by the selected disease in the live catalog.</p>
      {missing.length ? missing.map((item) => <div className="missing-item" key={item.test_code}><CircleDashed size={17} /><span>{item.test_name || item.test_code.replaceAll("_", " ")}</span><b>Missing</b></div>) : <div className="missing-item complete"><CircleCheck size={17} /><span>All required catalog tests are present on verified rows.</span></div>}
    </div>
  );
}
