from pathlib import Path
import re

pattern = re.compile(
    r"<h1\b[^>]*>\s*THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID[\s\S]*?</h1>\s*",
    flags=re.IGNORECASE,
)

changed = []
for p in sorted(Path(".").glob("chapter-*.html")):
    src = p.read_text(encoding="utf-8")
    out, n = pattern.subn("", src)
    if n > 0 and out != src:
        p.write_text(out, encoding="utf-8")
        changed.append((p.name, n))

print(f"Cleaned {len(changed)} files.")

# Verify nothing remains before unified-nav-wrap
leftover = []
for p in sorted(Path(".").glob("chapter-*.html")):
    txt = p.read_text(encoding="utf-8")
    m = re.search(r"<div[^>]*class=[\"'][^\"']*unified-nav-wrap", txt, re.I)
    if m and re.search(r"THE\s+VOLTAGE|THE\s+VOID", txt[max(0, m.start()-300):m.start()], re.I):
        leftover.append(p.name)

print("Remaining before unified-nav-wrap:", leftover)
