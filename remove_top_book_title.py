from pathlib import Path
import re

# Matches a single element (h1-h3, div, or span) whose text is just the book title (including doubled/concatenated versions)
# and sits above the navigation buttons/links, without touching <p> paragraphs or chapter/page headings.
title_element_pattern = re.compile(
    r"<(h[1-3]|div|span)\b[^>]*>\s*"
    r"(?:THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID\s*){1,4}"
    r"</\1>\s*",
    flags=re.IGNORECASE | re.DOTALL,
)

updated = []
for html_file in sorted(Path(".").glob("*.html")):
    raw = html_file.read_text(encoding="utf-8")

    # Only remove the first match near the top (before navigation/buttons/paragraphs)
    # so we never touch anything deep in the document
    nav_split = re.search(r"(?:Previous Page|PROLOGUE|Phantom Index|<p\b)", raw, flags=re.IGNORECASE)
    top_limit = nav_split.start() if nav_split else len(raw)

    top_part = raw[:top_limit]
    rest_part = raw[top_limit:]

    new_top_part, count = title_element_pattern.subn("", top_part, count=1)
    if count > 0:
        new_html = new_top_part + rest_part
        if new_html != raw:
            html_file.write_text(new_html, encoding="utf-8")
            updated.append(html_file.name)

print(f"Removed top title from {len(updated)} files:")
for name in updated:
    print(" -", name)
