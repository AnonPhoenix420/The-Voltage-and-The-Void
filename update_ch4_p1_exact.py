from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 1 — Into the Valley of Death</h2>'
)

PARAGRAPHS = [
    "The descent from the ridge into the **Valley of Death** swallowed the four survivors in a wasteland of bleached salt crust, razor-edged volcanic scree, and dry alkaline dust that clung to every breath. Before the first gray streak of dawn touched the eastern mesas, the freezing desert wind cut straight through sweat-soaked fatigues, chilling Reyes until his teeth rattled violently against the torn rag clenched between his jaws. Every step on his splinted, shattered leg tore a muffled groan from his chest as Kyle and Marcus took turns bearing his weight across jagged basalt shelves and ankle-twisting washes, moving at a grueling crawl where a single misplaced boot could bring two men crashing down onto stone sharp enough to shred bone.",
    "By mid-morning, the desert turned from freezing dark into a blinding white furnace. Sunlight hammered off the salt flats with merciless glare, baking the air until heat shimmered like liquid glass across the basin floor and turned their remaining canteens into warm, metallic sips doled out one capful at a time. Salt crust split beneath their boots into chalky powder that burned dry throats and cracked skin, while Marcus kept his carbine slung low to save strength, squinting through dust-caked lashes at the distant canyon mouth where **Titan missile silo 2** lay buried beneath rock and desert scrub.",
    "Elena walked just behind Kyle with her portable rig tucked tight against her ribs under a folded desert scarf to keep the screen readable in the glare, watching faint interference ripple across the display whenever **STARLINK** carrier signals bent through **the bleed**. Even out in the dead center of the basin, **CYPH3R** continued sweeping regional telemetry—pinging distant **FLOCK SAFETY** highway relays and riding low-frequency **HAARP** and **DEW** atmospheric harmonics that made the hair on her arms prickle before the air even shifted. Worse, a high-altitude reconnaissance pass carved a thin white contrail miles to the north, forcing all four of them flat into a shallow, blistering alkali gully until the drone's thermal sweep moved past the ridge.",
    "Hours blurred into a rhythm of dust, pain, and raw stubbornness—one painful yard after another across the **Valley of Death** while Reyes's soaked bandage darkened with fresh blood and Kyle's boots left a faint, dragging trail in the pale grit. By late afternoon, with lips split and water nearly gone, they finally reached the shadowed mouth of the limestone canyon leading toward **Titan missile silo 2** and **Phoenix**, only to find the rusted perimeter fence torn inward and fresh, heavy track marks pressed deep into the red sand ahead of them.",
]

path = Path("chapter-4-page-1.html")
if not path.exists():
    print("Missing chapter-4-page-1.html")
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
    print("Updated chapter-4-page-1.html with neon green chapter title, white page title, and exact paragraphs.")
