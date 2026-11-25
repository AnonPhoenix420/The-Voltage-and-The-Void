from pathlib import Path
import re

BOOK_TITLE = "THE VOLTAGE AND THE VOID"
NEON_PURPLE_STYLE = (
    "color:#bf00ff;font-weight:700;"
    "text-shadow:0 0 8px rgba(191,0,255,0.75),0 0 18px rgba(191,0,255,0.4);"
)

def strip_purple_from_tag(tag_str: str) -> str:
    return re.sub(
        r'(style\s*=\s*["\'])([^"\']*)(["\'])',
        lambda m: (
            f"{m.group(1)}"
            + re.sub(
                r"(?:^|;)\s*(?:color|text-shadow)\s*:[^;]*(?:#bf00ff|191,\s*0,\s*255)[^;]*",
                "",
                m.group(2),
                flags=re.IGNORECASE,
            ).strip(";")
            + f"{m.group(3)}"
        ),
        tag_str,
        flags=re.IGNORECASE,
    )

def apply_purple_style(open_tag: str) -> str:
    cleaned = strip_purple_from_tag(open_tag)
    if re.search(r'style\s*=\s*["\']', cleaned, flags=re.IGNORECASE):
        return re.sub(
            r'(style\s*=\s*["\'])([^"\']*)(["\'])',
            lambda m: f"{m.group(1)}{m.group(2).rstrip(';')}{';' if m.group(2).strip() else ''}{NEON_PURPLE_STYLE}{m.group(3)}",
            cleaned,
            count=1,
            flags=re.IGNORECASE,
        )
    return re.sub(r"(\s*/?>)$", f' style="{NEON_PURPLE_STYLE}"\\1', cleaned, count=1)

updated_files = []

for html_file in sorted(Path(".").glob("chapter-*.html")):
    raw = html_file.read_text(encoding="utf-8")
    modified = raw

    # 1. Remove any accidental neon purple color/glow from <p> opening tags only (never touching text inside <p>)
    modified = re.sub(
        r"<p\b[^>]*>",
        lambda m: strip_purple_from_tag(m.group(0)),
        modified,
        flags=re.IGNORECASE,
    )

    # 2. Target only the top title element sitting between // SECURE_DATA_NODE // and the nav/buttons/hr
    # Matches a single leaf-like h1-h3 or div/span before Previous Page / Phantom Index / buttons / hr
    top_block_pattern = re.compile(
        r"(//\s*SECURE_DATA_NODE\s*//\s*(?:</[^>]+>\s*)*)"
        r"(<(?:h[1-3]|div|span)\b[^>]*>)"
        r"((?:(?!</?(?:h[1-3]|div|span|p|button|a|nav)\b).)*?)"
        r"(</(?:h[1-3]|div|span)>)",
        flags=re.IGNORECASE | re.DOTALL,
    )

    def repl_top(match):
        prefix, open_tag, _old_inner, close_tag = match.groups()
        styled_open = apply_purple_style(open_tag)
        return f"{prefix}{styled_open}{BOOK_TITLE}{close_tag}"

    new_modified, count = top_block_pattern.subn(repl_top, modified, count=1)
    if count > 0:
        modified = new_modified

    if modified != raw:
        html_file.write_text(modified, encoding="utf-8")
        updated_files.append(html_file.name)

print("Updated files:", len(updated_files))
for name in updated_files:
    print(" -", name)
