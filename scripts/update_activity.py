"""Refresh artwork from the owner's public, anonymous GitHub calendar.

python scripts/update_activity.py
python scripts/update_activity.py --from-html path/to/calendar.html

No API token or third-party statistics service is needed. Validation happens
before replacing the saved snapshot so a format/network failure preserves it.
"""

import argparse
from datetime import date, datetime, timezone
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

from generate_assets import ASSETS, ROOT, THEMES, text, write

USERNAME = 'Shubhamdas27'
SOURCE = f'https://github.com/users/{USERNAME}/contributions'


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.counts = {}
        self.tip = None
        self.tip_text = []
        self.summary = False
        self.summary_text = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == 'td' and attrs.get('data-date'):
            self.days[attrs['id']] = {'date':attrs['data-date'], 'level':int(attrs['data-level'])}
        if tag == 'tool-tip' and attrs.get('for'):
            self.tip = attrs['for']
            self.tip_text = []
        if tag == 'h2' and attrs.get('id') == 'js-contribution-activity-description':
            self.summary = True

    def handle_data(self, data):
        if self.tip:
            self.tip_text.append(data)
        if self.summary:
            self.summary_text.append(data)

    def handle_endtag(self, tag):
        if tag == 'tool-tip' and self.tip:
            match = re.match(r'\s*(No|[\d,]+) contributions?\b', ''.join(self.tip_text))
            if match:
                self.counts[self.tip] = 0 if match[1] == 'No' else int(match[1].replace(',',''))
            self.tip = None
        if tag == 'h2':
            self.summary = False


def parse_calendar(source):
    parser = CalendarParser()
    parser.feed(source)
    if not 350 <= len(parser.days) <= 380:
        raise ValueError('Public calendar must contain a full year of daily cells')
    days = []
    for key, day in parser.days.items():
        if key not in parser.counts:
            raise ValueError('A calendar cell is missing its contribution count')
        count = parser.counts[key]
        if not 0 <= day['level'] <= 4 or count < 0 or (day['level'] == 0) != (count == 0):
            raise ValueError('Invalid contribution count or level')
        date.fromisoformat(day['date'])
        days.append({**day, 'count':count})
    days.sort(key=lambda item:item['date'])
    if len({day['date'] for day in days}) != len(days):
        raise ValueError('Duplicate calendar date')
    for before, after in zip(days, days[1:]):
        if (date.fromisoformat(after['date']) - date.fromisoformat(before['date'])).days != 1:
            raise ValueError('Calendar must be continuous')
    summary = re.search(r'([\d,]+)\s+contributions?\s+in the last year', ''.join(parser.summary_text))
    total = sum(day['count'] for day in days)
    if not summary or int(summary[1].replace(',','')) != total:
        raise ValueError('Daily counts do not match GitHub’s public total')
    return {'username':USERNAME, 'source':SOURCE, 'updated':datetime.now(timezone.utc).date().isoformat(),
            'from':days[0]['date'], 'through':days[-1]['date'], 'total':total, 'days':days}


def stats(days):
    best = current = 0
    for day in days:
        current = current+1 if day['count'] else 0
        best = max(best,current)
    return sum(day['count']>0 for day in days), best


def artwork(snapshot, theme, mobile=False):
    t = THEMES[theme]
    w, h = (720,480) if mobile else (1440,420)
    colors = (['#161b22','#41311f','#81502a','#be793c','#e9a65d'] if theme == 'dark' else
              ['#f0f0ed','#f1dfbd','#e6bf82','#cf9346','#9d642e'])
    active, longest = stats(snapshot['days'])
    card = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="20" fill="{t["bg"]}" stroke="{t["line"]}"/>'
    if mobile:
        columns, pitch, cell, left, top = 26,24,18,52,230
        card += text(30,53,'A little proof of progress.',27,t['muted'])
        for x, number, label in ((30,snapshot['total'],'CONTRIBUTIONS'),(275,active,'ACTIVE DAYS'),(510,longest,'BEST STREAK')):
            card += text(x,119,str(number),48,t['fg'],'font-weight="600"')
            card += text(x,151,label,17,t['muted'])
        card += text(30,192,'Last 26 weeks',19,t['muted'])
    else:
        columns, pitch, cell, left, top = 53,24,18,84,182
        card += text(38,54,'A little proof of progress.',28,t['muted'])
        for x, number, label in ((38,snapshot['total'],'contributions'),(445,active,'active days'),(845,longest,'day best streak')):
            card += text(x,121,str(number),49,t['fg'],'font-weight="600"')
            card += text(x+112,117,label,24,t['muted'])
    all_days = snapshot['days']
    start = date.fromisoformat(all_days[0]['date'])
    weeks = ((date.fromisoformat(all_days[-1]['date'])-start).days)//7+1
    offset = max(0,weeks-columns)
    months = set()
    for day in all_days:
        current = date.fromisoformat(day['date'])
        ix = (current-start).days
        column = ix//7-offset
        if column < 0:
            continue
        row = (current.weekday()+1)%7
        x,y = left+column*pitch,top+row*pitch
        card += (f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="4" '
                 f'fill="{colors[day["level"]]}"><title>{escape(day["date"])}: {day["count"]} contributions</title></rect>')
        key = current.strftime('%Y-%m')
        if current.day <= 7 and key not in months:
            months.add(key)
            card += text(x,top-15,current.strftime('%b'),17,t['muted'])
    for row,label in ((1,'M'),(3,'W'),(5,'F')):
        card += text(left-30,top+row*pitch+15,label,16,t['muted'])
    updated = date.fromisoformat(snapshot['updated']).strftime('%d %b %Y')
    card += text(30 if mobile else 38,h-30,f'Updated {updated} · public activity · last year',17 if mobile else 20,t['muted'])
    suffix = '-mobile' if mobile else ''
    write(f'activity-{theme}{suffix}.svg',w,h,'Public GitHub Activity — '+USERNAME,
          f'{snapshot["total"]} public contributions, {active} active days, and a {longest}-day longest streak in the public calendar. Updated {updated}.',card)


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--from-html',type=Path)
    options = args.parse_args()
    if options.from_html:
        source = options.from_html.read_text(encoding='utf-8')
    else:
        with urlopen(Request(SOURCE,headers={'User-Agent':'Mozilla/5.0 (Profile activity refresh)'}),timeout=30) as response:
            source = response.read().decode('utf-8')
    snapshot = parse_calendar(source)
    target = ROOT/'data/activity.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(snapshot,indent=2)+'\n',encoding='utf-8')
    for theme in THEMES:
        for mobile in (False,True):
            artwork(snapshot,theme,mobile)
    print(f'{snapshot["total"]} public contributions; {len(snapshot["days"])} calendar days verified.')


if __name__ == '__main__':
    main()
