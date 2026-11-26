
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

# Create output directory
OUTPUT_DIR = Path("tests/sample_data")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Create card image
image = Image.new("RGB", (1200, 750), "white")
draw = ImageDraw.Draw(image)

# Fonts
try:
    title_font = ImageFont.truetype(
        "/System/Library/Fonts/Helvetica.ttc", 42
    )
    label_font = ImageFont.truetype(
        "/System/Library/Fonts/Helvetica.ttc", 27
    )
    value_font = ImageFont.truetype(
        "/System/Library/Fonts/Helvetica.ttc", 34
    )
except OSError:
    title_font = ImageFont.load_default()
    label_font = ImageFont.load_default()
    value_font = ImageFont.load_default()

# Header
draw.rectangle((0, 0, 1200, 140), fill="#164B87")
draw.text(
    (50, 40),
    "CLEARHEALTH INSURANCE",
    fill="white",
    font=title_font
)

# Card information
fields = [
    ("Subscriber Name:", "Jane Doe"),
    ("Member ID:", "CH123456789"),
    ("Group Number:", "GRP001234"),
    ("Payer:", "ClearHealth Insurance"),
    ("Plan:", "HMO Silver"),
    ("Coverage Effective Date:", "01/01/2025"),
]

positions = [
    (60, 200),
    (60, 330),
    (60, 460),
    (650, 200),
    (650, 330),
    (650, 460),
]

for (label, value), (x, y) in zip(fields, positions):
    draw.text((x, y), label, fill="#164B87", font=label_font)
    draw.text((x, y + 42), value, fill="black", font=value_font)

# Clearly identify the image as synthetic
draw.text(
    (60, 650),
    "SAMPLE - NOT REAL INSURANCE",
    fill="#B22222",
    font=label_font
)

# Save image
output_path = OUTPUT_DIR / "sample_insurance_card.png"
image.save(output_path)

print(f"Sample card created: {output_path}")
