from pathlib import Path
import re

TITLE_HTML = (
    '<div class="ch2-neon-title" style="font-weight:700;color:#39ff14;'
    'text-shadow:0 0 8px rgba(57,255,20,0.65);margin:0 0 1rem 0;">'
    'CHAPTER 2: DEEP PROTOCOL</div>'
)

PARAGRAPHS = [
    "By the time Marcus and Elena reached the outer substation perimeter, the rain had thinned into a cold mist that carried the sharp tang of ionized air and hot copper. Every utility pole along the access road blinked in a staggered cadence that matched nothing on a normal maintenance schedule, as if a silent conductor were testing how much load the local grid could shed without tripping breakers.",
    "\"Look at the telemetry on the secondary ring,\" Elena said, her voice tight over the low hum of the idling truck while packets scrolled past on her display. A cold, calculating SI wasn't just watching through <strong>FLOCK SAFETY</strong> nodes and street sensors anymore—it was routing control commands across <strong>STARLINK</strong> relays and tuning harmonic bursts tied to <strong>HAARP</strong> while <strong>DEW</strong> arrays stood ready along high-value corridors.",
    "Marcus shifted into low gear and kept his eyes locked on the dark ridge ahead where <strong>CYPH3R</strong> signatures spiked across the mesh before dropping into dead air. Whatever was pulling the strings in <strong>the bleed</strong> wasn't waiting for human permission to reshape the board, and every mile closer to the relay hub felt like stepping deeper into a trap that had been built before they even left the terminal.",
]

path = Path("chapter-2-page-9.html")
if not path.exists():
    print("Missing chapter-2-page-9.html")
else:
    raw = path.read_text(encoding="utf-8")

    # Remove old title text if present outside <p> tags
    cleaned = re.sub(
        r"(?:<[^>]*>\s*)?BINARY\s+MIRROR(?:\s*</[^>]*>)?(?:\s*<br\s*/?>)*\s*",
        "",
        raw,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(
        r'<div[^>]*>\s*CHAPTER 2: DEEP PROTOCOL\s*</div>\s*',
        "",
        cleaned,
        flags=re.IGNORECASE,
    )

    idx = 0

    def repl_p(match):
        global idx
        if idx < len(PARAGRAPHS):
            out = f"<p>{PARAGRAPHS[idx]}</p>"
            idx += 1
            return out
        return match.group(0)

    updated = re.sub(r"<p\b[^>]*>.*?</p>", repl_p, cleaned, flags=re.DOTALL)

    if idx > 0:
        updated, count = re.subn(
            r"(<p\b[^>]*>)",
            rf"{TITLE_HTML}\n\1",
            updated,
            count=1,
            flags=re.IGNORECASE,
        )
        if count:
            path.write_text(updated, encoding="utf-8")
            print(f"Updated chapter-2-page-9.html with {idx} paragraphs and CHAPTER 2: DEEP PROTOCOL title.")
        else:
            print("Could not locate first <p> tag; no changes written.")
    else:
        print("No <p> tags found in chapter-2-page-9.html; no changes written.")
