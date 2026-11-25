from pathlib import Path
import re

top_h1_re = re.compile(
    r"<h1\b[^>]*>\s*THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID[\s\S]*?</h1>\s*",
    flags=re.IGNORECASE,
)

def clean_inline_style(tag_str: str) -> str:
    def fix_attr(m):
        q = m.group(1)
        rules = []
        for item in m.group(2).split(";"):
            r = item.strip()
            if not r:
                continue
            low = r.lower()
            if (
                "#bf00ff" in low
                or "191,0,255" in low
                or "191, 0, 255" in low
                or "purple" in low
                or ("text-shadow" in low and ("bf00ff" in low or "191," in low))
                or low.startswith("font-size")
            ):
                continue
            rules.append(r)
        return f" style={q}{'; '.join(rules)}{q}" if rules else ""

    return re.sub(r'\s+style\s*=\s*(["\'])(.*?)\1', fix_attr, tag_str, flags=re.IGNORECASE | re.DOTALL)

updated = []
for p in sorted(Path(".").glob("chapter-1-*.html")):
    raw = p.read_text(encoding="utf-8")
    out = top_h1_re.sub("", raw)
    out = re.sub(r"<p\b[^>]*>", lambda m: clean_inline_style(m.group(0)), out, flags=re.IGNORECASE)
    if out != raw:
        p.write_text(out, encoding="utf-8")
        updated.append(p.name)

print("Updated Chapter 1 files:", updated)
