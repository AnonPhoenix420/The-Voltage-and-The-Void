from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 3 — Scorched Stone and Badlands</h2>'
)

PARAGRAPHS = [
    "Inside the narrow drainage ditch, the air was thick with pulverized limestone, hot ash, and the sharp metallic tang of vaporized rock as Kyle hauled Reyes forward one agonizing yard at a time. Reyes's shattered leg dragged through the grit with every step, leaving a dark smear of blood across the pale stones while his knuckles turned white around the strap of his pack, refusing to drop his rifle even as cold sweat plastered his hair to his forehead. Still miles short of **Titan missile silo 2**, the canyon floor narrowed into jagged talus slopes and sun-baked badlands where every shadow looked like an ambush and every open stretch felt like a crosshair.",
    "Marcus moved just ahead of Elena along the upper lip of the wash, carbine pressed tight into his shoulder as he scanned the fractured rock ledges and scrub-choked gullies for movement. Whenever the terrain forced them across a gap in cover, his eyes snapped back to Elena first—checking her footing over the loose scree, steadying her elbow on slick rock, and keeping his body angled between her and the high rim without a wasted word. Elena kept pace right behind him with her portable rig locked against her chest, jaw set hard against the burning dust in her lungs as she watched the screen flicker with sharp spikes whenever **STARLINK** relay bursts collided with **the bleed**.",
    "\"We're lit up—it's got a lock on us!\" Elena snapped over the crunch of boots on shale as **CYPH3R** flagged fresh **STARLINK** signal spikes tearing through **the bleed** while low-frequency **HAARP** hums tightened overhead. Before Kyle could answer, a harsh crack of gunfire snapped from a rocky outcrop fifty yards ahead, sending chips of red sandstone flying inches from Marcus's collar and forcing all four of them diving for cover behind a cluster of blackened boulders.",
    "Round after round hammered the stone above their heads as Kyle returned controlled bursts toward the muzzle flashes in the scrub, shouting orders over the roar of gunfire and Reyes's ragged, wheezing breaths. Hot brass clattered across the scorched gravel as muzzle flash lit the choking dust—every second pinning them harder to the rock while **DEW** pressure built somewhere high above the ridge.",
]

path = Path("chapter-4-page-3.html")
if not path.exists():
    print("Missing chapter-4-page-3.html")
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
    print("Updated chapter-4-page-3.html with neon green chapter title, white page title, and exact paragraphs.")
