import fitz


def extract_pdf_text(data: bytes) -> list[dict]:
    lines = []
    with fitz.open(stream=data, filetype="pdf") as document:
        for page in document:
            words = page.get_text("words", sort=True)
            grouped = {}
            for x0, y0, x1, y1, word, *_ in words:
                key = round(y0 / 4) * 4
                grouped.setdefault(key, []).append((x0, word))
            for y in sorted(grouped):
                row = " ".join(word for _, word in sorted(grouped[y], key=lambda part: part[0])).strip()
                if row:
                    lines.append({"text": row, "confidence": 1.0})
    return lines
