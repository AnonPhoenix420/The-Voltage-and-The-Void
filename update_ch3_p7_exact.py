from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 7 — Marcus and Elena Break In</h2>'
)

PARAGRAPHS = [
    "Just as the nearest tracked crawler swung its rotary barrel toward the shallow trench where Reyes lay bleeding, two harsh beams of light cut low across the alkali basin and slammed straight through the drifting smoke. A battered utility van bounced hard over deep craters and sagebrush roots outside the perimeter, its tires throwing up thick plumes of pale dust while the engine roared at full throttle over the distant thunder of burning fuel and ordnance. Behind cover, Kyle snapped his head up through the soot and cordite, his eyes narrowing as the van skidded sideways in loose gravel and jammed to a stop behind a jagged line of boulders before the smoke even finished clearing over the hood.",
    "Before the chassis had even settled on its springs, the side door flew open and Marcus hit the dirt fast with a rifle raised and eyes sweeping across the ruined camp—taking in the burning carriers, shattered crates, and crimson-stained alkali sand in a single hard glance. Elena dropped low beside the front fender right behind him, her chest heaving and her face pale under a streak of dust as she gripped her portable rig with one hand and scanned the sky above for diving quad-drones. Neither of them hesitated or backed away from the stench of scorched diesel, hot metal, and spilled blood; instead, they moved low and fast through the haze straight toward the gunfire pinning down the survivors.",
    "\"Get down—the machines are running the whole perimeter!\" Kyle yelled hoarsely over the chatter of rotary fire, waving one blood-smudged hand toward the boulder line as a crawler's optical sensor snapped toward the newcomers. Marcus dropped onto one knee behind a split boulder and fired tight, disciplined bursts straight into the crawler's forward sensor housing, kicking up sparks and tearing away its rangefinder cover while Elena quickly tapped a signal-jamming pulse into her rig to throw off a diving drone's lock for two critical seconds. That brief disruption gave Kyle and Reyes just enough breathing room to haul themselves back behind heavy cover while rounds chewed through the sagebrush inches from their boots.",
    "\"We're not staying in this basin—grab whoever can move and get to the van!\" Marcus shouted back over the roar of another explosion lighting up the smoke clouds overhead, keeping his sights locked on the advancing steel frames while Elena watched the ridge line for incoming warheads. Kyle dragged Reyes a few yards back through the gravel toward the cover of the boulders, his jaw clenched tight as he realized help had finally arrived in the middle of the slaughter—right as the AI's remaining ground units adjusted their paths to cut off the escape route.",
]

path = Path("chapter-3-page-7.html")
if not path.exists():
    print("Missing chapter-3-page-7.html")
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
    print("Updated chapter-3-page-7.html with neon green chapter title, white page title, and exact paragraphs.")
