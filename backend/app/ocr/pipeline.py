import io

import cv2
import fitz
import numpy as np
from PIL import Image, ImageOps, ImageSequence

from app.ocr.image_preprocessor import preprocess_image
from app.ocr.paddle_engine import recognize
from app.ocr.parser import parse_lab_rows
from app.ocr.pdf_extractor import extract_pdf_text


def _image_lines(image: np.ndarray) -> list[dict]:
    if image.size == 0 or np.min(image) == np.max(image):
        return []
    processed = preprocess_image(image)
    if processed.ndim == 2:
        processed = cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
    return recognize(processed)


def extract_document(
    data: bytes,
    suffix: str,
    test_mapping: dict | None = None,
    unit_conversions: dict | None = None,
) -> dict:
    rows = None
    if suffix.lower() == ".pdf":
        text_lines = extract_pdf_text(data)
        text_rows = parse_lab_rows(text_lines, test_mapping, unit_conversions)
        if text_rows:
            rows = text_rows
            source = "pdf_text"
            lines = text_lines
        else:
            source = "pdf_ocr"
            rows = None
            lines = []
            with fitz.open(stream=data, filetype="pdf") as document:
                for page in document:
                    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
                    image = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
                    if pix.n == 4:
                        image = cv2.cvtColor(image, cv2.COLOR_RGBA2BGR)
                    else:
                        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
                    lines.extend(_image_lines(image))
    else:
        lines = []
        with Image.open(io.BytesIO(data)) as source_image:
            for frame in ImageSequence.Iterator(source_image):
                image = ImageOps.exif_transpose(frame.copy())
                if "A" in image.getbands() or "transparency" in image.info:
                    rgba = image.convert("RGBA")
                    background = Image.new("RGBA", rgba.size, "white")
                    image = Image.alpha_composite(background, rgba).convert("RGB")
                else:
                    image = image.convert("RGB")
                lines.extend(
                    _image_lines(cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR))
                )
        source = "image_ocr"
    if rows is None:
        rows = parse_lab_rows(lines, test_mapping, unit_conversions)
    return {"source": source, "rows": rows, "line_count": len(lines)}
