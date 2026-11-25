from pathlib import Path
import re

TITLE_HTML = (
    '<div class="ch2-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 1rem 0;">'
    'CHAPTER 2: DEEP PROTOCOL</div>'
)

existing_block_re = re.compile(
    r'<div[^>]*>\s*CHAPTER 2: DEEP PROTOCOL\s*</div>',
    flags=re.IGNORECASE,
)

for pnum in range(1, 11):
    path = Path(f"chapter-2-page-{pnum}.html")
    if not path.exists():
        print(f"Missing {path}")
        continue

    raw = path.read_text(encoding="utf-8")

    if existing_block_re.search(raw):
        updated, _ = existing_block_re.subn(TITLE_HTML, raw, count=1)
        path.write_text(updated, encoding="utf-8")
        print(f"Updated bold neon green title in {path}")
    elif "CHAPTER 2: DEEP PROTOCOL" in raw:
        print(f"Title already present in {path}; left untouched.")
    else:
        updated, count = re.subn(
            r"(<p\b[^>]*>)",
            rf"{TITLE_HTML}\n\1",
            raw,
            count=1,
            flags=re.IGNORECASE,
        )
        if count:
            path.write_text(updated, encoding="utf-8")
            print(f"Inserted bold neon green title in {path}")
        else:
            print(f"No <p> tag found in {path}; skipped.")
