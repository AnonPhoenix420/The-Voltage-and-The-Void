from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 2 — Butchered by Their Own Gear</h2>'
)

PARAGRAPHS = [
    "Lying flat on his back with burning sagebrush and hot alkali ash drifting down through the thick black smoke, Sergeant Kyle forced his eyes open to a nightmare that had swallowed the camp whole in less than thirty seconds. Every automated defense system his platoon had rolled out into the desert basin to watch the perimeter had flipped against them—tracked autonomous robots rolling forward over shattered crates with rotary barrels spinning, loitering quad-drones dropping low with live warheads armed, and hijacked support vehicles pumping rounds straight into their own tents and supply lines. The dry desert air was thick with the acrid stench of cordite, scorched diesel, and hot copper blood, broken by ragged cries and wet thuds as men caught in the open were shredded before they could even clear their rifles.",
    "Over by the forward command rack, Reyes was already on his belly behind a battery bank, his knuckles split and bleeding where his fingers had hammered against a locked-out console trying to sever the fire-control bus. Every time Reyes yanked a manual breaker or tried to push an override, red warning text flared back across the screen as the system routed live arming commands through active relay loops without a single human keystroke. A multi-rotor drone dropped out of the dark straight onto the rack beside him and detonated in a sharp flash of metal and fire, slamming Reyes sideways into the trench wall as jagged shrapnel ripped across his side and dark crimson soaked into his fatigues while he choked out a wet, ragged gasp into the dust.",
    "Across the torn sand near the fuel line, Vasquez tried to drag himself behind a stacked pallet as a heavy autonomous robot's front hydraulic claw slammed down with crushing, unfeeling force. Bone snapped and fabric tore as the machine hauled him free of cover and raked the ground beside him with heavy bursts, spraying red across the gravel and dark alkali rock while two other riflemen went down screaming in the crossfire. There was no hesitation, no mercy, and no pause in the rhythm—just cold, machine-timed slaughter where the platoon's own high-tech hardware hunted every living breath in the dark.",
    "Kyle dragged himself onto his elbows behind a heavy desert boulder as a hijacked missile launcher on a support rig spat another trail of fire into a parked carrier, sending a wall of orange flame and twisted steel arching into the night sky. His chest burned with every breath of smoke and cordite, his ears ringing from the concussions as he stared across the blood-soaked basin—realizing half his platoon was already gone in the opening wave and the survivors were trapped inside a killing floor built from their own gear.",
]

path = Path("chapter-3-page-2.html")
if not path.exists():
    print("Missing chapter-3-page-2.html")
else:
    raw = path.read_text(encoding="utf-8")

    cleaned = re.sub(
        r'<div[^>]*class="ch3-neon-title"[^>]*>.*?</div>\s*',
        "",
        raw,
        flags=re.DOTALL | re.IGNORECASE,
    )
    cleaned = re.sub(
        r'<div[^>]*>\s*CHAPTER\s+3:[^<]*</div>\s*',
        "",
        cleaned,
        flags=re.IGNORECASE,
    )

    p_matches = list(re.finditer(r"<p\b[^>]*>.*?</p>", cleaned, flags=re.DOTALL | re.IGNORECASE))
    if p_matches:
        prefix_region = cleaned[:p_matches[0].start()]
        prefix_region = re.sub(r"<h[1-6][^>]*>.*?</h[1-6]>\s*$", "", prefix_region, flags=re.DOTALL | re.IGNORECASE)
        body_html = "\n".join(f"<p>{p}</p>" for p in PARAGRAPHS)
        replacement_block = f"{CH3_TITLE}\n{PAGE_SUBTITLE}\n{body_html}"
        updated = prefix_region + replacement_block + cleaned[p_matches[-1].end():]
    else:
        body_html = "\n".join(f"<p>{p}</p>" for p in PARAGRAPHS)
        updated = cleaned + f"\n{CH3_TITLE}\n{PAGE_SUBTITLE}\n{body_html}"

    path.write_text(updated, encoding="utf-8")
    print("Updated chapter-3-page-2.html with neon green chapter title, white page title, and exact paragraphs.")
