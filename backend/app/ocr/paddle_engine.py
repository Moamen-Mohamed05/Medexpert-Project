import inspect
import json
from functools import lru_cache

import numpy as np


def cluster_lines(items: list[dict]) -> list[dict]:
    positioned = []
    for item in items:
        points = np.asarray(item["bbox"], dtype=float)
        top, bottom = float(points[:, 1].min()), float(points[:, 1].max())
        positioned.append({
            **item,
            "left": float(points[:, 0].min()),
            "center_y": (top + bottom) / 2,
            "height": max(1.0, bottom - top),
        })
    positioned.sort(key=lambda item: (item["center_y"], item["left"]))

    clusters = []
    for item in positioned:
        if clusters:
            cluster = clusters[-1]
            center = sum(entry["center_y"] for entry in cluster) / len(cluster)
            tolerance = max(6.0, min(item["height"], cluster[0]["height"]) * 0.5)
            if abs(item["center_y"] - center) <= tolerance:
                cluster.append(item)
                continue
        clusters.append([item])

    lines = []
    for cluster in clusters:
        cluster.sort(key=lambda item: item["left"])
        lines.append({
            "text": " ".join(item["text"] for item in cluster),
            "confidence": sum(item["confidence"] for item in cluster) / len(cluster),
        })
    return lines


@lru_cache(maxsize=1)
def get_engine():
    from paddleocr import PaddleOCR

    parameters = inspect.signature(PaddleOCR.__init__).parameters
    def supported(name: str) -> bool:
        return name in parameters

    options = {"lang": "en"} if supported("lang") else {}
    if "use_textline_orientation" in parameters:
        options["use_textline_orientation"] = True
        if any(
            parameter.kind is inspect.Parameter.VAR_KEYWORD
            for parameter in parameters.values()
        ):
            options["use_doc_orientation_classify"] = False
            options["use_doc_unwarping"] = False
            options["enable_mkldnn"] = False
    elif supported("use_angle_cls"):
        options["use_angle_cls"] = True
    if supported("use_gpu"):
        options["use_gpu"] = False
    if supported("show_log"):
        options["show_log"] = False
    return PaddleOCR(**options)


def _mapping_from_result(result) -> dict | None:
    if isinstance(result, dict):
        mapped = result
    else:
        mapped = getattr(result, "res", None)
        if not isinstance(mapped, dict):
            mapped = getattr(result, "json", None)
            if callable(mapped):
                mapped = mapped()
            if isinstance(mapped, str):
                try:
                    mapped = json.loads(mapped)
                except json.JSONDecodeError:
                    return None
        if not isinstance(mapped, dict):
            return None

    nested = mapped.get("res")
    if isinstance(nested, dict):
        return nested
    return mapped


def _modern_items(result) -> list[dict]:
    pages = result if isinstance(result, (list, tuple)) else [result]
    items = []
    for page in pages:
        mapped = _mapping_from_result(page)
        if mapped is None:
            continue
        texts = mapped.get("rec_texts")
        scores = mapped.get("rec_scores")
        texts = [] if texts is None else texts
        scores = [] if scores is None else scores
        boxes = mapped.get("dt_polys")
        if boxes is None:
            boxes = mapped.get("rec_polys")
        if boxes is None:
            continue
        for index, (box, text) in enumerate(zip(boxes, texts)):
            if text is None or not str(text).strip():
                continue
            try:
                points = np.asarray(box, dtype=float)
                if points.ndim != 2 or points.shape[1] < 2:
                    continue
                confidence = float(scores[index]) if index < len(scores) else 1.0
            except (TypeError, ValueError, IndexError):
                continue
            items.append(
                {
                    "bbox": points[:, :2].tolist(),
                    "text": str(text),
                    "confidence": confidence,
                }
            )
    return items


def _legacy_items(result) -> list[dict]:
    items = []
    for page in result or []:
        for entry in page or []:
            if not isinstance(entry, (list, tuple)) or len(entry) < 2 or not entry[1]:
                continue
            try:
                text, confidence = entry[1]
                points = np.asarray(entry[0], dtype=float)
                if points.ndim != 2 or points.shape[1] < 2 or not str(text).strip():
                    continue
                items.append(
                    {
                        "bbox": points[:, :2].tolist(),
                        "text": str(text),
                        "confidence": float(confidence),
                    }
                )
            except (TypeError, ValueError, IndexError):
                continue
    return items


def recognize(image: np.ndarray) -> list[dict]:
    engine = get_engine()
    predict = getattr(engine, "predict", None)
    if callable(predict):
        return cluster_lines(_modern_items(predict(image)))
    return cluster_lines(_legacy_items(engine.ocr(image, cls=True)))
