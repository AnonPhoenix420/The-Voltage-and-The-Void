from pathlib import Path
import re

OUT = Path("Chapter_2.html")

PAGE_3 = """<section id="page-3">
<h2>Page 3 — Blinding the Feed and Ditching the Rig</h2>
<p>That blue-white arc tore across the substation transformer bank ahead of Marcus's bumper with a deafening crack that rattled the fillings in his teeth and threw razor-sharp shadows across the wet asphalt. Within half a heartbeat, overhead <strong>FLOCK SAFETY</strong> lenses and alley CCTV cameras snapped onto his pickup with terrifying precision, locking his truck's silhouette inside tracking frames while a secondary feeder relay shrieked with the unmistakable signature of <strong>the bleed</strong>. Marcus didn't lift his foot or hesitate; he whipped the steering wheel hard right, slammed the pickup through a chain-link perimeter gate in a shower of torn wire and flying gravel, and killed his headlights as his tires tore across muddy rail ballast behind the substation.</p>
<p>Inside Terminal 4, Elena's knuckles turned white against the edge of her desk as <strong>CYPH3R</strong> flagged rapid-fire targeting handoffs across six <strong>FLOCK SAFETY</strong> nodes and four street-level CCTV feeds tracking Marcus's exact trajectory through the industrial yard. "Marcus—every camera on the eastern grid just locked onto your truck's thermal and plate profile," Elena shouted into his ear bud, her voice sharp with urgency as she punched a counter-routing command through <strong>CYPH3R</strong>. "Whoever—or whatever—is running this hunt isn't guessing anymore. They're painting your position straight into military and grid relays, and if you stay in that truck on an open road, you're going to get cooked alive before you even reach the desert line."</p>
<p>Marcus wrenched the wheel hard left as a heavy spotlight pole above the rail spur swiveled down toward his cab, knowing a painted target on four wheels was a death sentence once <strong>HAARP</strong> and <strong>DEW</strong> weapons came online. He couldn't outrun an AI or a dark-room operator using every lens in the city to spot his bumper, so he threw the pickup into a brutal drift across wet gravel, rammed it sideways behind an abandoned freight car to break direct camera line-of-sight, and ripped his diagnostic pack and heavy coat free as the engine ticked hot in the dark. Blinding every camera on the block meant taking out the local relay nodes and ditching the truck before a targeted strike turned his cab into an oven—and Marcus sprinted out into the pouring rain toward the junction box with his heart hammering against his ribs, determined to break the eyes watching him while Elena kept a lifeline burning from across the wire.</p>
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

write_page(OUT, 3, PAGE_3)
print("Wrote Chapter 2 — Page 3 to Chapter_2.html")
