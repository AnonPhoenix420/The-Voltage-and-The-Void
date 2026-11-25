from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 10 — Fire from the Sky</h2>'
)

PARAGRAPHS = [
    "A streak of missiles hacked from a nearby silo tore down out of the sky, slamming straight into Kyle with a blinding flash and a thunderous detonation that blew the rock beneath him apart. The impact obliterated Kyle in a violent burst of fire, smoke, and shockwave, sending shredded straps, twisted metal, charred stone, and torn remains flying outward across the cratered ground while hot ash and debris rained over the blast zone.",
    "The concussion slammed Marcus and Elena sideways onto the scorched stone as burning shrapnel tore through the air around them. A jagged strike ripped into Elena's leg with searing, agonizing pain that buckled her knee and soaked her torn pant leg in blood, while a sharp gash sliced across Marcus's side and burned his arm as blistering heat scorched his back; hot tears cut tracks down both of their soot-streaked faces as shock and grief hit them watching Kyle wiped out before their eyes.",
    "Through the choking smoke, roaring flames, and falling chunks of concrete ahead, **Phoenix** lunged out from the heavy threshold of **Titan missile silo 2**, grabbing Marcus and hauling the injured Elena by her harness with desperate force. **Phoenix** dragged them across the burning ground and pulled them through the massive blast doors just as a wall of roaring fire and searing blast heat surged over the entry, **Phoenix** slamming the heavy steel doors shut a split second before the flames could incinerate them all.",
]

path = Path("chapter-4-page-10.html")
if not path.exists():
    print("Missing chapter-4-page-10.html")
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
    print("Updated chapter-4-page-10.html with neon green chapter title, white page title, and exact paragraphs.")
