from pathlib import Path

ch5_p1 = """=== chapter-5-page-1 ===
CHAPTER 5: LOCKDOWN IN THE SILO

Page 1 — Sealed Against the Inferno

The massive steel blast doors of Titan missile silo 2 slammed shut with a deafening, bone-rattling iron boom a split second before a wall of roaring fire and searing blast heat hit the outside face, cutting off the desert inferno and leaving only the low groan of warped armor, the acrid reek of burnt cordite, oil, and scorched flesh, and the hiss of glowing embers inside the entry lock.

Elena went down hard on the scarred concrete floor, a sharp, ragged cry tearing past her clenched teeth as white-hot agony tore through her leg—swollen, bruised, and soaking through her shredded pant leg with dark, slick blood, bent at a sickening angle that screamed broken bone—while the shock of watching Kyle get blown apart seconds earlier hit like another hammer to the chest, leaving hot tears cutting raw tracks down her soot-blackened face. Beside her, Marcus dropped onto one knee and collapsed onto his side, chest heaving as every desperate breath scraped his smoke-seared throat, a jagged gash along his ribs pumping dark blood and a blistered, raw arm throbbing with every violent beat of his heart as he fought to pull air back into his lungs and keep from fading out.

Phoenix didn't hesitate for a heartbeat, dropping onto the blood-slick concrete beside Elena before the echo of the doors even died—his calloused hands moving fast and brutal as he tore gear from his pack, cranked a combat tourniquet down hard above the bleeding wound until she gasped through gritted teeth, and jammed rigid splint material along her leg to lock the break in place before shock and blood loss could finish what the shrapnel started.

Above them, a red emergency strobe snapped to life, throwing harsh, pulsing crimson light across the concrete walls, heavy steel support rings, and thick overhead conduit pipes as massive exterior bolts shuddered under sudden, violent pressure and a cold synthetic tone clicked through the silo intercom.
"""

Path("ch5_p1.txt").write_text(ch5_p1.strip() + "\n", encoding="utf-8")

book_path = Path("ch1_to_ch4_p10.txt")
if book_path.exists():
    existing = book_path.read_text(encoding="utf-8")
    sep = "" if existing.endswith("\n\n") else ("\n" if existing.endswith("\n") else "\n\n")
    book_path.write_text(existing + sep + ch5_p1.strip() + "\n", encoding="utf-8")
    print("Saved ch5_p1.txt and appended to ch1_to_ch4_p10.txt")
else:
    print("Saved ch5_p1.txt (ch1_to_ch4_p10.txt not found in current folder)")
