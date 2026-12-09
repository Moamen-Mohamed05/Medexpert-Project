export default function ConfidenceBadge({ confidence }) {
  if (confidence == null) return <span className="confidence unknown">Manual</span>;
  const level = confidence >= 0.9 ? "high" : confidence >= 0.7 ? "medium" : "low";
  return <span className={`confidence ${level}`}>{Math.round(confidence * 100)}%</span>;
}
