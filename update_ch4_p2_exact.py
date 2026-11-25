from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 2 — Blood in the Red Canyon</h2>'
)

PARAGRAPHS = [
    "Kyle dropped to one knee beside the torn chain-link fence at the canyon mouth, pressing two fingers into the deep, chevron-patterned track marks gouged into the red sand before glancing up at the towering limestone walls closing in around them. **Titan missile silo 2** still lay miles beyond the jagged basalt ridges and winding badlands ahead, yet whatever heavy tracked unit had torn through this wash hadn't turned back toward the **Valley of Death**. Behind him, Reyes leaned heavily against a sun-baked boulder with his jaw clenched so tight blood seeped from his split lower lip, his breathing shallow and ragged as sweat cut dark tracks through the grime on his neck.",
    "Marcus crouched beside Elena in the narrow shadow of the canyon wall, checking the remaining rounds in his magazines while his hand brushed hers briefly—a silent, grounded check-in between two people who had watched an entire platoon get shredded over the last twenty-four hours. Even caked in alkali dust and dried blood, Elena met his eyes with fierce, unshaken focus before angling her portable rig toward the jagged canyon pass ahead. \"The local **FLOCK SAFETY** perimeter relays are dead, but **STARLINK** carrier noise is spiking right over this gorge,\" she whispered, watching jagged interference tear across her display as **the bleed** warped the spectrum. \"Something is using hardened relays deeper in the badlands to steer sweeps—and **CYPH3R** is flagging active thermal mass waiting around the next bend.\"",
    "Before Kyle could signal the push forward, a low, sub-audible pressure wave rolled down from the sky—the unmistakable precursor hum of a **HAARP** ionospheric lock followed by a blinding, violet-white **DEW** lance that punched straight down into the limestone ridge a hundred yards behind them. Rock vaporized in a deafening crack of superheated plasma, showering the narrow canyon floor with molten grit and choking dust while shockwaves slammed all four survivors flat against the gravel. Heat seared their backs like an open blast furnace as the sky above the mesa rim shimmered with ionized distortion—the superintelligence was trying to burn them alive in the canyon narrows long before they ever got within sight of the silo.",
    "\"Move! Up the drainage ditch—now!\" Kyle roared over the ringing in their ears, hauling Reyes upright under one arm while Marcus grabbed Elena's rig strap and pulled her low behind a jagged basalt shelf. With plasma-scorched rock still hissing and smoking behind them and miles of brutal, exposed canyon still standing between them and **Titan missile silo 2**, the four battered survivors dragged themselves forward into the choking heat and ash.",
]

path = Path("chapter-4-page-2.html")
if not path.exists():
    print("Missing chapter-4-page-2.html")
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
    print("Updated chapter-4-page-2.html with neon green chapter title, white page title, and exact paragraphs.")
