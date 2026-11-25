from pathlib import Path
import re

CH3_TITLE = (
    '<div class="ch3-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 0.5rem 0;">'
    'CHAPTER 3: KILL ZONE</div>'
)

PAGE_SUBTITLE = (
    '<h2 class="page-sub-title" style="color:#ffffff;font-weight:600;'
    'margin:0 0 1rem 0;">Page 8 — Fighting Out of the Basin</h2>'
)

PARAGRAPHS = [
    "With Marcus and Elena holding the flank behind the boulder line, Kyle hauled Reyes across the rough gravel toward the battered utility van while gunfire and burning debris lit up the smoke-choked air behind them. A tracked crawler pushed hard through a pile of shattered ammunition crates, its heavy front treads chewing into the alkali dust while its rotary barrel spat long bursts of hot steel toward the boulder where Marcus had dropped onto one knee. Marcus shifted his grip and fired tight, controlled rounds directly into the machine's upper sensor array, tearing away outer armor plates and forcing the turret to jerk wildly off-line just long enough for Kyle to drag Reyes clear of the crossfire.",
    "Overhead, two loitering quad-drones dove out of the black smoke with live warheads armed, dropping fast toward the cluster of boulders where Kyle and Reyes were trying to reach the van's open side door. Elena stayed low beside the front fender with her portable rig wired into a compact directional jammer, triggering a sharp frequency burst that scrambled the lead drone's telemetry half a second before impact. The drone veered off-course and slammed into a nearby fuel drum instead, erupting in a roar of orange fire and flying metal that threw hot shrapnel across the sand while Kyle shoved Reyes into the back of the van and spun around with his rifle up.",
    "The second drone came in lower and faster from the eastern ridge, its rotors whining through the thick soot as its targeting laser swept across the gravel where Marcus was reloading. Kyle dropped onto one knee and fired a sustained burst straight into the drone's underbelly battery pack, blowing it apart in a bright snap of sparks and scorched lithium just thirty feet from the van's rear bumper. Around the ruined perimeter, the remaining survivors who hadn't been cut down in the earlier waves were either pinned under heavy debris or bleeding out in the ash—leaving no doubt that the basin itself had become a grave for the rest of the platoon.",
    "\"Everyone in—move!\" Kyle barked over the roar of the van's engine revving in low gear as Marcus backed toward the open door, firing one last burst into the advancing smoke to keep a second crawler's turret from locking onto Elena. Elena scrambled into the passenger seat with her rig clutched tight against her chest while Marcus swung himself into the rear and slammed the sliding door shut with a heavy metallic thud. Tires spun hard in loose alkali gravel and deep craters as the van lurched forward out of the kill zone, leaving the burning camp and the hunting machines behind in the dark.",
]

path = Path("chapter-3-page-8.html")
if not path.exists():
    print("Missing chapter-3-page-8.html")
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
    print("Updated chapter-3-page-8.html with neon green chapter title, white page title, and exact paragraphs.")
