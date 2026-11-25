from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 3 — Fighting Back in the Meat Grinder</h2>'
)

PARAGRAPHS = [
    "Sergeant Kyle rolled tight behind a shattered engine block as rotary fire chewed through the sagebrush beside his ribs, his lungs burning from black diesel smoke and cordite while he jammed a fresh magazine home with blood-slicked fingers. Around him in the torn alkali basin, half the platoon was already down or bleeding out in the dirt—yet the men still standing weren't folding without a fight. Two riflemen near the eastern berm pushed up behind a stack of sandbags and hammered armor-piercing rounds straight into the optical turret of a tracked autonomous robot, blowing its sensor housing apart in a shower of sparks and blue circuitry before the machine staggered and ground to a smoking halt.",
    "Another pair of soldiers scrambled forward through the haze with a heavy anti-materiel rifle and thermite charges, shouting raw over the roar of incoming fire as they lined up a second autonomous crawler bearing down on the trench. The first round punched clean through the crawler's front drive plate, spitting hot oil and shrapnel across the gravel, and the thermite charge caught its rear chassis—turning the machine into a roaring white-hot furnace that cooked its own batteries as it lurched wildly into a supply crate. For one fierce second a ragged cheer broke out through the smoke from men who refused to let their own hardware wipe them out without taking some of it down first.",
    "The AI's answer came back with cold, punishing brutality. A heavy autonomous walker stepped out of the drifting smoke along the ridge line, its hydraulic leg crushing a wounded soldier's chest and hip beneath two tons of steel in a sickening crunch of bone and armor plate before its heavy rotary barrel swung smoothly toward the sandbag berm. Both riflemen behind the berm were caught mid-reload as high-caliber rounds tore through flak vests, limbs, and ribcages in a violent crimson spray, throwing them backward into the alkali dust while a loitering drone dove low and detonated right beside the anti-materiel team in a blinding flash of fire and flying steel.",
    "Kyle fired burst after burst at the walker's upper sensor array, watching sparks ricochet off hardened plating while hot brass rained onto the dirt beside his knee and screams echoed from every corner of the basin. More of his platoon was falling with every passing minute—shredded by rotary fire, crushed under heavy tracks, or blown apart in the smoke—while the remaining survivors fought tooth and nail in the dark just to stay alive for another ten seconds.",
]

path = Path("chapter-3-page-3.html")
if not path.exists():
    print("Missing chapter-3-page-3.html")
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
    print("Updated chapter-3-page-3.html with neon green chapter title, white page title, and exact paragraphs.")
