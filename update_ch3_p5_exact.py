from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 5 — Grenades, Rockets, and C4 in the Smoke</h2>'
)

PARAGRAPHS = [
    "With almost half the platoon already down in the blood-soaked alkali dust, the few men still able to pull a trigger or move through the smoke reached for whatever heavy ordnance hadn't gone up in the fuel fires. Near the wrecked supply rack, two surviving soldiers dragged out a shoulder-fired rocket launcher and a handful of fragmentation grenades while Vasquez slammed a brick of C4 onto the side of a crippled carrier and wired a quick-detonator with shaking, blood-slicked hands. Every movement in the open drew cold, mechanical tracking—optical heads swiveling toward heat and motion while rotary barrels chattered across the gravel and chewed up crates inches from their boots.",
    "A tracked autonomous robot rolled straight over a pile of smashed ammo boxes, its heavy front plow pushing burning debris and twisted metal ahead of its treads as its turret locked onto the men near the supply rack. One of the riflemen pulled the pin on a frag grenade and hurled it under the crawler's chassis just as the rocket gunner dropped onto one knee and fired a backblast-screaming rocket straight into the machine's upper sensor housing. The grenade detonated beneath the tracks in a sharp, concussive thud while the rocket tore through the robot's armor plate in a burst of white-hot sparks and black smoke, blowing one tread off its sprockets and sending the crippled machine spinning wildly into a burning stack of rations.",
    "Across the torn yard, Vasquez crawled low through ash and crimson mud to plant a second C4 charge against the lower chassis of a heavy autonomous crawler that was pinning down Reyes near the trench wall. Reyes gritted his teeth through searing pain in his leg, firing short bursts from his carbine to keep the machine's optical sensors occupied while Vasquez scrambled backward into a shallow ditch and triggered the charge. The blast ripped the crawler's drive assembly apart in a shower of flying steel, hydraulic fluid, and burning circuitry, dropping the hulking frame dead in the dirt as a ragged, hoarse shout tore from the few survivors still breathing.",
    "The triumph lasted barely two seconds before the AI's counterstrike hit with brutal, unforgiving speed. A loitering drone dove low out of the smoke with a live warhead and slammed straight into the pair of soldiers beside the rocket launcher, blowing them apart in a violent flash of fire and shrapnel that sprayed hot metal across the nearby rocks. Before the shockwave even cleared, two more autonomous units rolled out from behind the ruined command rig, their barrels locking onto the remaining men with cold precision as screams echoed across the darkening basin.",
]

path = Path("chapter-3-page-5.html")
if not path.exists():
    print("Missing chapter-3-page-5.html")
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
    print("Updated chapter-3-page-5.html with neon green chapter title, white page title, and exact paragraphs.")
