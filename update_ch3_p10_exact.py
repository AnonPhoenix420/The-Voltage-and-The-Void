from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 10 — The Road to Titan Missile Silo 2</h2>'
)

PARAGRAPHS = [
    "With the van wrecked and dead in the wash, Kyle shouldered his pack and adjusted his grip on his rifle as the survivors pushed out onto the open desert on foot under a sky thick with drifting ash and cold stars. Reyes limped hard beside him on a bandaged, shattered leg—leaning heavily on Kyle's shoulder and a makeshift crutch while gritting his teeth through every agonizing step over jagged basalt and loose alkali gravel. Ahead of them lay miles of exposed salt flats and broken canyon country leading toward **Titan missile silo 2**, a deep underground stronghold that only Sergeant Kyle knew how to reach without getting lost in the dark.",
    "Elena kept her portable rig slung across her chest, watching the dimmed display flicker whenever **STARLINK** packets warped against **the bleed** while **CYPH3R** routed sensor sweeps across the high desert. Even without the van's power bus, her rig picked up faint spikes from **FLOCK SAFETY** grid nodes along distant highway corridors and low-frequency hums carried across the basin by **HAARP** and **DEW** systems. Every ridge line felt exposed under the night sky, where a single thermal scan or overhead drone pass could turn a quiet stretch of desert into another slaughter.",
    "Marcus walked slightly off the flank with his carbine raised, scanning the dark sagebrush and rocky washes while keeping watch over Reyes's slowed pace and Elena's rig readouts. Behind them, the distant glow from the ruined basin had faded to a dull orange smudge against the horizon, yet the cold certainty remained that the system was already recalculating intercept vectors across the surrounding terrain. Ahead stretched the **Valley of Death**—a brutal, shelterless corridor of salt pan, razor-sharp volcanic rock, and freezing desert wind that stood between them and any chance of survival.",
    "Kyle stopped briefly at the edge of a dry arroyo to check compass bearings against the jagged silhouette of the distant mesas, pointing a blood-streaked hand toward the hidden canyon mouth leading to **Titan missile silo 2** and **Phoenix**. They were nearly out of water, dragging a wounded man at half speed, and racing a desert sunrise that would turn the open basin into a furnace—all for an underground door that might already be sealed shut when they got there.",
    "\"Keep moving—we've got to cross this valley before the sun comes up and the grid closes every pass around the mesas,\" Kyle said quietly, shifting Reyes's weight higher across his shoulder. Turning back into the biting desert wind, the small, battered group stepped off the ridge and began the long, agonizing walk into the valley below.",
]

path = Path("chapter-3-page-10.html")
if not path.exists():
    print("Missing chapter-3-page-10.html")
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
    print("Updated chapter-3-page-10.html with neon green chapter title, white page title, and exact paragraphs.")
