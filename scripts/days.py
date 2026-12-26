#!/usr/bin/env python3
"""Draw the latest year as a GitHub-style graph in the README: the greener a day, the more entries it has.

GitHub shows a picture in a README without its links, so every day is a small picture of its own,
linked to that day's file. The graph goes between the two "graph" markers in README.md.
"""
import datetime
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "graph"
STEPS = [9, 5, 3, 1]  # at least this many entries, from the darkest green to the lightest
PITCH, LEFT, WEEKS = 13, 28, 53
WIDTH = LEFT + WEEKS * PITCH
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
# GitHub's own contribution colours: empty, then the four greens
LIGHT = ["#eff2f5", "#aceebb", "#4ac26b", "#2da44e", "#116329"]
DARK = ["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"]


def count(year):
    """Entries per day. Files not named after a day, such as undated.md, are skipped."""
    days = {}
    for f in (ROOT / year).glob("[0-9][0-9]-*/[0-9][0-9]-*.md"):
        n = len(re.findall(r"^- ", f.read_text(encoding="utf-8"), re.M))
        if n:
            day = datetime.date(int(year), int(f.parent.name[:2]), int(f.name[:2]))
            days[day] = (n, f.relative_to(ROOT).as_posix())
    return days


def level(n):
    return next((4 - i for i, least in enumerate(STEPS) if n >= least), 0)


def svg(name, width, height, body):
    """One picture for both themes: it turns dark when the page does."""
    colours = "".join(f".c{i}{{fill:{c}}}" for i, c in enumerate(LIGHT))
    dark = "".join(f".c{i}{{fill:{c}}}" for i, c in enumerate(DARK))
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width * 2}" '
        f'height="{height * 2}" font-family="{FONT}" font-size="12"><style>'
        f".b{{fill:#fff}}text{{fill:#1f2328}}.m{{fill:#59636e}}rect{{stroke:#1f2328;stroke-opacity:.05}}{colours}"
        f"@media(prefers-color-scheme:dark){{.b{{fill:#0d1117}}text{{fill:#f0f6fc}}.m{{fill:#9198a1}}"
        f'rect{{stroke:#010409}}{dark}}}</style><path class="b" d="M0 0h{width}v{height}H0z"/>{body}</svg>\n',
        encoding="utf-8")


def square(x, y, lvl):
    return f'<rect class="c{lvl}" x="{x + 2}" y="{y + 2}" width="9" height="9" rx="1.5"/>'


def picture(name, width, link, title=""):
    title = f' title="{html.escape(title)}"' if title else ""
    return (f'<a href="{link}"{title}><img src="assets/graph/{name}.svg" '
            f'width="{width * 1.8 / PITCH:.4g}%" align="top" alt=""></a>')


year = max(p.name for p in ROOT.glob("[0-9][0-9][0-9][0-9]") if p.is_dir())
days = count(year)
first = datetime.date(int(year), 1, 1)
start = first - datetime.timedelta((first.weekday() + 1) % 7)  # weeks start on Sunday

OUT.mkdir(parents=True, exist_ok=True)
for i in range(5):
    svg(i, PITCH, PITCH, square(0, 0, i))
svg("none", PITCH, PITCH, "")
for row, name in enumerate(["", "Mon", "", "Wed", "", "Fri", ""]):
    if name:
        svg(name.lower(), LEFT, PITCH, f'<text x="2" y="11">{name}</text>')
svg("side", LEFT, PITCH, "")
months = ""
for m in range(1, 13):
    col, row = divmod((datetime.date(int(year), m, 1) - start).days, 7)
    # like GitHub, a month's name stands over its first full week
    months += f'<text x="{LEFT + 2 + (col + (row > 0)) * PITCH}" y="14">{datetime.date(int(year), m, 1):%b}</text>'
svg("months", WIDTH, 20, months)
svg("key", WIDTH, 22, f'<text class="m" x="{WIDTH - 136}" y="16" text-anchor="end">Less</text>'
    + "".join(square(WIDTH - 132 + i * 14, 5, i) for i in range(5))
    + f'<text class="m" x="{WIDTH - 60}" y="16">More</text>')

rows = [picture("months", WIDTH, year)]
for row, side in enumerate(["side", "mon", "side", "wed", "side", "fri", "side"]):
    line = [picture(side, LEFT, year)]
    for week in range(WEEKS):
        day = start + datetime.timedelta(week * 7 + row)
        n, link = days.get(day, (0, "CONTRIBUTING.md"))
        entries = "nothing yet" if not n else "1 entry" if n == 1 else f"{n} entries"
        line.append(picture("none", PITCH, year) if str(day.year) != year else
                    picture(level(n), PITCH, link, f"{day.day} {day:%B %Y}: {entries}"))
    rows.append("".join(line))
rows.append(picture("key", WIDTH, year))

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
new = re.sub(r"(<!-- graph -->\n).*?(\n<!-- /graph -->)",
             lambda m: m[1] + "<kbd>" + "<br>\n".join(rows) + "</kbd>" + m[2], text, flags=re.S)
if "<!-- graph -->" not in text:
    raise SystemExit("README.md has lost its graph markers")
readme.write_text(new, encoding="utf-8")
print(f"{sum(n for n, _ in days.values())} entries on {len(days)} days of {year}")
