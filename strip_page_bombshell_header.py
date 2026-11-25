from pathlib import Path
import re

pattern = re.compile(
    r"(?:<[^>]*>\s*)?\(\s*Page\s*\d+\s*\)\s*\|\s*Bombshell\s+Wire(?:\s*</[^>]*>)?(?:\s*<br\s*/?>)*\s*",
    flags=re.IGNORECASE,
)

for pnum in range(1, 11):
    path = Path(f"chapter-2-page-{pnum}.html")
    if not path.exists():
        print(f"Missing {path}")
        continue

    raw = path.read_text(encoding="utf-8")
    updated = pattern.sub("", raw)
    path.write_text(updated, encoding="utf-8")
    print(f"Cleaned {path}")
