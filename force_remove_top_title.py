from pathlib import Path
import re

updated = []
debug_samples = []

for html_file in sorted(Path(".").glob("*.html")):
    raw = html_file.read_text(encoding="utf-8")

    # Cut off before main navigation / page buttons / paragraphs so we stay in the top header area
    cut = re.search(
        r"(?:Previous Page|PROLOGUE|Phantom Index|CHAPTER\s+\d+|PAGE\s+\d+|<p\b)",
        raw,
        flags=re.IGNORECASE,
    )
    limit = cut.start() if cut else min(len(raw), 4000)
    top = raw[:limit]
    rest = raw[limit:]

    new_top = top

    # 1. Remove whole elements (h1-h6, div, span) whose text is ONLY combinations of THE VOLTAGE IN/AND THE VOID
    new_top = re.sub(
        r"<(h[1-6]|div|span)\b[^>]*>(?:\s|<br\s*/?>|<[^>]+>|THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID)*?</\1>\s*",
        "",
        new_top,
        flags=re.IGNORECASE | re.DOTALL,
    )

    # 2. If a wrapper element still holds extra stuff, strip out the literal title strings/tags inside top
    cleaned_check = re.sub(
        r"(?:<br\s*/?>\s*)*(?:THE\s+VOLTAGE\s+(?:IN|AND)\s+THE\s+VOID)+(?:\s*<br\s*/?>)*",
        "",
        new_top,
        flags=re.IGNORECASE,
    )
    # Also remove empty tags left behind after stripping the title text
    cleaned_check = re.sub(
        r"<(h[1-6]|div|span)\b[^>]*>\s*</\1>\s*",
        "",
        cleaned_check,
        flags=re.IGNORECASE | re.DOTALL,
    )

    if cleaned_check != top:
        html_file.write_text(cleaned_check + rest, encoding="utf-8")
        updated.append(html_file.name)
    elif re.search(r"VOLTAGE|VOID", top, flags=re.IGNORECASE) and len(debug_samples) < 3:
        for m in re.finditer(r"VOLTAGE|VOID", top, flags=re.IGNORECASE):
            s = max(0, m.start() - 80)
            e = min(len(top), m.end() + 80)
            debug_samples.append((html_file.name, top[s:e]))
            break

print(f"Updated {len(updated)} file(s):", updated)
if not updated and debug_samples:
    print("\nNo match yet. Here is the exact HTML around VOLTAGE/VOID in the top area:")
    for fname, snippet in debug_samples:
        print(f"--- {fname} ---")
        print(snippet)
