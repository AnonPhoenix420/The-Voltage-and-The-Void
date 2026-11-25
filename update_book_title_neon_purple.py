from pathlib import Path
import re

BOOK_TITLE = "THE VOLTAGE IN THE VOID"
NEON_PURPLE_STYLE = (
    "color:#bf00ff;font-weight:700;"
    "text-shadow:0 0 8px rgba(191,0,255,0.75),0 0 18px rgba(191,0,255,0.4);"
)

# Matches common top book-title patterns or leftover top chapter headings
TOP_TITLE_PATTERNS = [
    r"THE\s+VOLTAGE\s+AND\s+THE\s+VOID",
    r"THE\s+VOLTAGE\s+IN\s+THE\s+VOID",
    r"CHAPTER\s+\d+:[^\n<]*",
]

updated_files = []
for html_file in sorted(Path(".").glob("chapter-*.html")):
    raw = html_file.read_text(encoding="utf-8")
    modified = raw

    for pattern in TOP_TITLE_PATTERNS:
        def repl(match, pat=pattern):
            open_tag = match.group(1)
            close_tag = match.group(2)

            # Skip if this element is clearly a page subtitle or chapter subheading
            inner_check = match.group(0).upper()
            if "PAGE " in inner_check:
                return match.group(0)

            # Inject or update neon purple style on the opening tag
            if re.search(r'style\s*=\s*["\']', open_tag, flags=re.IGNORECASE):
                new_open = re.sub(
                    r'(style\s*=\s*["\'])([^"\']*)(["\'])',
                    lambda m: (
                        f"{m.group(1)}"
                        + re.sub(
                            r"(?:^|;)\s*(?:color|text-shadow)\s*:[^;]*",
                            "",
                            m.group(2),
                            flags=re.IGNORECASE,
                        ).strip(";")
                        + f";{NEON_PURPLE_STYLE}{m.group(3)}"
                    ),
                    open_tag,
                    count=1,
                    flags=re.IGNORECASE,
                )
            else:
                new_open = re.sub(
                    r"(\s*/?>)$",
                    f' style="{NEON_PURPLE_STYLE}"\\1',
                    open_tag,
                )

            return f"{new_open}{BOOK_TITLE}{close_tag}"

        new_pass = re.sub(
            rf"(<(?:h[1-3]|div|span)[^>]*>)\s*({pattern})\s*(</(?:h[1-3]|div|span)>)",
            repl,
            modified,
            count=1,
            flags=re.IGNORECASE | re.DOTALL,
        )
        if new_pass != modified:
            modified = new_pass
            break

    if modified != raw:
        html_file.write_text(modified, encoding="utf-8")
        updated_files.append(html_file.name)

print("Updated files:", updated_files if updated_files else "No matching top heading found.")
