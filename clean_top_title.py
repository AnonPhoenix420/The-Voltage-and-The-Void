from pathlib import Path
import re

BOOK_TITLE = "THE VOLTAGE AND THE VOID"
NEON_PURPLE_STYLE = (
    "color:#bf00ff;font-weight:700;"
    "text-shadow:0 0 8px rgba(191,0,255,0.75),0 0 18px rgba(191,0,255,0.4);"
)

def apply_purple_style(open_tag: str) -> str:
    cleaned = re.sub(
        r'(style\s*=\s*["\'])([^"\']*)(["\'])',
        lambda m: (
            f"{m.group(1)}"
            + re.sub(
                r"(?:^|;)\s*(?:color|text-shadow)\s*:[^;]*",
                "",
                m.group(2),
                flags=re.IGNORECASE,
            ).strip(";")
            + f"{m.group(3)}"
        ),
        open_tag,
        flags=re.IGNORECASE,
    )
    if re.search(r'style\s*=\s*["\']', cleaned, flags=re.IGNORECASE):
        return re.sub(
            r'(style\s*=\s*["\'])([^"\']*)(["\'])',
            lambda m: f"{m.group(1)}{m.group(2).rstrip(';')}{';' if m.group(2).strip() else ''}{NEON_PURPLE_STYLE}{m.group(3)}",
            cleaned,
            count=1,
            flags=re.IGNORECASE,
        )
    return re.sub(r"(\s*/?>)$", f' style="{NEON_PURPLE_STYLE}"\\1', cleaned, count=1)

pattern = re.compile(
    r"(//\s*SECURE_DATA_NODE\s*//\s*(?:</[^>]+>\s*)*)"
    r"(<(?:h[1-3]|div|span)\b[^>]*>)"
    r"(.*?)"
    r"(</(?:h[1-3]|div|span)>)",
    flags=re.IGNORECASE | re.DOTALL,
)

updated = []
for html_file in sorted(Path(".").glob("chapter-*.html")):
    raw = html_file.read_text(encoding="utf-8")

    def repl(match):
        prefix, open_tag, inner, close_tag = match.groups()
        # Only replace if inner contains VOLTAGE, VOID, or CHAPTER (not buttons/nav/page subtitles)
        if re.search(r"\b(?:VOLTAGE|VOID|CHAPTER)\b", inner, flags=re.IGNORECASE) and "PAGE " not in inner.upper():
            return f"{prefix}{apply_purple_style(open_tag)}{BOOK_TITLE}{close_tag}"
        return match.group(0)

    new_html, count = pattern.subn(repl, raw, count=1)
    if count > 0 and new_html != raw:
        html_file.write_text(new_html, encoding="utf-8")
        updated.append(html_file.name)

print("Fixed top title in:", len(updated), "files")
