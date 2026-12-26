#!/usr/bin/env python3
"""Draw the latest year as a GitHub-style graph: the greener a day, the more entries it has."""
import datetime
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
STEPS = [9, 5, 3, 1]  # at least this many entries, from the darkest green to the lightest
CELL, PITCH, LEFT, TOP = 10, 13, 32, 20
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
# GitHub's own contribution colours: empty, then the four greens
THEMES = {
    "light": {"cells": ["#eff2f5", "#aceebb", "#4ac26b", "#2da44e", "#116329"],
              "edge": "#1f2328", "text": "#1f2328", "muted": "#59636e"},
    "dark": {"cells": ["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"],
             "edge": "#010409", "text": "#f0f6fc", "muted": "#9198a1"},
}


def count(year):
    """Entries per day. Files not named after a day, such as undated.md, are skipped."""
    days = {}
    for f in (ROOT / year).glob("[0-9][0-9]-*/[0-9][0-9]-*.md"):
        n = len(re.findall(r"^- ", f.read_text(encoding="utf-8"), re.M))
        days[datetime.date(int(year), int(f.parent.name[:2]), int(f.name[:2]))] = n
    return days


def level(n):
    return next((4 - i for i, least in enumerate(STEPS) if n >= least), 0)


def draw(year, days, label, theme):
    first = datetime.date(int(year), 1, 1)
    offset = (first.weekday() + 1) % 7  # weeks start on Sunday
    length = (datetime.date(int(year) + 1, 1, 1) - first).days
    width = LEFT + (length + offset - 1) // 7 * PITCH + CELL + 2

    def cell(x, y, lvl):
        return (f'<rect x="{x + .5}" y="{y + .5}" width="{CELL - 1}" height="{CELL - 1}" rx="1.5" '
                f'fill="{theme["cells"][lvl]}" stroke="{theme["edge"]}" stroke-opacity=".05"/>')

    def text(x, y, words, colour="text", extra=""):
        return f'<text x="{x}" y="{y}" fill="{theme[colour]}"{extra}>{words}</text>'

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 131" width="{width}" '
           f'height="131" role="img" aria-label="{label}" font-family="{FONT}" font-size="12">']
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(text(1, TOP + row * PITCH + 9, name))
    for i in range(length):
        day = first + datetime.timedelta(i)
        col, row = divmod(i + offset, 7)
        x = LEFT + col * PITCH
        if day.day == 1:
            # like GitHub, a month's name stands over its first full week
            out.append(text(x + (PITCH if row else 0), 12, f"{day:%b}"))
        out.append(cell(x, TOP + row * PITCH, level(days.get(day, 0))))
    key = width - 132
    out.append(text(key - 4, 128, "Less", "muted", ' text-anchor="end"'))
    out += [cell(key + i * 14, 119, i) for i in range(5)]
    out.append(text(key + 70, 128, "More", "muted"))
    return "\n".join([*out, "</svg>", ""])


year = max(p.name for p in ROOT.glob("[0-9][0-9][0-9][0-9]") if p.is_dir())
days = count(year)
label = f"{sum(days.values())} entries on {sum(n > 0 for n in days.values())} days of {year}"
for name, theme in THEMES.items():
    (ROOT / "assets" / f"days-{name}.svg").write_text(draw(year, days, label, theme), encoding="utf-8")
print(label)
