export default function SearchHighlight({ text, query }) {
  const search = query.trim();
  if (!search) return text;
  const escaped = search.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const parts = String(text).split(new RegExp(`(${escaped})`, "ig"));

  return parts.map((part, index) => (
    part.toLowerCase() === search.toLowerCase()
      ? <mark key={`${part}-${index}`}>{part}</mark>
      : part
  ));
}
