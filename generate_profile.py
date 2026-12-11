#!/usr/bin/env python3
"""Build the themed profile panels, buttons and README (Python 3, stdlib only).

Run from anywhere: python generate_profile.py
The approved header SVGs are deliberately not modified by this generator.
Use generate_headers.py to regenerate the matching header themes.
"""
from dataclasses import dataclass
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'assets'
INK, DEEP, PANEL = '#26060b', '#180308', '#380a12'
PAPER, MUTED, HOT, ACID, LINE = '#f5dfb9', '#d6bca3', '#ff5123', '#d0da39', '#a85d4f'
OLIVE, CHIP_BORDER, ACCENT_OUTLINE = '#525d0b', '#858b25', '#77751d'
MONO = 'Courier New, Liberation Mono, monospace'
SERIF = 'Georgia, Times New Roman, Liberation Serif, serif'
INTRO = (
    'I like making things exactly as I imagine them. Unfortunately,',
    'imagination rarely comes with an instruction manual.',
    'Programming, design and storytelling are simply different ways',
    'of making those ideas real.',
)
FOCUS = 'Games were my starting point. I see no particular reason why they should be my stopping point.'
STATUS = 'Learning & developing myself.'
FACTS = [('BASED IN', 'Yorkshire, England'), ('EDUCATION', 'Leeds City College'),
         ('STUDYING', 'Level 3 Games Development'), ('LANGUAGES', 'Portuguese & English')]
TOOLS = [('ENGINES', ['Godot 4', 'Unreal Engine 5.4']),
         ('PROGRAMMING', ['GDScript', 'Blueprints', 'Python', 'JavaScript']),
         ('WEB & TOOLS', ['HTML', 'CSS', 'Git', 'GitHub'])]
INTERESTS = [
    ('TECHNOLOGY', ['Computer science', 'Software engineering', 'Gameplay programming', 'Physics & movement systems', 'Web development']),
    ('GAMES & DESIGN', ['Ludology', 'Game design & analysis', 'Game feel', 'FPS & level design', 'Modular weapon systems', 'Interactive experiences', 'Game localisation']),
    ('CREATIVE PURSUITS', ['Creative writing', 'Storytelling', 'Worldbuilding', 'Visual design', 'Photography', 'Fashion & streetwear', 'Modelling']),
    ('AWAY FROM THE KEYBOARD', ['Épée fencing', 'Historical European Martial Arts (interest)', 'Languages']),
]
EMAIL = 'felipe@francodacosta.com'
LINKS = [('portfolio', 'PORTFOLIO', 'https://felipebuilds.dev'),
         ('linkedin', 'LINKEDIN', 'https://www.linkedin.com/in/felipe-franco-da-costa-ab75b3418/'),
         ('email', EMAIL, f'mailto:{EMAIL}')]

@dataclass(frozen=True)
class Theme:
    bg: str
    surface: str
    fg: str
    muted: str
    accent: str
    border: str
    dark: bool

THEMES = {'dark': Theme(INK, PANEL, PAPER, MUTED, ACID, LINE, True),
          'light': Theme(PAPER, PAPER, INK, PANEL, OLIVE, LINE, False)}

def text(x, y, value, size=16, fill=INK, *, serif=False, bold=False, anchor='start', cls=None):
    """Escape user-facing text; keep typography explicit and portable."""
    style = ' font-style="italic"' if serif else ''
    weight = ' font-weight="700"' if bold or serif else ''
    class_attr = f' class="{cls}"' if cls else ''
    return (f'<text x="{x}" y="{y}" font-family="{SERIF if serif else MONO}" '
            f'font-size="{size}" fill="{fill}" text-anchor="{anchor}"{style}{weight}{class_attr}>'
            f'{escape(value)}</text>')

def rect(x, y, w, h, fill='none', stroke=None):
    outline = f' stroke="{stroke}"' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{outline}/>'

def line(x1, y1, x2, y2, color=LINE):
    return f'<path d="M{x1} {y1}H{x2}" stroke="{color}"/>' if y1 == y2 else f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}"/>'

def svg(w, h, title, desc, body, css=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{escape(title)}</title>\n<desc id="desc">{escape(desc)}</desc>\n'
            + (f'<style>{css}</style>\n' if css else '') + '\n'.join(body) + '\n</svg>\n')

