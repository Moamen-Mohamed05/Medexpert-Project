from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont


OUTPUT = Path(__file__).parent / "samples"
OUTPUT.mkdir(exist_ok=True)

pdf = fitz.open()
page = pdf.new_page()
page.insert_text((60, 80), "LABORATORY REPORT", fontsize=18)
page.insert_text((60, 120), "Glucose        96 mg/dL     70 - 99", fontsize=12)
page.insert_text((60, 145), "Hemoglobin A1c 5.4 %          4.0 - 5.6", fontsize=12)
page.insert_text((60, 170), "Hemoglobin     14.2 g/dL      12 - 17", fontsize=12)
pdf.save(OUTPUT / "sample_text_report.pdf")
pdf.close()

image = Image.new("RGB", (1100, 360), "white")
draw = ImageDraw.Draw(image)
try:
    font = ImageFont.truetype("arial.ttf", 32)
except OSError:
    font = ImageFont.load_default()
draw.text((55, 35), "LABORATORY REPORT", fill="black", font=font)
draw.text((55, 110), "Glucose        96 mg/dL     70 - 99", fill="black", font=font)
draw.text((55, 175), "Hemoglobin A1c 5.4 %          4.0 - 5.6", fill="black", font=font)
draw.text((55, 240), "Hemoglobin     14.2 g/dL      12 - 17", fill="black", font=font)
image.save(OUTPUT / "sample_scanned_report.png")
print(f"Created sample reports in {OUTPUT}")
