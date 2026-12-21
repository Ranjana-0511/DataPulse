
from pathlib import Path
from urllib.parse import quote
import webbrowser
import html

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = PROJECT_DIR / "reports"
OUTPUT_FILE = REPORTS_DIR / "datapulse_all_outputs.html"

# Check reports folder
if not REPORTS_DIR.exists():
    print("ERROR: Reports folder not found!")
    raise SystemExit(1)

# Find all charts
image_extensions = {".png", ".jpg", ".jpeg", ".webp"}

image_files = sorted(
    p for p in REPORTS_DIR.rglob("*")
    if p.is_file() and p.suffix.lower() in image_extensions
)

# Dashboard sections
sections = {
    "Sales Analysis": ["sales", "revenue", "growth", "trend"],
    "Customer Analysis": ["customer", "retention", "frequency"],
    "Product Analysis": ["product", "demand", "profitability"],
    "Country and Regional Analysis": ["country", "regional", "region"],
    "RFM and CLV Analysis": ["rfm", "clv", "marketing"],
    "Sales Forecasting": ["forecast", "prediction", "moving_average"],
}

# Create chart cards
used_images = set()
section_html = []

for section_name, keywords in sections.items():

    section_html.append(f"<section><h2>{html.escape(section_name)}</h2>")

    matched_images = [
        image for image in image_files
        if any(word in image.stem.lower() for word in keywords)
    ]

    for image in matched_images:
        relative_path = image.relative_to(REPORTS_DIR)
        image_url = quote(relative_path.as_posix(), safe="/")
        image_name = html.escape(image.name)

        section_html.append(f"""
        <div class="chart-card">
            <h3>{image_name}</h3>
            <img src="{image_url}" alt="{image_name}" loading="lazy">
        </div>
        """)

        used_images.add(image)

    if not matched_images:
        section_html.append("<p>No charts found in this category.</p>")

    section_html.append("</section>")

# Display any remaining charts
remaining_images = [
    image for image in image_files if image not in used_images
]

if remaining_images:
    section_html.append("<section><h2>Other Project Charts</h2>")

    for image in remaining_images:
        relative_path = image.relative_to(REPORTS_DIR)
        image_url = quote(relative_path.as_posix(), safe="/")
        image_name = html.escape(image.name)

        section_html.append(f"""
        <div class="chart-card">
            <h3>{image_name}</h3>
            <img src="{image_url}" alt="{image_name}" loading="lazy">
        </div>
        """)

    section_html.append("</section>")

# Complete HTML page
html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>DataPulse - Complete Analytics Dashboard</title>

<style>
body {{
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 25px;
    background: #f1f5f9;
    color: #1e293b;
}}

header {{
    background: #172554;
    color: white;
    padding: 30px;
    border-radius: 12px;
    margin-bottom: 25px;
}}

h1 {{
    margin: 0;
}}

section {{
    background: white;
    padding: 22px;
    margin-bottom: 25px;
    border-radius: 12px;
    box-shadow: 0 2px 8px #00000012;
}}

.chart-card {{
    margin: 25px 0;
    padding-bottom: 20px;
    border-bottom: 1px solid #ddd;
}}

.chart-card img {{
    width: 100%;
    max-width: 1100px;
    height: auto;
    display: block;
    margin: 15px auto;
    border-radius: 8px;
}}

.chart-card h3 {{
    font-size: 16px;
    overflow-wrap: anywhere;
}}

footer {{
    text-align: center;
    padding: 20px;
    color: #64748b;
}}
</style>
</head>

<body>

<header>
    <h1>DataPulse</h1>
    <h2>Complete 70-Day Data Analytics Project</h2>
    <p>All Project Charts in One Place</p>
    <p>Total Charts: {len(image_files)}</p>
</header>

{''.join(section_html)}

<footer>
    DataPulse | 70-Day Data Analytics Project
</footer>

</body>
</html>
"""

# Save dashboard
OUTPUT_FILE.write_text(html_content, encoding="utf-8")

print("======================================")
print("DATAPULSE COMPLETE OUTPUT VIEWER")
print("======================================")
print(f"Total charts found: {len(image_files)}")
print(f"Dashboard saved: {OUTPUT_FILE}")

# Open browser
webbrowser.open(OUTPUT_FILE.resolve().as_uri())

print("All charts dashboard opened successfully!")
