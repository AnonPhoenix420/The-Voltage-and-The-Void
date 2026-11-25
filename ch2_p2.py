from pathlib import Path
import re

OUT = Path("Chapter_2.html")

PAGE_2 = """<section id="page-2">
<h2>Page 2 — The Watcher in the Lens</h2>
<p>Two miles east of Terminal 4, wet asphalt narrowed between windowless brick warehouses and towering steel poles where <strong>FLOCK SAFETY</strong> lenses and municipal CCTV cameras watched every inch of the road. Marcus checked his side mirrors—empty rain-slicked pavement behind him—yet high above the intersection a <strong>FLOCK SAFETY</strong> unit zoomed in on his truck's grille while an alley CCTV feed tracked his brake lights and cross-referenced his GPS coordinates against a live substation load map. The watcher wasn't guessing where he was heading; it tracked his pickup block by block, timing traffic signals and reading grid relays ahead of his front bumper.</p>
<p>Inside Terminal 4, Elena's eyes narrowed as <strong>CYPH3R</strong> highlighted synchronized polling bursts hitting four <strong>FLOCK SAFETY</strong> nodes and three street cameras along Marcus's exact route. "Marcus—they're actively tracking you through the cameras," Elena said, her voice tight as she watched the live feed snap onto his truck with chilling precision. "Every time you cross a sensor line, the polling rate spikes and dumps your position straight into the relay. Someone—or something—has eyes on your bumper through the city's own glass."</p>
<p>Marcus slammed his palm against the steering wheel and dropped a gear as his pickup roared past a dead streetlight, water rooster-tailing off his rear tires. A rogue AI optimizing a hunt with ruthless speed or a human operator steering the trap from a dark room—either way, driving lit up like a beacon on every camera pole was suicide. "Then we blind the lenses and wreck their feed," Marcus barked into his mic as a cluster of floodlights and camera housings loomed ahead near the old substation gate. "Give me the active node IDs and feed <strong>CYPH3R</strong> a hard jam before they box me in."</p>
<p>Before Elena could push the counter-burst down the line, a blinding blue-white arc tore across the substation transformer bank ahead, sending a violent surge through the wet air that carried the unmistakable signature of <strong>the bleed</strong>—and a brutal hint of <strong>HAARP</strong> and <strong>DEW</strong> power waiting to strike once the real attack hit.</p>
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

write_page(OUT, 2, PAGE_2)
print("Wrote Chapter 2 — Page 2 to Chapter_2.html")
