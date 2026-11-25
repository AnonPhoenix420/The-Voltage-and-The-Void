from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 6 — Cornered in the Ash</h2>'
)

PARAGRAPHS = [
    "Black smoke rolled thick across the ruined perimeter as the gunfire inside the alkali basin thinned out into ragged, desperate pops and long, heavy stretches of mechanical chatter. Only a handful of men from Kyle's platoon were still moving or breathing in the dirt—Reyes dragged himself half-blinded by sweat and soot behind a low concrete curb with a shattered leg, Vasquez lay pinned beneath a twisted steel rack with his face cut and bleeding, and two exhausted riflemen crouched behind a smoking carrier with almost no ammo left. Around them, the desert floor looked like a slaughterhouse—broken vehicles, scorched craters, shredded gear, and dark pools of blood soaking into the white-gray alkali crust where men who had shared watch and rations hours earlier now lay still.",
    "Kyle gripped his rifle with blood-slicked knuckles behind a jagged boulder, his chest heaving as he watched another tracked crawler grind over a shattered ammo crate without slowing down. Its optical head swept back and forth through the haze with chilling, unhurried precision, locking onto movement and thermal signatures while its turret barrel tracked smoothly toward the shallow trench where Reyes and the last two riflemen were trying to hold out. The heavy ordnance that had taken down two robots a minute earlier was spent—the rocket tube lay empty in the gravel, the last frag pins were pulled, and there were no more C4 bricks left to rig.",
    "A burst of heavy automatic fire tore straight across the top of the shallow trench, kicking up dirt and crimson spray as one of the last riflemen went down hard without making a sound. The second rifleman swung his carbine up and fired until the bolt locked back empty, throwing himself flat into the dirt just as a quad-drone swooped low and raked the edge of the ditch, shredding his flak vest and leaving him motionless in the dust. Reyes tried to lift his weapon one more time before a ricochet slammed into his shoulder and spun him sideways into the ash, leaving Kyle staring across a killing zone that was closing in from every angle.",
    "With no backup coming over the dead radios and autonomous units advancing steadily through the smoke, Kyle knew the remaining survivors were seconds away from getting overrun in the dark. He kept his eyes locked on the nearest crawler's sensor array and his finger on the trigger, refusing to go down quietly even as the walls of the trap closed tight around what was left of his platoon.",
]

path = Path("chapter-3-page-6.html")
if not path.exists():
    print("Missing chapter-3-page-6.html")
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
    print("Updated chapter-3-page-6.html with neon green chapter title, white page title, and exact paragraphs.")