def wrapped(items, max_chars):
    """Wrap only at item boundaries, preserving every label."""
    result, current = [], ''
    for item in items:
        candidate = f'{current} · {item}' if current else item
        if current and len(candidate) > max_chars:
            result.append(current)
            current = item
        else:
            current = candidate
    if current:
        result.append(current)
    return result

def chips(items, x, y, max_width, theme):
    out, left = [], x
    fill = theme.surface if theme.dark else ACID
    border = theme.border if theme.dark else CHIP_BORDER
    for item in items:
        width = round(len(item) * 9.1 + 20)
        if left + width > x + max_width:
            y += 33
            left = x
        out.extend([rect(left, y, width, 27, fill, border),
                    text(left + 10, y + 18, item, 15, theme.fg)])
        left += width + 7
    return out, y + 27

def panel(t):
    b = [rect(1,1,898,704,t.bg,t.border), rect(1,1,898,4,HOT)]
    # Identity: short editorial copy on the left, profile facts on the right.
    b += [text(26,27,'01 / IDENTITY.ROOT',14,t.accent,bold=True),
          text(874,27,'WHOAMI',13,t.muted,anchor='end'),
          text(24,69,"Because imagining it",37,t.fg,serif=True),
          text(24,106,"isn't quite enough.",37,t.fg,serif=True)]
    for i, s in enumerate(INTRO):
        b.append(text(27,137+i*21,s,15,t.fg))
    b += [line(602,46,602,201), rect(619,45,255,157,t.surface,t.border)]
    for i,(label,value) in enumerate(FACTS):
        yy = 62+i*36
        b += [text(631,yy,label,11,t.accent,bold=True), text(631,yy+17,value,14,t.fg)]
    accent_outline = "" if t.dark else f' stroke="{ACCENT_OUTLINE}"'
    b += [rect(26,220,848,32,t.surface,t.border),
          f'<circle class="pulse" cx="40" cy="236" r="4" fill="{ACID}"{accent_outline}/>',
          text(52,241,'STATUS',12,t.accent,bold=True), text(118,241,STATUS,16,t.fg),
          text(862,241,'[ IN PROGRESS ]',12,t.muted,anchor='end')]
    b += [line(26,268,874,268),line(349,285,349,638),
          text(26,290,'02 / TOOLKIT.LOG',14,t.accent,bold=True),
          text(26,328,'Tools of the trade.',30,t.fg,serif=True),
          text(27,350,'Different tools for different ideas.',13,t.muted)]
    y = 375
    for label,items in TOOLS:
        b.append(text(27,y,label,12,t.accent,bold=True))
        group,yend=chips(items,27,y+9,302,t)
        b.extend(group)
        y=yend+23
    b += [line(27,582,329,582), text(27,605,'The more I know,',18,t.muted,serif=True),
          text(27,625,'the more I can make.',18,t.muted,serif=True)]
    # Interests are full, but use compact editorial lists rather than dozens of boxes.
    b += [text(367,290,'03 / INTERESTS.LOG',14,t.accent,bold=True),
          text(367,328,'Down the rabbit hole.',30,t.fg,serif=True),
          text(369,350,'Games were my starting point. I see no',14,t.muted),
          text(369,368,'particular reason why they should be my stopping point.',14,t.muted)]
    y=391
    for label,items in INTERESTS:
        b.append(text(369,y,label,12,t.accent,bold=True))
        y+=17
        for row in wrapped(items,59):
            b.append(text(369,y,row,14,t.fg))
            y+=16
        y+=5
    # A compact terminal line: static default, rotating text only with motion enabled.
    b += [line(26,650,874,650),rect(26,663,848,31,DEEP if t.dark else PAPER,t.border),
          text(37,683,'felipe@dev:~$',13,t.muted),
          text(151,683,'>',14,t.accent,bold=True)]
    phrases=['Computer science & software engineering','Gameplay, physics & movement','Game design, analysis & ludology','Writing, storytelling & creative freedom']
    for i,phrase in enumerate(phrases):
        b.append(text(169,683,phrase,14,t.accent,bold=True,cls=f'interest interest-{i}'))
    b += [rect(519,671,7,14,ACID,None if t.dark else ACCENT_OUTLINE).replace('<rect ','<rect class="cursor" '),
          text(861,683,'./keep_creating.sh',13,t.fg,anchor='end')]
    css='''/* Static defaults are intentional: readable without animation support. */
.interest { opacity: 0; } .interest-0 { opacity: 1; }
@media (prefers-reduced-motion: no-preference) {
  .pulse { animation: pulse 3.6s ease-in-out infinite; }
  .cursor { animation: blink 1.4s steps(1,end) infinite; }
  .interest { animation: rotate 16s linear infinite; }
  .interest-0 { animation-delay: 0s; }
  .interest-1 { animation-delay: -12s; }
  .interest-2 { animation-delay: -8s; }
  .interest-3 { animation-delay: -4s; }
}
@keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: .45; } }
@keyframes blink { 0%,65% { opacity: 1; } 66%,100% { opacity: 0; } }
@keyframes rotate { 0%,22% { opacity: 1; } 24%,100% { opacity: 0; } }
'''
    return svg(900,706,'Identity, toolkit and interests', 'Felipe Costa’s profile: learning and developing myself. Full text is available in the README’s expandable text version.', b,css)

