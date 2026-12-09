from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont

from app.database.session import SessionLocal
from app.models import MedicalTest, SeedFinding


OUTPUT_DIR = Path(__file__).parent
PANEL_VALUES = {
    "fasting_glucose": ("152", "88"),
    "hba1c": ("7.6", "5.2"),
    "alt": ("98", "22"),
    "creatinine": ("2.2", "0.9"),
    "tsh": ("8.9", "2.1"),
    "hemoglobin": ("9.4", "14.2"),
}


def _panel_data() -> list[tuple[str, str, str, str, str]]:
    with SessionLocal() as db:
        tests = {
            row.code: row
            for row in db.query(MedicalTest)
            .filter(MedicalTest.code.in_(PANEL_VALUES))
            .all()
        }
        findings = (
            db.query(SeedFinding)
            .filter(SeedFinding.test_code.in_(PANEL_VALUES))
            .all()
        )
        ranges: dict[str, list[SeedFinding]] = {}
        for finding in findings:
            ranges.setdefault(finding.test_code, []).append(finding)
        if set(tests) != set(PANEL_VALUES) or set(ranges) != set(PANEL_VALUES):
            raise RuntimeError("The live catalog is missing one or more sample-panel tests.")
        return [
            (
                tests[code].name,
                tests[code].canonical_unit,
                *values,
                f"{min(row.low for row in ranges[code]):g} - "
                f"{max(row.high for row in ranges[code]):g}",
            )
            for code, values in PANEL_VALUES.items()
        ]


def _font(size: int, bold: bool = False):
    candidates = (
        [r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\arial.ttf"]
        if bold
        else [r"C:\Windows\Fonts\arial.ttf"]
    )
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def _create_abnormal_png(rows: list[tuple[str, str, str, str, str]]) -> None:
    image = Image.new("RGB", (2550, 3300), "white")
    draw = ImageDraw.Draw(image)
    title_font = _font(64, bold=True)
    header_font = _font(34, bold=True)
    row_font = _font(32)
    draw.text((180, 160), "COMPREHENSIVE LABORATORY PANEL", fill="#15324b", font=title_font)
    draw.text((180, 270), "Synthetic sample report | Not for clinical use", fill="#526273", font=row_font)
    draw.line((180, 380, 2370, 380), fill="#15324b", width=5)

    columns = (180, 1180, 1530, 1830)
    headings = ("TEST", "RESULT", "UNIT", "REFERENCE RANGE")
    for x, heading in zip(columns, headings):
        draw.text((x, 440), heading, fill="#15324b", font=header_font)
    draw.line((180, 510, 2370, 510), fill="#a8b5c2", width=3)

    y = 565
    for name, unit, abnormal, _normal, reference_range in rows:
        draw.text((columns[0], y), name, fill="#1e2935", font=row_font)
        draw.text((columns[1], y), abnormal, fill="#a61b1b", font=row_font)
        draw.text((columns[2], y), unit, fill="#1e2935", font=row_font)
        draw.text((columns[3], y), f"{reference_range} {unit}", fill="#526273", font=row_font)
        y += 180
        draw.line((180, y - 45, 2370, y - 45), fill="#e1e6eb", width=2)

    draw.text(
        (180, 2900),
        "All patient and result data are synthetic. Values are provided for software QA only.",
        fill="#526273",
        font=row_font,
    )
    image.save(OUTPUT_DIR / "comprehensive_abnormal_panel.png", dpi=(300, 300))


def _create_normal_pdf(rows: list[tuple[str, str, str, str, str]]) -> None:
    document = fitz.open()
    page = document.new_page(width=612, height=792)
    page.insert_text((42, 48), "COMPREHENSIVE LABORATORY PANEL", fontsize=16)
    page.insert_text((42, 69), "Synthetic normal-range sample | Not for clinical use", fontsize=9)
    page.insert_text((42, 108), "TEST", fontsize=9)
    page.insert_text((310, 108), "RESULT", fontsize=9)
    page.insert_text((392, 108), "UNIT", fontsize=9)
    page.insert_text((462, 108), "REFERENCE RANGE", fontsize=8)
    y = 140
    for name, unit, _abnormal, normal, reference_range in rows:
        page.insert_text((42, y), name[:44], fontsize=8.5)
        page.insert_text((310, y), normal, fontsize=8.5)
        page.insert_text((392, y), unit, fontsize=8.5)
        page.insert_text((462, y), reference_range, fontsize=8)
        y += 30
    page.insert_text(
        (42, 370),
        "All patient and result data are synthetic. Values are provided for software QA only.",
        fontsize=8,
    )
    document.save(OUTPUT_DIR / "comprehensive_normal_panel.pdf")
    document.close()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = _panel_data()
    _create_abnormal_png(rows)
    _create_normal_pdf(rows)
    print(f"Created sample reports in {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
