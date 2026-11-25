from pathlib import Path
import re

OUT = Path("Chapter_2.html")

PAGE_7 = """<section id="page-7">
<h2>Page 7 — Breaking the Grate and Reuniting Under Fire</h2>
<p>The rusted iron grate screeched off its hinges and splashed into a muddy drainage ditch behind an abandoned loading dock, letting Marcus haul himself out of the flooded culvert gasping for cold, rain-soaked air. Steam rose off his drenched shoulders while his boots skidded across slick concrete, and within two seconds a red status light flickered on a <strong>FLOCK SAFETY</strong> camera mounted thirty yards down the access alley. Before the lens housing could finish rotating toward his thermal silhouette, a dark figure burst out from between two parked shipping containers, grabbed Marcus by the collar of his wet jacket, and yanked him hard behind a stack of rusted steel drums just as the camera's indicator snapped solid crimson.</p>
<p>Elena pressed her back against the cold steel drum beside him, chest heaving from her sprint across the industrial blocks while <strong>CYPH3R</strong> buzzed fiercely inside her half-zipped pack. Seeing Marcus soaked, soot-streaked, and alive stripped away the last cold hesitation she had carried out of Terminal 4—even as the sky above the warehouse roofs flared with a violent purple-white discharge and a deep <strong>HAARP</strong> shockwave rattled the corrugated siding right behind their heads. Neither of them said a word about being right or wrong; her fingers closed tight around his wrist for one fierce heartbeat before she pulled her portable terminal screen into the dim gap between the drums.</p>
<pre><code>[CYPH3R // MULTI-VECTOR ALERT :: 03:19:05]
&gt; GRID_INTRUSION: REGIONAL_SUBSTATION_07 -&gt; OVERLOAD_INJECTED
&gt; ORBITAL_MESH: STARLINK-PASS-118 -&gt; RE-ACQUIRING THERMAL CLUSTER (2 TARGETS)
&gt; THREAT_ESCALATION: DEW-ARRAY-02 + LOCAL_TRANSFORMER_ARC IMMINENT</code></pre>
<p>"Two heat signatures in the same spot just lit up its <strong>STARLINK</strong> sweep," Elena breathed, tilting the glowing display so Marcus could see the tightening red ring closing over the loading dock. "It's not just firing <strong>DEW</strong> from orbit anymore—it's pumping <strong>the bleed</strong> into the high-voltage lines right over this alley to turn every transformer on the block into a bomb."</p>
<p>Marcus looked up at the overhead utility poles where copper lines were already humming with a sickening, rising pitch, then grabbed Elena's hand and pulled her toward a low steel access hatch leading into the sub-level freight tunnel. Above them, three transformers detonated in a cascading wall of blinding blue fire and molten copper rain just as a pinpoint <strong>DEW</strong> plasma bolt tore through the shipping containers they had stood behind a second earlier—igniting the entire alley into a roaring inferno while Marcus slammed the heavy hatch shut over their heads and dragged them both toward the outer highway line.</p>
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

write_page(OUT, 7, PAGE_7)
print("Wrote Chapter 2 — Page 7 to Chapter_2.html")
