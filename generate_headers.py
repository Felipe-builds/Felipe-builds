#!/usr/bin/env python3
"""Build the light and dark profile headers."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
# Portfolio palette
INK = "#26060b"
DEEP = "#180308"
PANEL = "#380a12"
PAPER = "#f5dfb9"
MUTED = "#d6bca3"
HOT = "#ff5123"
ACID = "#d0da39"
LINE = "#a85d4f"
# Light mode contrast
OLIVE = "#525d0b"
ART_SHADE = "#858b25"
ART_OUTLINE = "#77751d"

# FC logo (traced from the original PNG)
LOGO_PATH = (
    'M226 0 L0 286 L5 289 L9 289 L19 293 L26 294 L29 296 L37 297 L39 299 L47 300 L53 303 L60 304 '
    'L63 306 L71 307 L74 309 L76 308 L79 302 L103 270 L110 259 L116 252 L118 248 L121 245 L122 242 '
    'L124 241 L127 235 L159 192 L162 186 L164 185 L165 182 L168 179 L170 175 L174 172 L227 222 L228 '
    '222 L240 234 L241 234 L249 243 L228 256 L170 286 L151 298 L140 308 L135 316 L134 323 L133 324 '
    'L135 334 L140 343 L153 357 L172 372 L194 387 L197 388 L202 392 L205 393 L227 407 L232 409 L248 '
    '419 L255 422 L272 433 L280 437 L289 440 L292 440 L293 441 L302 441 L308 438 L311 432 L309 422 '
    'L304 414 L298 408 L288 401 L279 397 L274 396 L251 384 L236 374 L233 373 L217 361 L205 349 L197 '
    '336 L196 329 L195 328 L195 322 L196 321 L196 317 L197 315 L207 305 L218 297 L228 292 L230 290 '
    'L262 274 L264 274 L280 266 L282 266 L296 259 L303 257 L324 247 L326 247 L347 237 L349 237 L360 '
    '231 L362 231 L400 211 L415 201 L424 193 L444 184 L449 184 L450 183 L454 184 L457 186 L459 190 '
    'L459 202 L458 203 L458 208 L457 209 L456 216 L454 220 L454 233 L457 240 L460 243 L464 245 L471 '
    '245 L474 244 L480 240 L483 236 L487 233 L494 219 L494 216 L496 213 L503 192 L506 178 L507 177 '
    'L507 173 L509 167 L509 160 L510 159 L510 146 L509 145 L508 137 L504 130 L498 125 L489 122 L475 '
    '122 L474 123 L469 123 L468 124 L461 125 L446 130 L425 140 L423 140 L392 156 L390 158 L383 161 '
    'L381 163 L376 165 L360 175 L354 177 L352 179 L346 171 L343 165 L335 155 L332 149 L322 136 L319 '
    '130 L311 120 L308 114 L301 105 L300 102 L292 92 L287 83 L285 82 L284 79 L279 73 L269 57 L266 '
    '54 L265 51 L260 45 L250 29 L247 26 L244 20 L242 19 L241 16 L234 7 L233 4 L231 2Z M251 123 L255 '
    '122 L258 125 L259 129 L269 145 L269 147 L271 149 L281 167 L285 172 L285 174 L295 189 L305 207 '
    'L304 209 L301 210 L291 217 L289 212 L284 206 L271 193 L263 183 L260 181 L260 180 L224 141 L227 '
    '138 L248 126Z '
)

# Fencer character grid and shading mask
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
    # Position each glyph so the grid stays aligned.
    for row, (line, shade) in enumerate(zip(ART.splitlines(), SHADING.splitlines())):
        for col, char in enumerate(line):
            if char == " ":
                continue
            shaded = shade[col] == "1"
            colour = shadow if shaded else primary
            opacity = ".55" if shaded and shadow == ACID else "1"
            elements.append(f'<text x="{col * 6.62:.2f}" y="{(row + 1) * 11:.2f}" fill="{colour}" opacity="{opacity}">{escape(char)}</text>')
    return '\n'.join(elements)


def render(dark):
    bg, fg = (INK, PAPER) if dark else (PAPER, INK)
    muted = MUTED if dark else PANEL
    accent = ACID if dark else OLIVE
    panel = PANEL if dark else PAPER
    fencer_shadow = ACID if dark else ART_SHADE
    marker_outline = "" if dark else f' stroke="{ART_OUTLINE}" stroke-width=".7"'
    fencer_outline = "" if dark else f' stroke="{ART_OUTLINE}" stroke-width="0.65" paint-order="stroke fill" stroke-linejoin="round"'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="365" viewBox="0 0 900 365" role="img" aria-labelledby="title description">
  <title id="title">Felipe Costa — software and game development</title>
  <desc id="description">Portfolio-matched editorial profile header. A Unicode block-character épée fencer performs a lunge with a straight blade, bell guard, extended weapon arm and bent front knee.</desc>
  <rect x="1" y="1" width="898" height="363" fill="{bg}" stroke="{LINE}" stroke-width="2"/>
  <rect x="1" y="1" width="898" height="5" fill="{HOT}"/>
  <g font-family="Courier New, Liberation Mono, monospace" font-size="14" fill="{fg}">
    <svg x="33" y="19" width="35" height="31" viewBox="0 0 511 442" aria-hidden="true">
      <path fill="{fg}" fill-rule="evenodd" d="{LOGO_PATH}"/>
    </svg>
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
