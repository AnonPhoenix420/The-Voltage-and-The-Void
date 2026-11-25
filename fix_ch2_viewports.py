from pathlib import Path

vp = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
pages = [1] + list(range(3, 11))

for pnum in pages:
    path = Path(f"chapter-2-page-{pnum}.html")
    if not path.exists():
        print(f"Missing {path}")
        continue

    html = path.read_text(encoding="utf-8")
    if 'name="viewport"' not in html and "<head>" in html:
        html = html.replace("<head>", f"<head>\n  {vp}", 1)
        path.write_text(html, encoding="utf-8")
        print(f"Added viewport tag to {path}")
    else:
        print(f"Viewport already present or <head> not found in {path}; no changes made.")
