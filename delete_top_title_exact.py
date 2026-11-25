from pathlib import Path
import re

# Matches a single element (h1-h6, div, span, p) right before unified-nav-wrap whose content
# starts with THE VOLTAGE IN THE VOID or THE VOLTAGE AND THE VOID
pattern = re.compile(
    r"<(h[1-6]|div|span|p)\b[^>]*>\s*"
    r"THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID.*?"
    r"</\1>\s*(?=<div[^>]*class=[\"'][^\"']*unified-nav-wrap)",
    flags=re.IGNORECASE | re.DOTALL,
)

updated = []
for html_file in sorted(Path(".").glob("*.html")):
    raw = html_file.read_text(encoding="utf-8")
    new_html, count = pattern.subn("", raw)
    if count > 0 and new_html != raw:
        html_file.write_text(new_html, encoding="utf-8")
        updated.append(html_file.name)

print(f"Removed top title from {len(updated)} file(s):")
for name in updated:
    print(" -", name)
