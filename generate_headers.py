#!/usr/bin/env python3
"""Regenerate dark.svg and light.svg from Unicode block art. Python 3, no dependencies."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
# Actual palette from Portfolio/Redesign/style-v3-adaptive.css
INK = "#26060b"
DEEP = "#180308"
PANEL = "#380a12"
PAPER = "#f5dfb9"
MUTED = "#d6bca3"
HOT = "#ff5123"
ACID = "#d0da39"
LINE = "#a85d4f"
# Contrast-adjusted light-mode accents, matching the approved preview.
OLIVE = "#525d0b"
ART_SHADE = "#858b25"
ART_OUTLINE = "#77751d"

# A 60-column character grid; each character is a Unicode block/quadrant,
# not a raster image or a path depicting a fencer. 1 marks shaded characters.
ART = """                          ▄███▄
                         ▟██████▖
                         ███████▌
                         ▐██████▘
                       ▗  █████▘        ▟█▖
                 ▄▄████▐▌▐▝▀▗▄▄▄▖▄▄▄▄▄▖████▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
           ▗▄▄▄█▙██████▟▙█▄▄▐███▌██████████▌
        ▗█████▜██    ▝▘████▛▘▛▀▀▘██    ▝██▀
    ████▛██▛▀▀     ▗▄▄▄▗▗▄▞▘
      ▀▀▘          ▐███▐▐▞▘
                  ▐████▜▐
                 ▄▟▞▜█▀▟▟▄▄▄▖▄▄▄▖
                ███▌▝█▐█████▌███████▌
              ▗████▌ ▝▐█████▌███████▌
             ▗▜████▘  ▐██▜       ███▘
            ▗█████▀              ██▀
           ▗█████▘               ██
       ▄▟█████▀                  ██
     ▗▟███▌▀▀▀                  ▄▙█
    ▗▌█▀                        ████▙▄
 ▗▟████                         ████████▌
