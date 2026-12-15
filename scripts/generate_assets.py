"""Build the minimal profile artwork with Python's standard library.

Run: python scripts/generate_assets.py
The original cover and the owner's public GitHub avatar are embedded so SVGs
load inside GitHub's image sandbox. No runtime image/font services are used.
"""

import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
SANS = 'Segoe UI,Arial,sans-serif'
THEMES = {
    'dark': {'bg':'#0d1117', 'fg':'#f0f0f0', 'muted':'#93989e', 'line':'#30343a', 'pill':'#171b21'},
    'light': {'bg':'#ffffff', 'fg':'#202124', 'muted':'#6a6c72', 'line':'#e4e5e7', 'pill':'#f6f7f8'},
}


def embedded(name):
    data = base64.b64encode((ASSETS / name).read_bytes()).decode('ascii')
    return 'data:image/jpeg;base64,' + data


def text(x, y, value, size, color, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{SANS}" font-size="{size}" {extra}>{escape(value)}</text>'


def write(name, w, h, title, description, content):
    source = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
              f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">'
              f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>'
              + content + '</svg>\n')
    (ASSETS / name).write_text(source, encoding='utf-8')


def falling_leaves(w, h, animated):
    leaves = ''
    # Separate vector leaves move gently over the original illustration.
    for i, (x, y, scale) in enumerate(((112,90,.8),(365,200,.6),(626,62,.9),(838,290,.6),(1110,143,.8),(1300,300,.5))):
        x = x * w / 1440
        y = y * h / 480
        motion = (f'<animateTransform attributeName="transform" type="translate" '
                  f'values="0 0;95 -28;190 12" dur="{10+i*1.3}s" begin="-{i*2}s" '
                  f'repeatCount="indefinite"/>' if animated else '')
        fading = (f'<animate attributeName="opacity" values="0;.65;.65;0" '
                  f'keyTimes="0;.15;.75;1" dur="{10+i*1.3}s" begin="-{i*2}s" '
                  'repeatCount="indefinite"/>' if animated else '')
        leaves += f'''<g transform="translate({x} {y})"><g opacity=".55">{motion}{fading}
          <path d="M0-12 3-4 9-8 7-1 14 0 5 4 6 11 0 6-6 11-5 4-14 0-7-1-9-8-3-4Z"
            transform="rotate({i*31}) scale({scale})" fill="#b34c21"/>
        </g></g>'''
    return leaves


def profile(theme, mobile=False, animated=True):
    t = THEMES[theme]
    w, h, cover_h = (720, 700, 330) if mobile else (1440, 750, 480)
    avatar_x, avatar_y, avatar_size = (24,264,138) if mobile else (32,394,184)
    camera = ('<animateTransform attributeName="transform" type="scale" '
              'values="1;1.025;1" dur="18s" repeatCount="indefinite"/>' if animated else '')
    c = f'''<defs>
      <clipPath id="cover"><rect width="{w}" height="{cover_h}" rx="22"/></clipPath>
      <clipPath id="avatar"><circle cx="{avatar_x+avatar_size/2}" cy="{avatar_y+avatar_size/2}" r="{avatar_size/2}"/></clipPath>
    </defs>
    <g clip-path="url(#cover)">
      <g>{camera}<image href="{embedded('cover-art.jpg')}" x="0" y="0" width="{w}" height="{cover_h}" preserveAspectRatio="xMaxYMid slice"/></g>
      {falling_leaves(w, cover_h, animated)}
    </g>
    <circle cx="{avatar_x+avatar_size/2}" cy="{avatar_y+avatar_size/2}" r="{avatar_size/2+9}" fill="{t['bg']}"/>
    <image href="{embedded('avatar.jpg')}" x="{avatar_x}" y="{avatar_y}" width="{avatar_size}" height="{avatar_size}" clip-path="url(#avatar)"/>
    '''
    if mobile:
        pill_x, pill_y, pill_w, pill_h = 417,360,280,45
        name_y, name_size, role_y = 498,65,558
        c += text(24, 607, 'Building useful things with AI.', 27, t['muted'])
        c += text(24, 665, 'Bhopal, India', 23, t['muted'])
    else:
        pill_x, pill_y, pill_w, pill_h = 1085,512,325,52
        name_y, name_size, role_y = 650,72,712
        c += text(1405, 712, 'Bhopal, India', 25, t['muted'], 'text-anchor="end"')
    c += f'<rect x="{pill_x}" y="{pill_y}" width="{pill_w}" height="{pill_h}" rx="{pill_h/2}" fill="{t["pill"]}" stroke="{t["line"]}"/>'
    c += f'<circle cx="{pill_x+24}" cy="{pill_y+pill_h/2}" r="5" fill="#2fbc86"/>'
    c += text(pill_x+42, pill_y+pill_h/2+8, 'Open to collaborate', 23 if mobile else 26, t['fg'])
    c += f'<text x="{24 if mobile else 32}" y="{name_y}" fill="{t["fg"]}" font-family="Georgia,Times New Roman,serif" font-size="{name_size}" font-style="italic" letter-spacing="-2">Shubham Das</text>'
    c += text(24 if mobile else 34, role_y, 'Full Stack Developer & AI Explorer', 30 if mobile else 31, t['muted'])
    suffix = ('-mobile' if mobile else '') + ('' if animated else '-still')
    write(f'profile-{theme}{suffix}.svg', w, h, 'Shubham Das — Full Stack Developer & AI Explorer',
          'Bhopal, India. Open to collaborate. An original anime sunset with gently drifting autumn leaves, and Shubham’s own GitHub avatar.', c)


