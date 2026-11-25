from pathlib import Path
import re

CH4_TITLE = (
    '<div class="ch4-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 4: TITAN SILO</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 7 — Last Rounds in the Valley</h2>'
)

PARAGRAPHS = [
    "Rounds hammered into the dirt and rock around them in ragged, tearing bursts as the drone pushed forward across the scorched ground between them and **Titan missile silo 2**, its heavy tracks chewing up gravel and dry scrub. Kyle fired from a kneeling brace behind the split boulder, jaw set hard as he fed his last full magazine into the carbine and called out distance markers toward the silo approach. Beside him, Elena crouched low with her rig braced against her knee, reading sharp **STARLINK** interference spikes through **the bleed** as **CYPH3R** flagged heat spiking inside the drone's drive core.",
    "Marcus shifted along a shallow trench a few yards ahead of Elena, keeping his body low and his rifle steady as hot brass kicked out against his sleeve. Whenever a burst forced them into a hard sprint between cover points, his eyes flicked back to Elena first—making sure she cleared the loose shale without tripping while he covered the open angle toward the machine. The desert heat pressed down like a weight as **HAARP** resonance thrummed somewhere high above the ridge, heavy and deliberate.",
    "\"Almost out—make every shot count!\" Kyle shouted over the crack of gunfire as his bolt locked back and he slapped a fresh magazine home with practiced muscle memory. The drone lunged across a strip of cracked stone, swinging its turret toward Marcus's trench with a high-pitched whine of servos charging for another sustained burst. Marcus held his breath, lined up the front sight post on the exposed sensor cluster and joint housing, and squeezed the trigger in tight, controlled bursts.",
    "Kyle and Marcus poured the rest of their reserve ammunition into the machine's upper chassis and drive assembly in a deafening roar of gunfire and smoking brass. Hydraulic fluid sprayed hot across the scorched rock, sparks erupted from the torn housing, and the drone's treads locked with a grinding shriek before it slumped sideways and went dead in the dust. Silence crashed back over the open ground—broken only by the hiss of cooling metal, heavy breathing, and the realization that their magazines were nearly dry.",
]

path = Path("chapter-4-page-7.html")
if not path.exists():
    print("Missing chapter-4-page-7.html")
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
    print("Updated chapter-4-page-7.html with neon green chapter title, white page title, and exact paragraphs.")
