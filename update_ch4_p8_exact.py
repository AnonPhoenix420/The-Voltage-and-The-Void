from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 8 — Blast Doors in Sight</h2>'
)

PARAGRAPHS = [
    "For a long, breathless minute, nothing moved over the cracked rock except grit skittering past the smoking treads of the dead drone. Kyle stayed down on one knee with his carbine lowered a fraction, eyes locked onto the heavy blast doors and reinforced concrete bulkheads of **Titan missile silo 2** a short distance ahead—visible through the dust and heat shimmer, yet still separated from them by open ground that offered no easy stride.",
    "Marcus exhaled slowly and lowered his barrel a notch before turning straight to Elena, his fingers finding hers for a brief, grounded grip in the quiet after the gunfire. Elena let out a shaky breath, wiped soot from her temple with the back of her wrist, and glanced back down at her rig display where **STARLINK** carrier noise still jagged through **the bleed**. **CYPH3R** showed brief telemetry blips pulsing from deep inside the silo sector ahead, while low **HAARP** pressure lingered like static before a storm.",
    "\"Blast doors are right there—don't get careless on the last stretch,\" Kyle muttered, checking the few loose rounds left in his pouches as they moved past the dead machine's twisted hull. The short distance between them and **Titan missile silo 2** looked close enough to taste, though broken concrete, craters, and exposed approach lanes meant every yard still carried real risk.",
    "Marcus kept pace beside Elena, his eyes working the approach toward the blast doors while his shoulder stayed close enough to steady her over the uneven ground. For a brief stretch the lull held, letting tension ease just enough in their chests to make them think they were moments from shelter—right before the sky began to tighten overhead.",
]

path = Path("chapter-4-page-8.html")
if not path.exists():
    print("Missing chapter-4-page-8.html")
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
    print("Updated chapter-4-page-8.html with neon green chapter title, white page title, and exact paragraphs.")
