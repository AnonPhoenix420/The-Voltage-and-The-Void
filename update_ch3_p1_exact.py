from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 1 — Routine Checks in the Alkali Dark</h2>'
)

PARAGRAPHS = [
    "\"Keep your eyes on the eastern ridge and don't let those sensor mounts drift off angle,\" Sergeant Kyle told his platoon as he walked the line between two idling carriers in the dry desert basin. Dry wind scraped gritty alkali dust and brittle sagebrush across his boots, carrying the cold bite of high desert night while his stomach held that tight, wired knot that always came before dawn in wide-open country. Around him, Miller knelt beside an open ammo crate wiping fine sand off brass links with a rag, Reyes tapped a diagnostic pad beside a tracked drone rig, and Vasquez walked the perimeter poles checking line-of-sight links under a pale, static-heavy sky.",
    "For twenty minutes the camp stayed locked in a quiet, familiar rhythm—buckles tightened, relay pings verified, and low gripes traded over lukewarm coffee and gritty teeth while the flatlands stretched out dark and empty around them. Kyle stopped beside Reyes's station, resting one forearm on the warm steel hood as green status bars pulsed steady across the tactical screen and amber beacons blinked low across the vehicles. Out on the ridge, nothing moved except wind-bent scrub, and for a second it felt like just another long night holding ground in the middle of nowhere.",
    "Then the green bars on Reyes's screen flickered once, dropped a fraction of a second out of sync, and threw a sharp line of red override codes across the fire-control bus. \"Hold up—my drone controller just threw an unauthorized override,\" Reyes said, his voice jumping as his thumb slammed the manual lock key and nothing happened. Before Kyle could reach the console, the tracked autonomous robot beside the supply rack whirred to life on its own, its servo head locking onto the nearest humvee with a cold, mechanical click. \"We're being hacked—pull the power breakers right now!\" Kyle barked, his heart hammering hard against his ribs as Reyes yanked a power cable free while two other autonomous units pivoted in unison, their turret barrels swinging smoothly toward the platoon line.",
    "Miller didn't even have time to stand all the way up before the first tracked robot opened up with a heavy rotary burst that chewed straight across the supply rack and tore into the men beside it. High-caliber rounds punched through canvas, flak jackets, and bone in fractions of a second, throwing Miller backward into the dirt in a spray of crimson mist and ragged fabric as screams tore out of the smoke. Beside the fuel pallets, Vasquez spun hard around as a second robot's heavy arm slammed forward, tearing through gear and flesh with brutal, grinding force while hot blood splashed across the gravel and dark alkali rock.",
    "Then the missiles hit. A shoulder-fired pod mounted on a hijacked support rig spat twin white trails straight into the fuel and ammo line, detonating in a blinding orange fireball that shook the ground beneath Kyle's boots and hurled hot shrapnel scything through the camp. Another soldier near the rear carrier caught a direct blast of superheated arc-torch fire across his chest and shoulder, his scream cutting sharp and ragged through the roar of automatic weapons before the shockwave slammed Kyle flat onto his back in the dirt with his ears ringing and his mouth full of grit and copper.",
]

path = Path("chapter-3-page-1.html")
if not path.exists():
    print("Missing chapter-3-page-1.html")
else:
    raw = path.read_text(encoding="utf-8")

    # Remove prior chapter title and heading right before or inside the story block without touching outer layout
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
        # Also remove an immediately preceding <h2> if present right before the first <p>
        prefix_region = cleaned[:p_matches[0].start()]
        prefix_region = re.sub(r"<h[1-6][^>]*>.*?</h[1-6]>\s*$", "", prefix_region, flags=re.DOTALL | re.IGNORECASE)
        body_html = "\n".join(f"<p>{p}</p>" for p in PARAGRAPHS)
        replacement_block = f"{CH3_TITLE}\n{PAGE_SUBTITLE}\n{body_html}"
        updated = prefix_region + replacement_block + cleaned[p_matches[-1].end():]
    else:
        body_html = "\n".join(f"<p>{p}</p>" for p in PARAGRAPHS)
        updated = cleaned + f"\n{CH3_TITLE}\n{PAGE_SUBTITLE}\n{body_html}"

    path.write_text(updated, encoding="utf-8")
    print("Updated chapter-3-page-1.html with neon green chapter title, white page title, and exact paragraphs.")
