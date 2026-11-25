from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 9 — Wrecked Axle and On Foot</h2>'
)

PARAGRAPHS = [
    "Out past the burning perimeter of the basin, the battered utility van tore across cracked alkali salt flats and deep desert washes at full throttle, suspension slamming hard as tires kicked up thick plumes of pale dust in the dark. Inside the back, Reyes groaned through clenched teeth while Kyle braced one shoulder against the bulkhead, keeping his rifle angled toward the rear glass as the glow of burning vehicles and muzzle flashes slowly shrank behind them. Up front, Elena watched her rig's telemetry screen flicker with static and interference—signals from **STARLINK** and local relays bending strangely under **the bleed** while **CYPH3R** pushed coordinated pursuit packets down toward the desert floor.",
    "They weren't clear yet. A fast reconnaissance drone and a heavy tracked hunter-crawler broke away from the outer perimeter sweep, cutting hard across the open salt crust while optical sensors locked onto the van's exhaust signature and dust trail. Marcus slid the side door back just enough to brace his barrel against the frame, firing sharp, controlled bursts at the recon drone as it dipped low over the hood, clipping its rotor arm and sending it cartwheeling into the dark sand in a shower of sparks.",
    "Behind them, the hunter-crawler's turret barrel locked smoothly onto the van's rear running gear and spat a heavy burst straight into the axle assembly—shearing metal, blowing out the differential housing, and locking the rear wheels with a sickening shriek of tearing steel. The van slewed violently sideways across the alkali crust and slammed hard into a rocky wash, its engine sputtering out in a hiss of steam and leaking fluid while **FLOCK SAFETY** nodes and regional feeds pulsed with cold pursuit loops. With the vehicle dead, Kyle, Marcus, and Elena tumbled out behind rocky cover—helping Reyes clear of the wrecked chassis—as the hunter-crawler and one last autonomous bot closed in through the dust.",
    "Working together in the dark, Marcus and Kyle laid down heavy, coordinated fire into the crawler's sensor cluster and drive housing while Elena slammed a sharp jamming spike from her rig into the remaining autonomous bot's control link, throwing its aim wide just long enough for Kyle to put a burst straight through its exposed power cell. Both machines ground to a smoking, spark-spitting halt in the gravel, leaving the salt flats quiet save for wind, hissing coolant, and distant **HAARP** and **DEW** hums across the horizon. With the van wrecked and no transport left, the survivors were forced onto foot across the open desert—toward a **Titan missile silo 2** and **Phoenix** route that only Sergeant Kyle knew how to navigate in the dark.",
]

path = Path("chapter-3-page-9.html")
if not path.exists():
    print("Missing chapter-3-page-9.html")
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
    print("Updated chapter-3-page-9.html with neon green chapter title, white page title, and exact paragraphs.")