def stack(theme, animated=True, mobile=False):
    t = THEMES[theme]
    w = 720 if mobile else 1440
    tools = [('React','◎',151),('Next.js','N',167),('TypeScript','TS',201),('Tailwind CSS','≈',229),
             ('Node.js','⬡',183),('Python','Py',168),('PostgreSQL','▱',219),('Docker','▦',168),
             ('OpenAI','✳',172),('LangChain','∞',202)]
    total = sum(width+16 for _,_,width in tools)
    chips = ''
    x = 0
    for label, icon, width in tools:
        chips += f'<rect x="{x}" y="12" width="{width}" height="62" rx="31" fill="{t["pill"]}" stroke="{t["line"]}"/>'
        chips += text(x+20, 52, icon, 25 if len(icon)<2 else 19, t['fg'], 'font-weight="600"')
        chips += text(x+60, 52, label, 24, t['muted'], 'font-weight="500"')
        x += width+16
    if animated:
        movement = f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-{total} 0" dur="38s" repeatCount="indefinite"/>'
        c = f'<g>{movement}{chips}<g transform="translate({total} 0)">{chips}</g></g>'
        # The edge fades use opaque stops so chips disappear without hard cuts.
        c += f'''<defs><linearGradient id="edge"><stop stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['bg']}" stop-opacity="0"/></linearGradient></defs>
        <rect width="60" height="88" fill="url(#edge)"/>
        <rect x="{w-60}" width="60" height="88" fill="url(#edge)" transform="translate({2*w-60} 0) scale(-1 1)"/>'''
        height = 88
    else:
        # A fixed grid exposes every tool when motion is disabled.
        c = ''
        x = 10
        for index, (label, icon, width) in enumerate(tools):
            columns = 2 if mobile else 5
            if index % columns == 0:
                x = 10
            y = 12 + (index // columns) * 78
            c += f'<rect x="{x}" y="{y}" width="{width}" height="62" rx="31" fill="{t["pill"]}" stroke="{t["line"]}"/>'
            c += text(x+20, y+40, icon, 25 if len(icon)<2 else 19, t['fg'], 'font-weight="600"')
            c += text(x+60, y+40, label, 24, t['muted'], 'font-weight="500"')
            x += 340 if mobile else width+16
        height = 398 if mobile else 164
    suffix = ('-mobile' if mobile else '') + ('' if animated else '-still')
    write(f'stack-{theme}{suffix}.svg', w, height, 'Tech stack',
          ', '.join(label for label,_,_ in tools), c)


def main():
    for theme in THEMES:
        for animated in (False, True):
            for mobile in (False, True):
                profile(theme, mobile, animated)
                stack(theme, animated, mobile)
    print('Generated 8 profile headers and 8 tech strips.')


if __name__ == '__main__':
    main()
