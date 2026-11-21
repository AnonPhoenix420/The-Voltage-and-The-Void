import re
from bs4 import BeautifulSoup

TOTAL_PAGES = 10

def build_action_bar(page: int) -> str:
    prev_page_href = f"chapter-1-page-{page - 1}.html" if page > 1 else None
    next_page_href = f"chapter-1-page-{page + 1}.html" if page < TOTAL_PAGES else None

    start_control = (
        '<span class="nav-btn" style="opacity: 0.4;">← Start</span>'
        if page == 1 else
        '<a class="nav-btn" href="chapter-1-page-1.html">← Start</a>'
    )
    prev_control = (
        f'<a class="nav-btn" href="{prev_page_href}">← Prev Page</a>'
        if prev_page_href else
        '<span class="nav-btn" style="opacity: 0.4;">← Prev Page</span>'
    )
    next_control = (
        f'<a class="nav-btn" href="{next_page_href}">Next Page →</a>'
        if next_page_href else
        '<span class="nav-btn" style="opacity: 0.4;">Next Page →</span>'
    )

    return f"""<div class="ch1-action-bar" data-ch1-buttons="action" style="border-top: 1px dashed var(--border-color); border-bottom: 1px dashed var(--border-color); padding: 1rem 0; margin-bottom: 1.5rem; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 0.5rem; align-items: center;">
  <a class="nav-btn" href="phantom-index.html" style="background: var(--terminal-green); color: #000; font-weight: bold;">⚡ Phantom Index</a>
  <a class="nav-btn" href="../index.html">🏠 Portal Home</a>
  {start_control}
  {prev_control}
  <span style="color: var(--terminal-green); font-family: monospace; font-size: 0.85rem;">CH 1 // P-{page}/{TOTAL_PAGES}</span>
  {next_control}
</div>"""

def build_page_tabs(page: int) -> str:
    tabs = []
    for p in range(1, TOTAL_PAGES + 1):
        is_active = (p == page)
        active_cls = " active" if is_active else ""
        active_style = ' style="background: var(--terminal-green); color: #000; font-weight: bold;"' if is_active else ""
        tabs.append(f'<a class="nav-btn{active_cls}" href="chapter-1-page-{p}.html"{active_style}>P.{p}</a>')
    return f'<div class="page-tabs" data-ch1-buttons="tabs">\n  ' + "\n  ".join(tabs) + "\n</div>"

# Save a reusable button tab snippet for Chapter 1 reference
with open("ch1-button-tabs.html", "w", encoding="utf-8") as f:
    f.write("<!-- Reusable Chapter 1 button tab reference (replace __PAGE__ with 1..10) -->\n")
    f.write(build_page_tabs(1) + "\n")

for page in range(1, TOTAL_PAGES + 1):
    path = f"chapter-1-page-{page}.html"
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    before_p = len(soup.find_all("p"))

    # Replace existing .page-tabs blocks
    existing_tabs = soup.find_all("div", class_="page-tabs")
    for idx, tab_div in enumerate(existing_tabs):
        replacement = BeautifulSoup(build_page_tabs(page), "html.parser")
        tab_div.replace_with(replacement)

    # Replace existing dashed action bars (containing Phantom Index / Portal Home / CH 1 //)
    action_bars = []
    for div in soup.find_all("div"):
        txt = div.get_text(" ", strip=True)
        if ("Phantom Index" in txt or "Portal Home" in txt) and len(div.find_all("p")) == 0 and len(div.find_all("div")) == 0:
            if any(k in txt for k in ["Start", "Prev Page", "Next Page", "CH 1 //"]):
                action_bars.append(div)

    for bar in action_bars:
        replacement = BeautifulSoup(build_action_bar(page), "html.parser")
        bar.replace_with(replacement)

    after_p = len(soup.find_all("p"))
    assert before_p == after_p, f"Story <p> count changed in {path}: {before_p} -> {after_p}"

    with open(path, "w", encoding="utf-8") as f:
        f.write(str(soup))

    print(f"[OK] {path}: tabs={len(existing_tabs)}, action_bars={len(action_bars)}, <p> tags={after_p}")
