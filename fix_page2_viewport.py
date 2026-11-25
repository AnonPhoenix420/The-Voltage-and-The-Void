from pathlib import Path

path = Path("chapter-2-page-2.html")
html = path.read_text(encoding="utf-8")

vp = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
if "name=\"viewport\"" not in html and "<head>" in html:
    html = html.replace("<head>", f"<head>\n  {vp}", 1)
    path.write_text(html, encoding="utf-8")
    print("Added viewport tag to chapter-2-page-2.html")
else:
    print("Viewport already present or <head> not found; no changes made.")
