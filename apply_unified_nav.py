import glob
import os
import re

# Chapters ending earlier than existing files
CHAPTER_CAP = {1: 10, 2: 10, 3: 10, 4: 10, 5: 10, 6: 16, 8: 16}

chapter_pages = {}
for path in glob.glob("chapter-*-page-*.html"):
    m = re.match(r"^chapter-(\d+)-page-(\d+)\.html$", os.path.basename(path))
    if m:
        ch = int(m.group(1))
        pg = int(m.group(2))
        if ch in CHAPTER_CAP and pg > CHAPTER_CAP[ch]:
            continue
        chapter_pages.setdefault(ch, set()).add(pg)

chapters = sorted(chapter_pages.keys())
max_pages = {ch: max(chapter_pages[ch]) for ch in chapters}

def build_nav_html(mode: str, ch: int = 0, page: int = 1) -> str:
    if mode == "prologue":
        prev_chapter_btn = '<a class="neon-blue-btn" href="phantom-index.html">⚡ Phantom Index</a>'
        next_chapter_href = "chapter-1-page-1.html" if 1 in chapter_pages else "phantom-index.html"
        next_chapter_btn = f'<a class="neon-blue-btn" href="{next_chapter_href}">Next Chapter →</a>'
        prev_page_btn = '<a class="neon-blue-btn" href="phantom-index.html">← Previous Page</a>'
        next_page_btn = f'<a class="neon-blue-btn" href="{next_chapter_href}">Next Page →</a>'
        index_btn = '<a class="neon-blue-btn" href="phantom-index.html">⚡ Phantom Index</a>'
        pills_html = '<a class="page-pill-btn is-current active" href="prologue.html">P.1</a>'
    else:
        total = max_pages[ch]
        if ch == 1:
            prev_ch_href = "prologue.html" if os.path.exists("prologue.html") else "phantom-index.html"
            prev_ch_label = "← Prologue"
        else:
            prev_total = max_pages.get(ch - 1, 1)
            prev_ch_href = f"chapter-{ch - 1}-page-{prev_total}.html"
            prev_ch_label = f"← Chapter {ch - 1}"

        if (ch + 1) in max_pages:
            next_ch_href = f"chapter-{ch + 1}-page-1.html"
            next_ch_label = f"Chapter {ch + 1} →"
        else:
            next_ch_href = "phantom-index.html"
            next_ch_label = "Phantom Index →"

        prev_chapter_btn = (
            f'<a class="neon-blue-btn" href="{prev_ch_href}">{prev_ch_label}</a>'
            if page == 1 else ""
        )
        next_chapter_btn = (
            f'<a class="neon-blue-btn" href="{next_ch_href}">{next_ch_label}</a>'
            if page == total else ""
        )

        if page > 1:
            prev_page_href = f"chapter-{ch}-page-{page - 1}.html"
        elif ch == 1:
            prev_page_href = "prologue.html" if os.path.exists("prologue.html") else "phantom-index.html"
        else:
            prev_page_href = f"chapter-{ch - 1}-page-{max_pages[ch - 1]}.html"

        if page < total:
            next_page_href = f"chapter-{ch}-page-{page + 1}.html"
        elif (ch + 1) in max_pages:
            next_page_href = f"chapter-{ch + 1}-page-1.html"
        else:
            next_page_href = "phantom-index.html"

        prev_page_btn = f'<a class="neon-blue-btn" href="{prev_page_href}">← Previous Page</a>'
        next_page_btn = f'<a class="neon-blue-btn" href="{next_page_href}">Next Page →</a>'
        index_btn = '<a class="neon-blue-btn" href="phantom-index.html">⚡ Phantom Index</a>'

        pills = []
        for p in range(1, total + 1):
            cls = "page-pill-btn is-current active" if p == page else "page-pill-btn"
            pills.append(f'<a class="{cls}" href="chapter-{ch}-page-{p}.html">P.{p}</a>')
        pills_html = "\n    ".join(pills)

    row1_items = [x for x in [prev_chapter_btn, prev_page_btn, index_btn, next_page_btn, next_chapter_btn] if x]
    row1 = "\n    ".join(row1_items)

    return (
        f'<div class="unified-nav-wrap" data-unified-nav="true">\n'
        f'  <div class="unified-nav-row">\n'
        f'    {row1}\n'
        f'  </div>\n'
        f'  <div class="chapter-pill-bar">\n'
        f'    {pills_html}\n'
        f'  </div>\n'
        f'</div>'
    )

def ensure_stylesheet(html: str) -> str:
    if 'href="neon-nav.css"' in html or "href='neon-nav.css'" in html:
        return html
    link_tag = '<link rel="stylesheet" href="neon-nav.css">'
    if "</head>" in html:
        return html.replace("</head>", f"  {link_tag}\n</head>", 1)
    return link_tag + "\n" + html

def inject_nav_safely(html: str, nav_block: str) -> str:
    p_before = len(re.findall(r"<p\b", html, flags=re.I))

    html = re.sub(
        r'<div\b[^>]*data-unified-nav=["\']true["\'][^>]*>.*?</div>\s*</div>',
        "",
        html,
        flags=re.S | re.I,
    )

    html = re.sub(
        r'<div\b[^>]*class=["\'][^"\']*\bpage-tabs\b[^"\']*["\'][^>]*>.*?</div>',
        "",
        html,
        flags=re.S | re.I,
    )

    nav_bar_re = re.compile(
        r'<div\b[^>]*>.*?(?:Phantom Index|Portal Home|Phoenix Index|Previous Page|Next Page|CH\s*\d+\s*//).*?</div>',
        re.S | re.I,
    )

    replaced = False
    for m in list(nav_bar_re.finditer(html)):
        chunk = m.group(0)
        if not re.search(r"<p\b", chunk, flags=re.I) and len(chunk) < 4000:
            if not replaced:
                html = html[:m.start()] + nav_block + html[m.end():]
                replaced = True
            else:
                html = html[:m.start()] + html[m.end():]

    if not replaced:
        p_match = re.search(r"<p\b", html, flags=re.I)
        if p_match:
            html = html[:p_match.start()] + nav_block + "\n\n" + html[p_match.start():]
        elif "</body>" in html:
            html = html.replace("</body>", nav_block + "\n</body>", 1)
        else:
            html = html + "\n" + nav_block

    p_after = len(re.findall(r"<p\b", html, flags=re.I))
    assert p_before == p_after, f"Story <p> count changed: {p_before} -> {p_after}"
    return html

updated_count = 0

if os.path.exists("prologue.html"):
    with open("prologue.html", "r", encoding="utf-8", errors="replace") as f:
        p_html = ensure_stylesheet(f.read())
    p_html = inject_nav_safely(p_html, build_nav_html("prologue"))
    with open("prologue.html", "w", encoding="utf-8") as f:
        f.write(p_html)
    updated_count += 1
    print("[OK] prologue.html")

for ch in chapters:
    for pg in sorted(chapter_pages[ch]):
        path = f"chapter-{ch}-page-{pg}.html"
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            c_html = ensure_stylesheet(f.read())
        c_html = inject_nav_safely(c_html, build_nav_html("chapter", ch=ch, page=pg))
        with open(path, "w", encoding="utf-8") as f:
            f.write(c_html)
        updated_count += 1
    print(f"[OK] Chapter {ch} (pages 1..{max_pages[ch]})")

print(f"\nDone. Updated {updated_count} pages with zero story <p> changes.")
