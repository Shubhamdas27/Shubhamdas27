"""Generate the profile's original SVG artwork. Python standard library only.

Run from anywhere: python scripts/generate_assets.py
The README uses picture sources for mobile layouts and reduced motion.
All assets are self-contained: no fonts, images, scripts, or remote services.
"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
BG = "#0c141c"
PANEL = "#111d27"
LINE = "#24353f"
WHITE = "#f0f4f2"
MUTED = "#9bafb8"
MINT = "#b5f4cf"
SANS = "Segoe UI,Arial,sans-serif"
MONO = "Consolas,monospace"


def text(x, y, value, size=24, color=WHITE, weight=400, mono=False, extra=""):
    family = MONO if mono else SANS
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" font-family="{family}" {extra}>'
            f'{escape(value)}</text>')


def svg(width, height, title, body, description=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}" '
            f'role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{escape(title)}</title>\n'
            f'<desc id="desc">{escape(description or title)}</desc>\n'
            f'{body}\n</svg>\n')


def write(name, width, height, title, body, description=""):
    (ASSETS / name).write_text(svg(width, height, title, body, description), encoding="utf-8")


def orbit(cx, cy, scale=1, animated=True):
    rotate = ('<animateTransform attributeName="transform" type="rotate" '
              'from="0" to="360" dur="36s" repeatCount="indefinite"/>' if animated else '')
    travel = ('<animateMotion dur="12s" repeatCount="indefinite" '
              'path="M 0,-138 A 138,138 0 1,1 0,138 A 138,138 0 1,1 0,-138"/>' if animated else '')
    pulse = ('<animate attributeName="r" values="61;67;61" dur="5s" '
             'repeatCount="indefinite"/>' if animated else '')
    return f'''
<g transform="translate({cx} {cy}) scale({scale})">
  <circle r="191" fill="none" stroke="{LINE}" stroke-dasharray="2 12"/>
  <path d="M-219 0H-170M170 0H219M0-219V-170M0 170V219" stroke="{LINE}"/>
  <circle r="138" fill="none" stroke="{LINE}"/>
  <g>{rotate}
    <circle r="167" fill="none" stroke="{MINT}" stroke-opacity=".65" stroke-width="2"
      stroke-dasharray="110 939" transform="rotate(-90)"/>
    <circle cx="167" r="4" fill="{MINT}"/>
    <circle cx="-167" r="3" fill="{MUTED}"/>
  </g>
  <path d="M-95-95L95 95M95-95L-95 95" stroke="{LINE}"/>
  <rect x="-94" y="-94" width="188" height="188" rx="36" fill="none" stroke="{LINE}" transform="rotate(45)"/>
  <circle r="65" fill="{PANEL}" stroke="{MINT}" stroke-opacity=".5">{pulse}</circle>
  {text(0, 16, 'sd.', 52, MINT, 600, extra='text-anchor="middle" letter-spacing="-4"')}
  <circle r="5" fill="{MINT}" cx="0" cy="{0 if animated else -138}">{travel}</circle>
  <rect x="-62" y="-211" width="124" height="35" rx="17" fill="{PANEL}" stroke="{LINE}"/>
  {text(0, -188, 'IDEA', 17, MUTED, mono=True, extra='text-anchor="middle" letter-spacing="3"')}
  <rect x="128" y="70" width="103" height="35" rx="17" fill="{PANEL}" stroke="{LINE}"/>
  {text(179, 93, 'CODE', 17, MUTED, mono=True, extra='text-anchor="middle" letter-spacing="3"')}
  <rect x="-209" y="70" width="103" height="35" rx="17" fill="{PANEL}" stroke="{LINE}"/>
  {text(-157, 93, 'SHIP', 17, MUTED, mono=True, extra='text-anchor="middle" letter-spacing="3"')}
</g>'''


def hero(mobile=False, animated=True):
    width, height = (720, 860) if mobile else (1440, 600)
    x = 46 if mobile else 70
    dots = '<pattern id="dots" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#39505c" opacity=".32"/></pattern>'
    body = f'<defs>{dots}</defs><rect width="100%" height="100%" rx="24" fill="{BG}"/>'
    body += '<rect x="1" y="1" width="99.8%" height="99.6%" rx="24" fill="url(#dots)" stroke="#24353f"/>'
    body += f'<path d="M{x} 100H{width-x}" stroke="{LINE}"/>'
    body += text(x, 64, 'SD / THE BUILDER FILES', 20, MINT, 500, True, 'letter-spacing="2"')
    if mobile:
        body += text(x, 182, 'Shubham Das.', 75, WHITE, 700, extra='letter-spacing="-3"')
        body += text(x, 241, 'Full stack developer. AI explorer.', 29, MINT, 500)
        body += text(x, 290, 'Turning ideas into useful products.', 25, MUTED)
        body += orbit(360, 532, .76, animated)
        body += f'<path d="M{x} 737H{width-x}" stroke="{LINE}"/>'
        body += f'<circle cx="{x+5}" cy="780" r="5" fill="{MINT}"/>'
        body += text(x+24, 787, 'OPEN TO COLLABORATE', 19, MINT, mono=True)
        body += text(width-x, 824, 'BHOPAL, INDIA / BUILD · LEARN · REPEAT', 17, MUTED, mono=True, extra='text-anchor="end"')
    else:
        body += f'<circle cx="1064" cy="58" r="5" fill="{MINT}"/>'
        body += text(1082, 65, 'OPEN TO COLLABORATE', 19, MINT, mono=True)
        body += text(x-4, 241, 'Shubham Das.', 108, WHITE, 700, extra='letter-spacing="-5"')
        body += text(x, 307, 'Full stack developer. AI explorer.', 33, MINT, 500)
        body += text(x, 362, 'I connect thoughtful interfaces, solid APIs,', 25, MUTED)
        body += text(x, 398, 'and AI that makes itself useful.', 25, MUTED)
        body += orbit(1133, 310, .86, animated)
        body += f'<path d="M{x} 488H{width-x}" stroke="{LINE}"/>'
        body += text(x, 539, 'REACT / NEXT.JS / TYPESCRIPT / GEN AI', 20, MUTED, mono=True)
        body += text(width-x, 539, 'BHOPAL, INDIA ↗', 20, MINT, mono=True, extra='text-anchor="end"')
    suffix = '-mobile' if mobile else ''
    suffix += '' if animated else '-still'
    write(f'hero{suffix}.svg', width, height, 'Shubham Das — full stack developer & AI explorer', body,
          'Bhopal, India. Turning ideas into useful products. Open to collaboration. A slowly rotating orbit connects idea, code, and ship.' if animated else
          'Bhopal, India. Turning ideas into useful products. Open to collaboration. Static artwork for reduced motion.')


def glyph(kind, color):
    common = f'fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"'
    if kind == 'auralis':
        shape = '<path d="M8 49V31M20 57V22M32 65V13M44 56V22M56 48V31"/><path d="M7 70H57" opacity=".3"/>'
    elif kind == 'autofill':
        shape = '<rect x="7" y="10" width="48" height="58" rx="8"/><path d="M18 26H35M18 39H32M18 52H27M38 49L44 55L59 37"/>'
    elif kind == 'sevadaan':
        shape = '<path d="M32 59S5 43 5 27C5 12 25 10 32 25C39 10 59 12 59 27C59 43 32 59 32 59Z"/><path d="M15 69H49" opacity=".3"/>'
    else:
        shape = '<rect x="14" y="16" width="36" height="53" rx="10" transform="rotate(-12 32 42)"/><path d="M21 14L42 10M24 36L39 33L27 52L43 49M53 11L58 4M60 24L68 22"/>'
    return f'<g transform="translate(653 48)" {common}>{shape}</g>'


def project(slug, number, category, title, lines, tags, color, mobile_lines):
    body = f'<rect x="1" y="1" width="778" height="338" rx="20" fill="{BG}" stroke="{LINE}"/>'
    body += f'<path d="M34 0H146" stroke="{color}" stroke-width="3"/>'
    body += text(36, 63, f'{number} / {category}', 20, color, mono=True, extra='letter-spacing="1"')
    body += glyph(slug, color)
    body += text(34, 137, title, 51, WHITE, 650, extra='letter-spacing="-1.5"')
    for i, line in enumerate(lines):
        body += text(36, 185+i*32, line, 25, MUTED)
    body += f'<path d="M36 254H744" stroke="{LINE}"/>'
    body += text(36, 300, tags, 19, MUTED, mono=True)
    body += text(740, 301, '↗', 31, color, extra='text-anchor="end"')
    write(f'project-{slug}.svg', 780, 340, f'{title} — {category.lower()}', body,
          ' '.join(lines) + ' ' + tags + '. View repository.')
    body = f'<rect x="1" y="1" width="358" height="418" rx="18" fill="{BG}" stroke="{LINE}"/>'
    body += f'<path d="M24 0H112" stroke="{color}" stroke-width="3"/>'
    body += text(24, 55, number + ' / SELECTED', 20, color, mono=True)
    body += text(22, 139, title, 44, WHITE, 650, extra='letter-spacing="-1.5"')
    for i, line in enumerate(mobile_lines):
        body += text(24, 201+i*38, line, 27, MUTED)
    body += f'<path d="M24 326H336" stroke="{LINE}"/>'
    body += text(24, 375, tags.split(' / ')[0], 20, MUTED, mono=True)
    body += text(333, 376, '↗', 31, color, extra='text-anchor="end"')
    write(f'project-{slug}-mobile.svg', 360, 420, f'{title} — {category.lower()}', body,
          ' '.join(lines) + ' ' + tags + '. View repository.')


def main():
    ASSETS.mkdir(exist_ok=True)
    for mobile in (False, True):
        for animated in (False, True):
            hero(mobile, animated)
    project('auralis', '01', 'AI + AUTOMATION', 'Auralis AI',
            ['Intelligent workflows. Better chatbots.', 'Less busywork for businesses.'],
            'TYPESCRIPT / AI AUTOMATION', MINT, ['Intelligent workflows.', 'Better chatbots.'])
    project('autofill', '02', 'PRODUCTIVITY', 'Autofill.AI',
            ['Forms that practically fill themselves.', 'AI meets browser automation.'],
            'JAVASCRIPT / AUTOMATION', '#a8d7fa', ['Forms, filled by AI.', 'Less repetitive work.'])
    project('sevadaan', '03', 'SOCIAL IMPACT', 'SevaDaan',
            ['Connecting NGOs, volunteers, and donors.', 'A shared space for doing good.'],
            'TYPESCRIPT / COMMUNITY', '#e3c894', ['NGOs. Volunteers.', 'Donors. Connected.'])
    project('fizz', '04', '3D + MOTION', 'Fizz',
            ['A playful storefront with a little fizz.', '3D, motion, and a fictional soda brand.'],
            'TYPESCRIPT / CREATIVE WEB', '#f2b5a7', ['A playful 3D shop.', 'Made to pop.'])
    body = f'<rect width="1440" height="148" rx="20" fill="{BG}"/>'
    body += f'<path d="M45 43H1395" stroke="{LINE}"/>'
    body += text(48, 99, 'STAY CURIOUS. BUILD USEFUL THINGS.', 24, MINT, mono=True, extra='letter-spacing="2"')
    body += text(1390, 102, 'sd.', 42, WHITE, 600, extra='text-anchor="end" letter-spacing="-3"')
    write('footer.svg', 1440, 148, 'Stay curious. Build useful things. — Shubham Das', body)
    body = f'<rect width="720" height="180" rx="20" fill="{BG}"/>'
    body += f'<path d="M36 35H684" stroke="{LINE}"/>'
    body += text(36, 92, 'STAY CURIOUS.', 25, MINT, mono=True, extra='letter-spacing="2"')
    body += text(36, 134, 'BUILD USEFUL THINGS.', 25, MINT, mono=True, extra='letter-spacing="2"')
    body += text(677, 131, 'sd.', 49, WHITE, 600, extra='text-anchor="end" letter-spacing="-3"')
    write('footer-mobile.svg', 720, 180, 'Stay curious. Build useful things. — Shubham Das', body)
    print(f'Generated {len(list(ASSETS.glob("*.svg")))} SVG assets in {ASSETS}')


if __name__ == '__main__':
    main()
