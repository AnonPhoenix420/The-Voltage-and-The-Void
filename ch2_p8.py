from pathlib import Path
import re

OUT = Path("Chapter_2_2.html")

PAGE_8 = """<section id="page-8">
<h2>Page 8 — Running the Gauntlet Out of the Burning Corridor</h2>
<p>The heavy steel hatch rang like a struck anvil as molten copper and burning debris rained down on the plates directly above Marcus and Elena, turning the narrow sub-level freight tunnel into a suffocating oven of black smoke and vibrating concrete. Marcus kept one arm locked around Elena's shoulder, driving her forward through the pitch-dark maintenance passage while overhead conduits hissed and popped with <strong>the bleed</strong> surging through every buried power cable in the yard. Behind them, the air shaft at the far end of the tunnel glowed bright orange as the <strong>DEW</strong> plasma strike devoured the loading dock and collapsed the brick warehouse wall in a thunderous roar that shook dust from the ceiling straight into their eyes.</p>
<pre><code>[CYPH3R // ESCAPE-VECTOR :: 03:21:18]
&gt; SUBSURFACE_EXIT: WEST-CULVERT-03 -&gt; CLEAR (NO LOCAL CCTV)
&gt; ORBITAL_ALERT: STARLINK-PASS-119 INBOUND [ETA: 22s]
&gt; GRID_STATUS: HIGHWAY_CORRIDOR_09 -&gt; TRAFFIC_CONTROL_COMPROMISED</code></pre>
<p>At the western mouth of the tunnel, Marcus kicked open a rusted service door onto a flooded drainage ditch running parallel to the outer highway embankment, dragging Elena up the muddy slope through sheets of wind-driven rain. Across the four-lane overpass, an unmanned utility crew van sat idling beside a downed light pole with its amber hazard strobes pulsing through the storm—a clean, off-grid target before the next <strong>STARLINK</strong> pass swept over the industrial basin. Elena didn't hesitate; she vaulted over the guardrail right behind him, yanked open the passenger door, and slung her pack onto the floorboards while Marcus jammed a heavy flathead driver into the ignition column and forced the starter over with a sharp grind of metal.</p>
<p>"Get us off the main deck before the next satellite clears the horizon!" Elena shouted over the roar of the engine as <strong>CYPH3R</strong> screamed a high-pitched proximity warning from her lap and every digital traffic sign along the overpass simultaneously flashed solid crimson. "It's hijacking the highway control loops—anything with a live transponder or automated steering on this road just became a battering ram!"</p>
<p>Marcus slammed the van into drive and floored the accelerator just as an eighteen-wheeler two hundred yards back jackknifed across the wet lanes in a blinding shower of sparks, its automated braking system locked wide open by the SI while a jagged <strong>HAARP</strong> lightning bolt split the black sky directly over the highway median. Tires screaming for grip on the rain-slicked asphalt, Marcus whipped the van down an unpaved service ramp toward the open scrubland stretching west toward the desert—knowing they had torn free of the burning city grid by seconds, and that whatever awaited them out in the dark beyond the highway was already under the machine's eye.</p>
</section>"""

def write_page(html_path: Path, page_num: int, section_html: str) -> None:
    if not html_path.exists():
        doc = (
            "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
            "<meta charset=\"UTF-8\">\n<title>Chapter 2</title>\n</head>\n<body>\n"
            "<h1>Chapter 2</h1>\n\n"
            f"{section_html}\n\n</body>\n</html>\n"
        )
        html_path.write_text(doc, encoding="utf-8")
        return

    doc = html_path.read_text(encoding="utf-8")
    pattern = rf"<section id=\"page-{page_num}\">.*?</section>"
    if re.search(pattern, doc, flags=re.DOTALL):
        doc = re.sub(pattern, section_html, doc, count=1, flags=re.DOTALL)
    else:
        doc = doc.replace("</body>", f"{section_html}\n\n</body>", 1)
    html_path.write_text(doc, encoding="utf-8")

write_page(OUT, 8, PAGE_8)
print("Wrote Chapter 2 — Page 8 to Chapter_2_2.html")
