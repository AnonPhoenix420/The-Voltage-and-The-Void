from pathlib import Path
import re

h1_pattern = re.compile(
    r"<h1\b[^>]*>\s*THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID.*?</h1>\s*",
    flags=re.IGNORECASE | re.DOTALL,
)

def clean_p_purple(p_open_tag: str) -> str:
    def fix_style(m):
        quote = m.group(1)
        val = m.group(2)
        parts = [
            part.strip()
            for part in val.split(";")
            if part.strip()
            and "#bf00ff" not in part.lower()
            and "191, 0, 255" not in part.lower()
            and "191,0,255" not in part.lower()
            and not ("text-shadow" in part.lower() and ("bf00ff" in part.lower() or "191," in part.lower()))
        ]
        return f"style={quote}{';'.join(parts)}{quote}"

    return re.sub(r'style\s*=\s*(["\'])(.*?)\1', fix_style, p_open_tag, flags=re.IGNORECASE | re.DOTALL)

updated = []
for html_file in sorted(Path(".").glob("chapter-*.html")):
    raw = html_file.read_text(encoding="utf-8")
    modified, h1_count = h1_pattern.subn("", raw)

    # Also remove any accidental neon purple color/glow on <p> tags without changing paragraph text
    modified = re.sub(r"<p\b[^>]*>", lambda m: clean_p_purple(m.group(0)), modified, flags=re.IGNORECASE)

    if modified != raw:
        html_file.write_text(modified, encoding="utf-8")
        updated.append((html_file.name, h1_count))

print(f"Updated {len(updated)} file(s):")
for fname, cnt in updated:
    print(f" - {fname} (removed {cnt} top title h1)")
