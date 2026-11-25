from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 4 — Ash in the Gulch</h2>'
)

PARAGRAPHS = [
    "Gunfire raked the blackened boulders in sharp, tearing bursts as Kyle shifted his weight behind the fractured stone, firing short controlled taps into the brush where dry sage snapped and smoked. Reyes slumped against the low ledge beside him with his breath coming in wet, rattling pulls, his ruined leg bent at an unnatural angle while dark blood soaked through the desert dust caking his fatigues. Every time the firing paused for a heartbeat, the low sub-audible thrum of **HAARP** pressure vibrated through the fillings in Marcus's teeth—heavier now, tighter against the sky above the badlands.",
    "Marcus kept his carbine leveled along the ridge line while his left hand slid back to touch Elena's shoulder, anchoring her against the scree as sharp splinters of stone kicked up from the boulder face. Elena's fingers flew across her rig controls, eyes narrow against the grit blowing across the gulch as **STARLINK** carrier noise spiked violently through **the bleed** and **CYPH3R** locked onto an incoming thermal signature above the rim. She didn't flinch when a round whined off the rock six inches from her elbow—she shoved the rig hard against her chest and locked eyes with Marcus in a flash of raw, wordless trust that cut right through the chaos.",
    "\"Down—flat, now!\" Kyle bellowed, his voice cutting over the crack of incoming rounds as a blinding violet-white **DEW** beam tore down out of the sky and slammed dead-center into the outcrop where Reyes was pinned. The air detonated in a flash of searing plasma that turned limestone to glowing slag and blasted a wall of superheated shockwave and shrapnel across the gulch. Reyes never even had time to scream before the concentrated plasma lance engulfed him whole, reducing cover, stone, and man to white-hot ash and drifting smoke in a fraction of a second.",
    "Heat hammered Marcus and Elena face-down into the scorched gravel as Kyle hauled himself clear of the blast wave with a ragged groan, choking on burnt ozone and fine ash. Where Reyes had been breathing seconds before, only a smoking crater of fused rock and drifting gray dust remained—leaving three survivors bleeding in the desert dirt with the worst of the badlands still ahead.",
]

path = Path("chapter-4-page-4.html")
if not path.exists():
    print("Missing chapter-4-page-4.html")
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
    print("Updated chapter-4-page-4.html with neon green chapter title, white page title, and exact paragraphs.")
