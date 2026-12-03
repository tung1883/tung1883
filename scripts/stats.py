"""Draw the profile graphs from real GitHub data. Needs a logged-in `gh`. Run: python scripts/stats.py"""
import datetime as dt
import json
import pathlib
import subprocess
from xml.sax.saxutils import escape

USER = "tung1883"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
BG, EDGE, TEXT, DIM, ACCENT, ACCENT2 = "#0d1117", "#30363d", "#e6edf3", "#8b949e", "#a78bfa", "#38bdf8"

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


def card(width, height, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'font-family="Segoe UI, Helvetica, Arial, sans-serif" role="img" aria-label="{escape(title)}">'
            f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="10" fill="{BG}" stroke="{EDGE}"/>'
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
    top = max(totals[m] for m in months) or 1
    points = [(50 + i * 750 / (len(months) - 1), 215 - totals[m] / top * 140) for i, m in enumerate(months)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    body = (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".45"/>'
            f'<stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient></defs>'
            f'<polygon points="50,215 {line} 800,215" fill="url(#g)"/>'
            f'<polyline points="{line}" fill="none" stroke="{ACCENT}" stroke-width="2.5" stroke-linejoin="round"/>')
    for (x, y), m in zip(points, months):
        body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{ACCENT2}"/>' + label(x, y - 10, totals[m], 11, TEXT)
        body += label(x, 236, dt.date.fromisoformat(m + "-01").strftime("%b"))
    return card(850, 255, "Contributions by month", body)


def main():
    data = fetch()
    weeks = data["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    OUT.mkdir(exist_ok=True)
    for name, svg in [("numbers", numbers(data, days)), ("monthly", monthly(days))]:
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
    print("days", len(days), days[0][0], days[-1][0])


if __name__ == "__main__":
    main()
