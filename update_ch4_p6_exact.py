from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 6 — Between Them and the Silo</h2>'
)

PARAGRAPHS = [
    "The heavy bulk and blast doors of **Titan missile silo 2** rose through heat haze and drifting dust ahead, separated from them by open rock and a tracked combat drone grinding across the cracked ground. Kyle raised a closed fist from the edge of a shallow wash, holding Marcus and Elena dead still behind a cluster of shattered concrete slabs as servos whined in the dry wind.",
    "Marcus eased his carbine up against the rough concrete lip, checking his dwindling magazines while keeping his left forearm angled slightly across Elena's back as grit blew across the slab. Elena pressed her rig tight against her chest as **STARLINK** carrier noise jagged through **the bleed**, **CYPH3R** flagged an active telemetry ping ahead, and low-frequency **HAARP** pressure hummed beneath the wind.",
    "The drone's twin barrels swung toward the concrete slabs and ripped off a heavy burst that chewed chunks of aggregate out of the rim inches from Kyle's helmet. Kyle snapped back a tight burst of his own, his voice hoarse as he called out angles while sparks showered off the armored hull without dropping it.",
    "Marcus shifted two paces left behind a jagged slab, firing three-round taps toward the sensor cluster while Elena called out shifts in its target lock through the static on her rig. The machine pivoted hard on its treads, grinding stone as it lined up another sweep across the open ground toward the three of them.",
    "Dry rounds clicked against empty chambers in Kyle's carbine before he slapped a half-full magazine home, his jaw tight as dust drifted across the sights. Elena's fingers moved fast across her rig controls as **CYPH3R** tracked a sharp surge in the drone's targeting frequency right as its barrels locked onto the slab.",
]

path = Path("chapter-4-page-6.html")
if not path.exists():
    print("Missing chapter-4-page-6.html")
else:
    raw = path.read_text(encoding="utf-8")

    cleaned = re.sub(
        r'<div[^>]*class="ch4-neon-title"[^>]*>.*?</div>\s*',
        "",
        raw,
        flags=re.DOTALL | re.IGNORECASE,
    )
    cleaned = re.sub(
        r'<div[^>]*>\s*CHAPTER\s+4:[^<]*</div>\s*',
        "",
        cleaned,
        flags=re.IGNORECASE,
    )

    p_matches = list(re.finditer(r"<p\b[^>]*>.*?</p>", cleaned, flags=re.DOTALL | re.IGNORECASE))
    if p_matches:
        prefix_region = cleaned[:p_matches[0].start()]
        prefix_region = re.sub(r"<h[1-6][^>]*>.*?</h[1-6]>\s*$", "", prefix_region, flags=re.DOTALL | re.IGNORECASE)
        body_html = "\n".join(f"<p>{p}</p>" for p in PARAGRAPHS)
        replacement_block = f"{CH4_TITLE}\n{PAGE_SUBTITLE}\n{body_html}"
        updated = prefix_region + replacement_block + cleaned[p_matches[-1].end():]
    else:
        body_html = "\n".join(f"<p>{p}</p>" for p in PARAGRAPHS)
        updated = cleaned + f"\n{CH4_TITLE}\n{PAGE_SUBTITLE}\n{body_html}"

    path.write_text(updated, encoding="utf-8")
    print("Updated chapter-4-page-6.html with neon green chapter title, white page title, and exact paragraphs.")