▜███▛█▛
"""
SHADING = """000000000000000000000000000000000000000000000000000000000000
000000000000000000000000001010100000000000000000000000000000
000000000000000000000000000101010000000000000000000000000000
000000000000000000000000001010100000000000000000000000000000
000000000000000000000001000000000000000010100000000000000000
000000000000000001100001111111111111111000100000000000000000
000000000001111001011011100110000000001000110000000000000000
000000001000000010000110000111111010000000100000000000000000
000011001011110000011111111100000000000000000000000000000000
000000111000000000011011111000000000000000000000000000000000
000000000000000000000001000000000000000000000000000000000000
000000000000000000011011111101000000000000000000000000000000
000000000000000010011110110000000000100000000000000000000000
000000000000001000010100100000001000100000000000000000000000
000000000000011000010000110000000000100000000000000000000000
000000000000001001100000000000000001000000000000000000000000
000000000000000001000000000000000000000000000000000000000000
000000011010001000000000000000000110000000000000000000000000
000001001011110000000000000000001010000000000000000000000000
000011000000000000000000000000000001000000000000000000000000
010000100000000000000000000000000000000010000000000000000000
111001000000000000000000000000000000000000000000000000000000
"""

def render_fencer(primary, shadow):
    elements = []
    # Explicit cell positions avoid accumulating font metric differences.
    for row, (line, shade) in enumerate(zip(ART.splitlines(), SHADING.splitlines())):
        for col, char in enumerate(line):
            if char == " ":
                continue
            colour = shadow if shade[col] == "1" else primary
            opacity = ".55" if shade[col] == "1" and shadow == ACID else "1"
            elements.append(f'<text x="{col * 6.62:.2f}" y="{(row+1)*11:.2f}" fill="{colour}" opacity="{opacity}">{escape(char)}</text>')
    return '\n'.join(elements)

def render(dark):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    muted = MUTED if dark else PANEL
    accent = ACID if dark else OLIVE
    panel = PANEL if dark else PAPER
    fencer_shadow = ACID if dark else ART_SHADE
    marker_outline = "" if dark else f' stroke="{ART_OUTLINE}" stroke-width=".7"'
    fencer_outline = "" if dark else f' stroke="{ART_OUTLINE}" stroke-width="0.65" paint-order="stroke fill" stroke-linejoin="round"'
    # Only the SVG header is styled. GitHub controls native Markdown below it.
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="365" viewBox="0 0 900 365" role="img" aria-labelledby="title description">
  <title id="title">Felipe Costa — software and game development</title>
  <desc id="description">Portfolio-matched editorial profile header. A Unicode block-character épée fencer performs a lunge with a straight blade, bell guard, extended weapon arm and bent front knee.</desc>
  <rect x="1" y="1" width="898" height="363" fill="{bg}" stroke="{LINE}" stroke-width="2"/>
  <rect x="1" y="1" width="898" height="5" fill="{HOT}"/>
  <g font-family="Courier New, Liberation Mono, monospace" font-size="14" fill="{fg}">
    <rect x="26" y="19" width="49" height="31" fill="none" stroke="{LINE}"/>
    <g transform="translate(35 22) scale(.053)">
      <path fill="{fg}" d="M12 301 240 12 365 198 318 222 269 136 236 155 301 235 256 262 185 190 87 322Z"/>
      <path fill="{fg}" d="M162 314C216 284 355 204 456 150 489 132 520 135 515 173 513 202 493 258 473 255 453 252 468 218 459 202 453 187 431 201 413 213 350 253 267 286 220 322 192 344 220 377 302 410 331 423 325 449 303 447 281 445 218 404 180 375 137 342 134 330 162 314Z"/>
    </g>
    <text x="87" y="39" font-weight="bold" letter-spacing=".5">FELIPEBUILDS / PROFILE</text>
    <rect x="680" y="28" width="10" height="10" fill="{ACID}"{marker_outline}/>
    <text x="874" y="39" text-anchor="end" fill="{accent}">BUILDING &amp; LEARNING</text>
  </g>
  <path d="M26 59H874" stroke="{LINE}"/>
  <text x="29" y="86" font-family="Courier New, Liberation Mono, monospace" font-size="13" fill="{muted}" letter-spacing=".65">DEVELOPER / STUDENT</text>
  <g font-family="Georgia, Times New Roman, Liberation Serif, serif" font-style="italic" font-weight="700" fill="{fg}" letter-spacing="-3">
    <text x="24" y="158" font-size="77">FELIPE</text>
    <text x="24" y="225" font-size="77">COSTA</text>
    <text x="29" y="259" font-size="24" letter-spacing="-.5">Software &amp; game development.</text>
  </g>
  <rect x="29" y="276" width="386" height="25" fill="{HOT}"/>
  <text x="38" y="293" font-family="Courier New, Liberation Mono, monospace" font-size="13" font-weight="700" fill="{DEEP}">PROGRAMMING / DESIGN / SYSTEMS</text>
  <rect x="435" y="74" width="439" height="227" rx="2" fill="{panel}" stroke="{LINE}" stroke-dasharray="5 4"/>
  <g font-family="Courier New, Liberation Mono, monospace" font-size="12" fill="{accent}">
    <text x="447" y="91">FENCER.LOG / 001</text>
    <text x="861" y="91" text-anchor="end">[ ÉPÉE / LUNGE ]</text>
  </g>
  <g id="unicode-fencer"{fencer_outline} transform="translate(453 96) scale(1 .82)" font-family="DejaVu Sans Mono, Liberation Mono, monospace" font-size="11" xml:space="preserve">
{render_fencer(ACID, fencer_shadow)}
  </g>
  <path d="M26 315H874" stroke="{LINE}"/>
  <g font-family="Courier New, Liberation Mono, monospace" font-size="13" fill="{accent}">
    <text x="29" y="339">felipe@dev:~$ ./keep_building.sh</text>
    <rect x="286" y="327" width="7" height="14" fill="{ACID}"{marker_outline}/>
    <text x="872" y="339" text-anchor="end" fill="{muted}">FELIPEBUILDS.DEV</text>
  </g>
</svg>'''

if __name__ == "__main__":
    for mode in ("dark", "light"):
        (ROOT / f"{mode}.svg").write_text(render(mode == "dark") + "\n", encoding="utf-8")
