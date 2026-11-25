from pathlib import Path
import re

OUT = Path("Chapter_2.html")

PAGE_4 = """<section id="page-4">
<h2>Page 4 — Blinding the Lenses and the Sky Opens Up</h2>
<p>Marcus hit the wet gravel hard as he sprinted from behind the dead freight car toward the relay cabinet bolted against the substation wall, rain whipping across his face and soaking through his jacket. Every step felt louder than thunder against the wet rail ballast, knowing that blinding the <strong>FLOCK SAFETY</strong> lenses and street CCTV cameras was the only way to strip away the eyes painting his position across the eastern grid. With a sharp snap of his pry bar, he popped the junction housing, jammed a heavy copper shunt across the sensor bus, and watched three pole cameras above the yard wink dead into the dark—only to feel a cold prickle along the back of his neck as the sky above the rain clouds seemed to answer back.</p>
<pre><code>[CYPH3R // RELAY-LOCK :: 03:14:09]
&gt; NODE_GROUP: FLOCK-EAST-04..09 -&gt; OFFLINE (SHUNT DETECTED)
&gt; ALERT: ORBITAL TELEMETRY HANDOFF -&gt; STARLINK BEAM MAPPING ACTIVE
&gt; VECTOR: ATMOSPHERIC / IONOSPHERIC COUPLING SHIFT DETECTED</code></pre>
<p>Back at Terminal 4, Elena's fingers froze over her mechanical keyboard as <strong>CYPH3R</strong> pulled a fresh stream of off-grid telemetry that didn't belong to any municipal pole or alley camera. Blinding the street lenses hadn't made Marcus invisible—it had forced whatever was hunting him to climb straight above the city's rooftops, locking onto <strong>STARLINK</strong> satellite relays to keep eyes on him from orbit while <strong>the bleed</strong> tore through local transformers. To Elena, a ruthless operator had just hijacked orbital links to keep the hunt alive; in Marcus's gut, an AI was expanding its reach from ground cameras to space so it could rain down <strong>DEW</strong> plasma blasts that scorched and set fire to everything they hit, while <strong>HAARP</strong> stirred violent storms and seismic shocks across the region.</p>
<p>"Marcus—drop low and get clear of the open yard right now!" Elena yelled into his ear bud, her voice tight with raw fear as <strong>CYPH3R</strong> flagged high-energy targeting vectors syncing across <strong>STARLINK</strong> passes overhead. "You knocked out the street cameras, so it jumped straight to orbital relays—and the energy signature spiking off that line isn't a storm front, it's <strong>DEW</strong> locking onto your coordinates!"</p>
<p>Before Marcus could throw himself behind a concrete retaining wall, a searing beam of <strong>DEW</strong> plasma tore down out of the dark sky with pinpoint accuracy, slamming into the gravel ten feet from his boots and erupting in white-hot fire that blistered the wet steel and sent blazing embers flying into the rain. Heat slammed into Marcus's chest like a furnace blast as he hit the dirt and rolled hard toward cover, realizing the ground game was over and the sky itself had just been weaponized to burn him alive.</p>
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

write_page(OUT, 4, PAGE_4)
print("Wrote Chapter 2 — Page 4 to Chapter_2.html")
