"""Render a public GitHub contribution calendar as a Night Fury flight scene.

Uses Python's standard library and the public profile calendar. GitHub's HTML
markup is an external dependency. Validate it before replacing the last image.
"""

import argparse
from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import urllib.parse
import urllib.request


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.tooltips = {}
        self.tooltip_id = None
        self.tooltip_text = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.cells[attrs["id"]] = (attrs["data-date"], int(attrs["data-level"]))
        if tag == "tool-tip" and "for" in attrs:
            self.tooltip_id = attrs["for"]
            self.tooltip_text = []

    def handle_data(self, data):
        if self.tooltip_id is not None:
            self.tooltip_text.append(data)

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self.tooltip_id is not None:
            self.tooltips[self.tooltip_id] = "".join(self.tooltip_text).strip()
            self.tooltip_id = None

    def days(self):
        days = []
        for element_id, (day, level) in self.cells.items():
            text = self.tooltips.get(element_id, "")
            match = re.match(r"(No|[\d,]+) contributions? on ", text)
            if not match or level not in range(5):
                raise ValueError(f"Unrecognized calendar cell for {day}: {text!r}")
            count = 0 if match[1] == "No" else int(match[1].replace(",", ""))
            days.append((date.fromisoformat(day), count, level))
        days.sort()
        if not 350 <= len(days) <= 371:
            raise ValueError(f"Expected a full contribution year, found {len(days)} days")
        if any((b[0] - a[0]).days != 1 for a, b in zip(days, days[1:])):
            raise ValueError("Contribution dates are duplicated or discontinuous")
        return days


def render(days, username):
    start, end = days[0][0], days[-1][0]
    sunday_offset = (start.weekday() + 1) % 7
    colors = ["#1d333c", "#385b49", "#5d8558", "#8eb771", "#c0dc91"]
    total = sum(day[1] for day in days)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="270" viewBox="0 0 1000 270" role="img" aria-labelledby="title desc">
<title id="title">A year in flight</title>
<desc id="desc">{escape(username)}: {total} contributions from {start} through {end}. Each square is one day. Toothless flies above the calendar.</desc>
<style>
.fly{{animation:flight 22s linear infinite;offset-path:path('M 68 80 C 260 29 410 113 535 73 S 790 35 930 76');offset-rotate:0deg}}
@keyframes flight{{from{{offset-distance:0%}}to{{offset-distance:100%}}}}
@media(prefers-reduced-motion:reduce){{.fly{{animation:none;transform:translate(760px,70px);offset-path:none}}}}
</style>
<rect width="1000" height="270" rx="14" fill="#101e29"/>
<text x="34" y="40" fill="#eeeade" font-family="Georgia,serif" font-size="25">A year in flight</text>
<text x="966" y="39" text-anchor="end" fill="#b3c6b9" font-family="Arial,sans-serif" font-size="13">{total:,} contributions</text>
<path d="M 68 80 C 260 29 410 113 535 73 S 790 35 930 76" fill="none" stroke="#6d9571" stroke-opacity=".4" stroke-dasharray="2 7"/>
<g class="fly" fill="#080f18" stroke="#809984" stroke-width=".7">
 <path d="M0 0Q-13-22-42-17L-31-5Q-21-12-12 2L-5 5 -13 13 0 9 13 13 5 5 12 2Q21-12 31-5L42-17Q13-22 0 0Z"/>
 <path d="M-4 5Q-3 22 5 26L7 21 2 17" fill="none" stroke-width="3"/>
 <path d="m4 22 8-2-1 8-7-3Z" fill="#ad5a4d" stroke="none"/>
 <ellipse cx="0" cy="-3" rx="7" ry="5"/>
 <path d="m-5-5-2-7 4 5M5-5l2-7-4 5" stroke-width="2"/>
 <path d="M-4-3h2M2-3h2" stroke="#b7d980" stroke-width="1.5"/>
</g>''']
    last_month = None
    for day, count, level in days:
        offset = (day - start).days + sunday_offset
        week, weekday = divmod(offset, 7)
        x, y = 78 + week * 16, 119 + weekday * 13
        if day.month != last_month and (day.day == 1 or day == start):
            parts.append(f'<text x="{x}" y="108" fill="#93aaa9" font-family="Arial,sans-serif" font-size="10">{day:%b}</text>')
            last_month = day.month
        parts.append(f'<rect x="{x}" y="{y}" width="12" height="10" rx="2" fill="{colors[level]}"><title>{day}: {count} contributions</title></rect>')
    for row, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        parts.append(f'<text x="37" y="{127 + row * 13}" fill="#93aaa9" font-family="Arial,sans-serif" font-size="10">{label}</text>')
    parts.append(f'<text x="34" y="246" fill="#93aaa9" font-family="Arial,sans-serif" font-size="11">Public profile calendar · {start:%d %b %Y} to {end:%d %b %Y}</text>')
    parts.append('<text x="821" y="246" fill="#93aaa9" font-family="Arial,sans-serif" font-size="10">Less</text>')
    for i, color in enumerate(colors):
        parts.append(f'<rect x="{850 + i * 15}" y="237" width="11" height="10" rx="2" fill="{color}"/>')
    parts.append('<text x="931" y="246" fill="#93aaa9" font-family="Arial,sans-serif" font-size="10">More</text></svg>')
    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--username", default="Y4shu")
    parser.add_argument("--input", type=Path, help="Read saved calendar HTML for an offline render")
    parser.add_argument("--output", type=Path, default=Path("assets/contribution-flight.svg"))
    args = parser.parse_args()
    if args.input:
        html = args.input.read_text(encoding="utf-8")
    else:
        username = urllib.parse.quote(args.username, safe="")
        request = urllib.request.Request(
            f"https://github.com/users/{username}/contributions",
            headers={"User-Agent": "github-profile-contribution-flight", "Accept-Language": "en-US"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            html = response.read().decode("utf-8")
    calendar = CalendarParser()
    calendar.feed(html)
    days = calendar.days()
    svg = render(days, args.username)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix(".svg.tmp")
    temporary.write_text(svg, encoding="utf-8")
    temporary.replace(args.output)
    print(f"Rendered {len(days)} days and {sum(day[1] for day in days)} contributions")


if __name__ == "__main__":
    main()
