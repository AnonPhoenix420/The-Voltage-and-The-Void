from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 9 — Short of the Blast Doors</h2>'
)

PARAGRAPHS = [
    "With the dead drone behind them and the heavy blast doors of **Titan missile silo 2** looming a short distance ahead, Kyle picked up the pace to a fast, driving trot. \"Move—keep it moving while we've got momentum!\" he called back over his shoulder, carbine held ready as he led them across the short final stretch of broken rock and scorched earth. Behind him, Marcus and Elena pushed hard to keep up, boots pounding the ground as the massive steel blast doors and reinforced concrete bulkheads grew larger in their sights.",
    "Elena ran with her rig strapped tight against her chest, breath burning in her throat as **CYPH3R** pinged sharp **STARLINK** spikes cutting across **the bleed** and low **HAARP** pressure tightened the air around their ears. Marcus stayed right at her flank, pace matched to hers step for step, scanning the approach toward the blast doors and glancing over to make sure her footing stayed sure over the rough ground. They were right there—close enough to make out heavy seams and scorched armor on the silo doors—yet still across enough open ground that reaching them wouldn't come easy.",
    "\"Almost on the blast doors—stay together!\" Kyle barked, angling his barrel toward the heavy entry housing ahead where shadow cut across the concrete. For a brief second their stride felt strong enough to carry them right up to the steel, outrunning the **DEW** threat before another trap could spring. Then a sharp, high-pitched rush tore through the air above them—the unmistakable scream of incoming missiles dropping out of the sky.",
]

path = Path("chapter-4-page-9.html")
if not path.exists():
    print("Missing chapter-4-page-9.html")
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
    print("Updated chapter-4-page-9.html with neon green chapter title, white page title, and exact paragraphs.")
