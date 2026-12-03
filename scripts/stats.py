"""Draw the profile graphs from real GitHub data. Needs a logged-in `gh`. Run: python scripts/stats.py"""
import datetime as dt
import json
import pathlib
import random
import subprocess
from xml.sax.saxutils import escape

USER = "tung1883"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
BG, EDGE, TEXT, DIM, ACCENT, ACCENT2 = "#000000", "#1c1f2b", "#e6edf3", "#8b949e", "#a78bfa", "#38bdf8"

QUERY = """
{ user(login: "%s") {
  contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } }
  pullRequests(states: MERGED) { totalCount }
} }
""" % USER


def fetch():
    run = subprocess.run(["gh", "api", "graphql", "-f", "query=" + QUERY],
                         capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(run.stdout)["data"]["user"]


def space(width, height, seed, stars):
    """Plain black sky with mostly faint stars, after Umbr's "Eclipse" wallpaper. Seeded, so reruns match."""
    rng = random.Random(seed)
    out = (f'<defs><clipPath id="frame"><rect width="{width}" height="{height}" rx="10"/></clipPath></defs>'
           '<style>.t{animation:twinkle 4s ease-in-out infinite}@keyframes twinkle{50%{opacity:.1}}'
           '@media (prefers-reduced-motion:reduce){.t{animation:none}}</style>'
           f'<g clip-path="url(#frame)"><rect width="{width}" height="{height}" fill="#000"/>')
    for i in range(stars):
        faint = rng.random()
        twinkle = f' class="t" style="animation-delay:{rng.uniform(0, 4):.1f}s"' if i % 6 == 0 else ""
        out += (f'<circle cx="{rng.uniform(0, width):.1f}" cy="{rng.uniform(0, height):.1f}" '
                f'r="{1.3 if rng.random() < .15 else .75}" fill="#fff" opacity="{.18 + .76 * faint * faint:.2f}"{twinkle}/>')
    return out + "</g>"


def header():
    body = (space(850, 220, "header", 150)
            + label(425, 100, "Hi, I'm Tùng", 42, TEXT, weight=700)
            + label(425, 138, "Systems engineer", 19, "#FFE4BE", weight=600)
            + label(425, 168, "Filesystem · Devtools · Agent Harness", 15, "#c9d1d9"))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="850" height="220" viewBox="0 0 850 220" '
            'font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="Space banner">' + body + "</svg>" + chr(10))


def card(width, height, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{escape(title)}">'
            f'{space(width, height, title, width * height // 2600)}'
            f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="10" fill="none" stroke="{EDGE}"/>'
            f'<text x="24" y="34" font-size="15" font-weight="600" fill="{TEXT}">{escape(title)}</text>{body}</svg>\n')


def label(x, y, value, size=12, colour=DIM, anchor="middle", weight=400):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{colour}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>'


def numbers(data, days):
    longest = current = 0
    for _, count in days:
        current = current + 1 if count else 0
        longest = max(longest, current)
    items = [(f'{data["contributionsCollection"]["contributionCalendar"]["totalContributions"]:,}', "contributions, past year"),
             (sum(1 for _, c in days if c), "active days"),
             (longest, "longest streak (days)"),
             (data["pullRequests"]["totalCount"], "merged pull requests")]
    body = "".join(label(110 + i * 210, 82, v, 30, ACCENT if i % 2 == 0 else ACCENT2, weight=700) + label(110 + i * 210, 106, k)
                   for i, (v, k) in enumerate(items))
    return card(850, 130, "At a glance", body)


def monthly(days):
    totals = {}
    for date, count in days:
        totals[date[:7]] = totals.get(date[:7], 0) + count
    months = sorted(totals)[-12:]
    # Round the axis up to four even steps: 100, 200, 250, 500, 1000...
    peak = max(totals[m] for m in months) or 1
    step = next(s * 10 ** e for e in range(7) for s in (1, 2, 2.5, 5) if s * 10 ** e * 4 >= peak)
    top = step * 4
    left, right, base, height = 70, 810, 220, 150
    body = ""
    for i in range(5):
        y = base - i * height / 4
        body += f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" stroke="{EDGE}"/>'
        body += label(left - 10, y + 4, f"{step * i:,.0f}", 11, DIM, "end")
    body += f'<path d="M{left} {base - height} V{base} H{right}" fill="none" stroke="{DIM}"/>'
    points = [(left + 20 + i * (right - left - 40) / (len(months) - 1), base - totals[m] / top * height) for i, m in enumerate(months)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    body += f'<polyline points="{line}" fill="none" stroke="{ACCENT}" stroke-width="2.5" stroke-linejoin="round"/>'
    for (x, _), m in zip(points, months):
        body += f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{base + 4}" stroke="{DIM}"/>'
        body += label(x, base + 20, dt.date.fromisoformat(m + "-01").strftime("%b"), 11)
    return card(850, 260, "Contributions by month", body)


def main():
    data = fetch()
    weeks = data["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    OUT.mkdir(exist_ok=True)
    for name, svg in [("header", header()), ("numbers", numbers(data, days)), ("monthly", monthly(days))]:
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
    print("days", len(days), days[0][0], days[-1][0])


if __name__ == "__main__":
    main()
