#!/usr/bin/env python3
"""Draw assets/days.svg: one dot per day of the latest year, sized by its number of entries."""
import datetime
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
# (at least this many entries, radius, colour)
STEPS = [
    (9, 6.6, "#ff8c1a"),  # orange
    (6, 6.0, "#ee3f7c"),  # rose
    (5, 5.4, "#c65fdc"),  # orchid
    (4, 4.8, "#6a4de0"),  # indigo
    (2, 4.2, "#35a4ec"),  # sky
    (1, 3.6, "#17b897"),  # teal
]


def count(year):
    """Entries per day. Files not named after a day, such as undated.md, are skipped."""
    days = {}
    for f in (ROOT / year).glob("[0-9][0-9]-*/[0-9][0-9]-*.md"):
        n = len(re.findall(r"^- ", f.read_text(encoding="utf-8"), re.M))
        days[datetime.date(int(year), int(f.parent.name[:2]), int(f.name[:2]))] = n
    return days


def draw(year, days):
    first = datetime.date(int(year), 1, 1)
    dots, col = [], 0
    for i in range((datetime.date(int(year) + 1, 1, 1) - first).days):
        day = first + datetime.timedelta(i)
        col, row = divmod(i + first.weekday(), 7)
        r, look = 2.5, 'fill="#8b949e" opacity=".4"'
        for least, radius, colour in STEPS:
            if days.get(day, 0) >= least:
                r, look = radius, f'fill="{colour}"'
                break
        dots.append(f'<circle cx="{col * 14 + 10}" cy="{row * 14 + 10}" r="{r}" {look}/>')
    width = col * 14 + 20
    label = f"{sum(days.values())} entries on {sum(n > 0 for n in days.values())} days of {year}"
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 104" '
            f'width="{width}" height="104" role="img" aria-label="{label}">')
    return "\n".join([head, *dots, "</svg>", ""]), label


year = max(p.name for p in ROOT.glob("[0-9][0-9][0-9][0-9]") if p.is_dir())
svg, label = draw(year, count(year))
(ROOT / "assets" / "days.svg").write_text(svg, encoding="utf-8")
print(label)
