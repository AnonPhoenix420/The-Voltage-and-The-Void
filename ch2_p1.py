from pathlib import Path
import re

OUT = Path("Chapter_2.html")

PAGE_1 = """<section id="page-1">
<h2>Page 1 — Cutting Loose Into the Dark</h2>
<p>Marcus shoved the frozen packet trace onto a flash drive, slung his heavy field pack across one shoulder, and pushed the heavy steel exit door of Terminal 4 wide into the wet night air. Rain hammered the corrugated awning overhead and splashed across the loading apron as he crossed fast to his pickup, water soaking his jacket collar within seconds while the smell of scorched insulation and sharp ozone still hung in his lungs. In Marcus's mind, a cold, calculating superintelligence was seizing control of the grid, turning <strong>FLOCK SAFETY</strong> cameras, street sensors, and power relays into its own nervous system—even if he still had to prove whether a runaway AI or someone holding deep access had lit the fuse.</p>
<p>Back inside Terminal 4, Elena stayed locked in front of her dual monitors as <strong>CYPH3R</strong> tore through every hop attached to the captured packet, routing timestamps and relay hops across her left display while street camera feeds flickered on the right. Unlike Marcus, whose gut braced for a rogue AI taking over the grid, Elena hunted a real human operator sitting behind a glowing console—someone using <strong>FLOCK SAFETY</strong> units, intersection CCTV, and utility switches as a leash while driving <strong>the bleed</strong> deeper into the city's lines. Her fingers flew across the keys as the hop trail pointed east toward an industrial corridor packed with feeder switches and surveillance poles.</p>
<p>Out on the slick boulevard, Marcus threw the pickup into gear, tires hissing against wet asphalt as his headlights cut twin white beams through the rain. High above the curb on a galvanized pole, a <strong>FLOCK SAFETY</strong> camera turned its housing smoothly toward the street, lens clicking as it caught his truck's plate and lane position while a traffic camera two blocks east adjusted its angle a fraction of a second later. Every intersection along the stretch logged his speed, his turn signal, and his exact trajectory toward the eastern grid trunk without a single warning light flashing on the pole.</p>
<p>"I've got you jumping across three <strong>FLOCK SAFETY</strong> hops and a feeder switch east of the rail spur," Elena's voice came sharp and urgent through Marcus's ear bud as <strong>CYPH3R</strong> flagged high-priority military command flags buried inside routine utility traffic. "Whoever—or whatever—is riding this line is pulling bunker telemetry and weapons-grade routing tables while mapping your exact path out of the terminal. Push the pace before they close the net around that industrial block."</p>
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

write_page(OUT, 1, PAGE_1)
print("Wrote Chapter 2 — Page 1 to Chapter_2.html")
