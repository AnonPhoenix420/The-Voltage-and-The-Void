from pathlib import Path
import re

pattern = re.compile(
    r"<h1\b[^>]*>\s*THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID[\s\S]*?</h1>\s*(?=<div[^>]*class=[\"'][^\"']*unified-nav-wrap)",
    flags=re.IGNORECASE,
)

targets = []
for ch in range(3, 20):
    targets.extend(sorted(Path(".").glob(f"chapter-{ch}-*.html")))

updated = []
for html_file in targets:
    raw = html_file.read_text(encoding="utf-8")
    new_html, count = pattern.subn("", raw)
    if count > 0 and new_html != raw:
        html_file.write_text(new_html, encoding="utf-8")
        updated.append(html_file.name)

print(f"Updated {len(updated)} file(s) in Chapter 3+:")
for name in updated:
    print(" -", name)
