from pathlib import Path
import re

pattern = re.compile(
    r"<(h[1-6]|div|span|p)\b[^>]*>\s*"
    r"THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID.*?"
    r"</\1>\s*(?=<div[^>]*class=[\"'][^\"']*unified-nav-wrap)",
    flags=re.IGNORECASE | re.DOTALL,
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

print(f"Removed top title from {len(updated)} file(s) (Chapter 3+):")
for name in updated:
    print(" -", name)
