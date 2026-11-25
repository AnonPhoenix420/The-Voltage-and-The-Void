import argparse
import os
import re

NEON_GREEN_FOOTER = (
    '<footer class="bombshell-footer" data-neon-footer="true" '
    'style="color: #39ff14; text-shadow: 0 0 8px rgba(57, 255, 20, 0.55); '
    'text-align: center; padding: 1.25rem 1rem; font-family: monospace;">'
    '© 2026 Bombshell Wire. Open Source &amp; Uncensored.'
    '</footer>'
)

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <link rel="stylesheet" href="neon-nav.css">
</head>
<body>
  <!-- TOP NAV -->
  <div class="unified-nav-wrap" data-unified-nav="true">
    <div class="unified-nav-row">
      <a class="neon-blue-btn" href="phantom-index.html">⚡ Phantom Index</a>
      <a class="neon-blue-btn" href="{prev_page}">← Previous Page</a>
      <a class="neon-blue-btn" href="{next_page}">Next Page →</a>
      <a class="neon-blue-btn" href="{first_page}">1st Page</a>
      <a class="neon-blue-btn" href="{last_page}">Last Page</a>
      <a class="neon-blue-btn" href="{prev_chapter}">← Previous Chapter</a>
      <a class="neon-blue-btn" href="{next_chapter}">Next Chapter →</a>
    </div>
  </div>

  <main>
    <section>
      <p>Replace this placeholder paragraph with your scene text.</p>
    </section>
  </main>

  <!-- BOTTOM NAV -->
  <div class="unified-nav-wrap unified-bottom-nav" data-unified-bottom-nav="true">
    <div class="unified-nav-row">
      <a class="neon-blue-btn" href="phantom-index.html">⚡ Phantom Index</a>
      <a class="neon-blue-btn" href="{prev_page}">← Previous Page</a>
      <a class="neon-blue-btn" href="{next_page}">Next Page →</a>
      <a class="neon-blue-btn" href="{first_page}">1st Page</a>
      <a class="neon-blue-btn" href="{last_page}">Last Page</a>
      <a class="neon-blue-btn" href="{prev_chapter}">← Previous Chapter</a>
      <a class="neon-blue-btn" href="{next_chapter}">Next Chapter →</a>
    </div>
  </div>

  {footer}
</body>
</html>
"""

def scaffold_page(args):
    if os.path.exists(args.output_file):
        raise FileExistsError(f"{args.output_file} already exists; refusing to overwrite.")

    html = PAGE_TEMPLATE.format(
        title=args.title,
        prev_page=args.prev_page,
        next_page=args.next_page,
        first_page=args.first_page,
        last_page=args.last_page,
        prev_chapter=args.prev_chapter,
        next_chapter=args.next_chapter,
        footer=NEON_GREEN_FOOTER,
    )
    with open(args.output_file, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Created {args.output_file}")

def audit_files(pattern):
    for fn in sorted(__import__("glob").glob(pattern)):
        with open(fn, "r", encoding="utf-8", errors="replace") as f:
            txt = f.read()
        navs = len(re.findall(r'data-unified-bottom-nav=["\']true["\']', txt))
        footers = len(re.findall(r'data-neon-footer=["\']true["\']', txt))
        orphan = len(re.findall(r"<footer>\s*</div>", txt, flags=re.S | re.I))
        print(f"{fn:26s} | bottom_nav={navs} | neon_footer={footers} | orphan_footer={orphan}")

def main():
    parser = argparse.ArgumentParser(description="Scaffold and audit standardized story HTML pages.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sc = sub.add_parser("new", help="Create a new standardized HTML page")
    sc.add_argument("output_file", help="Target filename, e.g. chapter-10-page-1.html")
    sc.add_argument("--title", default="The Voltage and The Void")
    sc.add_argument("--prev-page", default="chapter-9-page-16.html")
    sc.add_argument("--next-page", default="phantom-index.html")
    sc.add_argument("--first-page", default="chapter-10-page-1.html")
    sc.add_argument("--last-page", default="chapter-10-page-1.html")
    sc.add_argument("--prev-chapter", default="chapter-9-page-1.html")
    sc.add_argument("--next-chapter", default="phantom-index.html")

    au = sub.add_parser("audit", help="Check nav and footer counts across matching HTML files")
    au.add_argument("pattern", nargs="?", default="chapter-*-page-*.html")

    args = parser.parse_args()
    if args.cmd == "new":
        scaffold_page(args)
    elif args.cmd == "audit":
        audit_files(args.pattern)

if __name__ == "__main__":
    main()
