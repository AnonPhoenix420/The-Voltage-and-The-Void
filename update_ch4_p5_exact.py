from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 5 — Black Sand and Ruin</h2>'
)

PARAGRAPHS = [
    "Gray ash settled over the lip of the crater like falling snow as Kyle wiped soot from his eyes with a blackened forearm, his jaw locked hard enough to grind teeth as the smell of burnt fat, ozone, and vitrified stone hung heavy in the desert air. Reyes was gone—erased in a single flash of **DEW** fury—and the silence left behind in the gulch felt heavier than the gunfire had been a minute before. **Titan missile silo 2** still sat out across the broken badlands ahead, yet the sheer scale of what had just happened made every step feel like walking into the mouth of a furnace.",
    "Marcus pulled himself up onto one knee beside Elena, checking her face and hands in the dim, ash-choked light before his fingers briefly squeezed hers over the strap of her rig. She didn't pull away or break down; she wiped a streak of black grit from her cheek, set her jaw, and kept her eyes locked on the glowing display as **STARLINK** signal bursts fractured across **the bleed**. **CYPH3R** flagged fresh movement along the ridge line while low-frequency **HAARP** pressure pressed down on the canyon floor like an iron lid.",
    "\"Three of us now—stay tight to the rock and keep moving,\" Kyle rasped, working the bolt of his carbine as loose shale rattled down the steep slope into the wash. They climbed out of the smoking gulch into a stretch of black volcanic sand and shattered basalt where wind howled across the open expanse like a living thing. Every shadow along the broken ridge line carried the threat of another **DEW** lock or a sudden burst of automatic fire from something waiting in the dark.",
    "Marcus kept his rifle angled forward and slightly ahead of Elena as they picked their way across the jagged basalt plates, his eyes sweeping the high ground while his shoulder stayed ready to shield her if the sky lit up again. Ahead, through heat haze and drifting alkali dust, the outer ridges of the **Titan missile silo 2** sector began to rise out of the badlands—still far enough away that every yard toward it had to be paid for in blood and sweat.",
]

path = Path("chapter-4-page-5.html")
if not path.exists():
    print("Missing chapter-4-page-5.html")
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
    print("Updated chapter-4-page-5.html with neon green chapter title, white page title, and exact paragraphs.")
