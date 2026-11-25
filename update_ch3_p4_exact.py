from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 4 — Rain of Missiles and Fire</h2>'
)

PARAGRAPHS = [
    "Above the burning perimeter of the desert basin, loitering quad-drones dropped low through the smoke with live warheads armed while a hijacked vehicle launcher spat another missile straight into the equipment and fuel line. The warhead slammed into a parked fuel carrier in a blinding flash of orange and white fire, lifting the heavy steel chassis half off its axles and hurling burning diesel, twisted metal, and jagged shrapnel across a hundred yards of open sand. Superheated flames roared across the camp floor in an instant, catching men who were already bleeding and pinned down in the dirt and turning their cries into ragged, choking screams as black oily smoke climbed straight into the desert night.",
    "Kyle coughed violently through thick soot and cordite as hot air seared his throat and lungs, his eyes watering behind grime and blood while another missile streaked down onto the communication tower on the north edge. Twisted steel girders, snapped guy-wires, and live high-voltage cables crashed down across the trench line with a deafening crack, whipping arcs of blue-white sparks across the gravel where two soldiers had been trying to drag a wounded man toward cover. Every second in the open felt like stepping into a meat grinder where the sky and the ground both wanted them dead—drones diving out of the dark, crawlers grinding forward through the smoke, and missiles turning every supply stack and vehicle into a bomb.",
    "Reyes dragged himself backward across the torn sand on one good leg as another explosion shook the ground beneath his ribs, his face ashen and slick with sweat and blood while he tried to keep his carbine up with trembling hands. Beside him, a young rifleman caught a direct blast of superheated flame from a ruptured fuel line across his arms and face, thrashing wildly in the dirt before a tracked robot's heavy turret raked the ground around him without breaking stride. The sheer scale of the slaughter hit every survivor like a physical blow—men who had been sharing jokes and watch duties half an hour ago were now charred, broken, or torn apart by the very machines they had brought out to protect them.",
    "Kyle forced himself onto his knees behind a low concrete wall, firing short, desperate bursts at a diving drone until the rotor housing shattered and spun wildly into the flames, buying a split second before another missile screamed in from the eastern ridge. His jaw ached from clenching so hard against the shock and horror of watching his platoon get wiped out piece by piece in the dark, knowing the fight was slipping further into a slaughterhouse with every passing second.",
]

path = Path("chapter-3-page-4.html")
if not path.exists():
    print("Missing chapter-3-page-4.html")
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
    print("Updated chapter-3-page-4.html with neon green chapter title, white page title, and exact paragraphs.")