def button(label,t):
    description = "Email Felipe Costa" if label == EMAIL else label
    return svg(280,43,label,description,[rect(1,1,278,41,t.surface,t.border),rect(1,1,4,41,HOT),
                text(15,27,label,15,t.fg,bold=True),text(263,28,'↗',22,t.accent,anchor='end')])

def footer():
    return svg(900,66,'The rest of the story — felipebuilds.dev','Open the portfolio',[
        rect(1,1,898,64,HOT,INK),text(25,39,'The rest of the story.',29,DEEP,serif=True),
        text(870,27,'FELIPEBUILDS.DEV',13,DEEP,bold=True,anchor='end'),
        text(870,48,'EXPLORE PORTFOLIO ↗',15,DEEP,bold=True,anchor='end')])

def picture(dark,light,alt,width='100%'):
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{dark}">\n'
            f'  <source media="(prefers-color-scheme: light)" srcset="{light}">\n'
            f'  <img src="{light}" width="{width}" alt="{escape(alt,quote=True)}">\n</picture>')

def readme():
    header=picture('./dark.svg','./light.svg','Felipe Costa — software and game development; Unicode block-art épée fencer in a lunge.')
    nav=[]
    for slug,label,url in LINKS:
        nav.append(f'<a href="{escape(url,quote=True)}">{picture(f"./assets/{slug}-dark.svg",f"./assets/{slug}-light.svg",("LinkedIn" if slug=="linkedin" else f"Email {EMAIL}" if slug=="email" else label.title()),"32%")}</a>')
    # Keep inline elements contiguous: blank lines can create Markdown blocks in HTML.
    nav_html='\n'.join(nav)
    profile=picture('./assets/profile-dark.svg','./assets/profile-light.svg','Identity, toolkit and interests. Expand the text version below to read all content.')
    transcript=['### Because imagining it isn’t quite enough.', ' '.join(INTRO[:2])+' '+ ' '.join(INTRO[2:]),
        '**Status:** '+STATUS, '\n'.join(f'- **{k.title()}:** {v}' for k,v in FACTS), '### Tools of the trade.', 'Different tools for different ideas.',
        '\n'.join(f'- **{k.title()}:** '+', '.join(v) for k,v in TOOLS), '### Down the rabbit hole.',FOCUS,
        '\n'.join(f'- **{k.title()}:** '+', '.join(v) for k,v in INTERESTS), f'**Contact:** [{EMAIL}](mailto:{EMAIL})']
    return ('<!-- Felipe-builds / Profile README — generated by generate_profile.py -->\n'+header+'\n\n'
            '<p align="center">\n'+nav_html+'\n</p>\n\n'+profile+'\n\n'
            '<a href="https://felipebuilds.dev"><img src="./assets/portfolio-footer.svg" width="100%" alt="The rest of the story — explore felipebuilds.dev"></a>\n\n'
            '<details>\n<summary>Text version / accessibility</summary>\n\n'+'\n\n'.join(transcript)+'\n\n</details>\n')

def main():
    ASSETS.mkdir(exist_ok=True)
    for mode,theme in THEMES.items():
        (ASSETS/f'profile-{mode}.svg').write_text(panel(theme),encoding='utf-8')
        for slug,label,_ in LINKS:
            (ASSETS/f'{slug}-{mode}.svg').write_text(button(label,theme),encoding='utf-8')
    (ASSETS/'portfolio-footer.svg').write_text(footer(),encoding='utf-8')
    (ROOT/'README.md').write_text(readme(),encoding='utf-8')

if __name__=='__main__':
    main()
