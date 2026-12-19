#!/usr/bin/env python3
"""Fetch LeetCode stats and draw assets/leetcode-stats.svg (streaks + 52-week calendar)."""
import json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone, date

USER = os.environ.get("LEETCODE_USER", "harshal-269")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "leetcode-stats.svg")
URL = "https://leetcode.com/graphql"

BG, CARD, BR = "#0d1117", "#161b22", "#30363d"
OR, CY, PU, GR = "#FFA116", "#38bdf8", "#a78bfa", "#4ade80"
TX, MU = "#e6edf3", "#8b949e"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono','Courier New',monospace"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"


def gql(query, variables):
    req = urllib.request.Request(
        URL,
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Content-Type": "application/json", "Referer": "https://leetcode.com",
                 "User-Agent": "Mozilla/5.0 (compatible; dsa-readme-stats)"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["data"]


CAL_Q = """query($u:String!,$y:Int){matchedUser(username:$u){userCalendar(year:$y){activeYears submissionCalendar}}}"""
SOLVED_Q = """query($u:String!){matchedUser(username:$u){submitStats:submitStatsGlobal{acSubmissionNum{difficulty count}}}}"""


def fetch():
    this_year = datetime.now(timezone.utc).year
    first = gql(CAL_Q, {"u": USER, "y": this_year})["matchedUser"]
    if first is None:
        sys.exit(f"LeetCode user '{USER}' not found")
    years = set(first["userCalendar"]["activeYears"] or []) | {this_year}
    days = {}
    for y in sorted(years):
        cal = first if y == this_year else gql(CAL_Q, {"u": USER, "y": y})["matchedUser"]
        raw = json.loads(cal["userCalendar"]["submissionCalendar"] or "{}")
        for ts, n in raw.items():
            d = datetime.fromtimestamp(int(ts), timezone.utc).date()
            days[d] = days.get(d, 0) + int(n)
    solved = {"All": 0, "Easy": 0, "Medium": 0, "Hard": 0}
    for row in gql(SOLVED_Q, {"u": USER})["matchedUser"]["submitStats"]["acSubmissionNum"]:
        solved[row["difficulty"]] = row["count"]
    return days, solved


def streaks(days, today):
    active = sorted(d for d, n in days.items() if n > 0)
    longest = run = 0
    prev = None
    for d in active:
        run = run + 1 if prev and (d - prev).days == 1 else 1
        longest = max(longest, run)
        prev = d
    cur, d = 0, today
    if days.get(d, 0) == 0:  # today not done yet: streak is still alive from yesterday
        d -= timedelta(days=1)
    while days.get(d, 0) > 0:
        cur += 1
        d -= timedelta(days=1)
    return cur, longest, len(active)


def shade(n):
    if n <= 0: return "#21262d"
    if n == 1: return "#5c3b00"
    if n <= 3: return "#9a6200"
    if n <= 6: return "#e08e00"
    return OR


def tile(x, y, w, h, color, label, value, sub=""):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{CARD}" stroke="{color}" stroke-opacity="0.55"/>'
    s += f'<rect x="{x+24}" y="{y}" width="60" height="4" rx="2" fill="{color}"/>'
    s += f'<text x="{x+24}" y="{y+38}" font-family="{MONO}" font-size="13" fill="{MU}" letter-spacing="3">{label}</text>'
    s += f'<text x="{x+24}" y="{y+84}" font-family="{SANS}" font-size="44" font-weight="800" fill="{TX}">{value}</text>'
    if sub:
        s += f'<text x="{x+24}" y="{y+108}" font-family="{SANS}" font-size="14" fill="{MU}">{sub}</text>'
    return s


def render(days, solved, today, placeholder=False):
    cur, longest, active = streaks(days, today)
    W, H = 1200, 420
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    s += f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{BG}" stroke="{BR}"/>'
    tw, gap, x0 = 270, 16, 30
    s += tile(x0, 24, tw, 130, OR, "CURRENT STREAK", f"{cur}", "days in a row")
    s += tile(x0 + (tw + gap), 24, tw, 130, CY, "LONGEST STREAK", f"{longest}", "days in a row")
    s += tile(x0 + 2 * (tw + gap), 24, tw, 130, PU, "ACTIVE DAYS", f"{active}", "days with a submission")
    bx = x0 + 3 * (tw + gap)
    s += tile(bx, 24, tw, 130, GR, "PROBLEMS SOLVED", f"{solved['All']}")
    s += (f'<text x="{bx+24}" y="{24+108}" font-family="{SANS}" font-size="14" font-weight="700">'
          f'<tspan fill="#00B8A3">{solved["Easy"]} Easy</tspan><tspan fill="{MU}">  ·  </tspan>'
          f'<tspan fill="#FFB800">{solved["Medium"]} Med</tspan><tspan fill="{MU}">  ·  </tspan>'
          f'<tspan fill="#FF375F">{solved["Hard"]} Hard</tspan></text>')

    # calendar: 53 week columns ending this week, Sunday-first
    start = today - timedelta(days=(today.weekday() + 1) % 7) - timedelta(weeks=52)
    gx, gy, pitch, cell = 78, 218, 20, 16
    s += f'<text x="30" y="190" font-family="{SANS}" font-size="16" font-weight="700" fill="{TX}">Submission calendar · last 52 weeks</text>'
    for i, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        s += f'<text x="30" y="{gy + i*pitch + 12}" font-family="{SANS}" font-size="12" fill="{MU}">{lab}</text>'
    last_month = None
    for w in range(53):
        for d in range(7):
            day = start + timedelta(weeks=w, days=d)
            if day > today: continue
            n = days.get(day, 0)
            s += f'<rect x="{gx + w*pitch}" y="{gy + d*pitch}" width="{cell}" height="{cell}" rx="3" fill="{shade(n)}"/>'
        m = (start + timedelta(weeks=w)).strftime("%b")
        if m != last_month and w < 51:
            s += f'<text x="{gx + w*pitch}" y="{gy - 8}" font-family="{SANS}" font-size="12" fill="{MU}">{m}</text>'
            last_month = m
    ly = gy + 7 * pitch + 22
    s += f'<text x="{W-290}" y="{ly+11}" font-family="{SANS}" font-size="12" fill="{MU}">Less</text>'
    for i, n in enumerate((0, 1, 3, 5, 7)):
        s += f'<rect x="{W-252 + i*20}" y="{ly}" width="14" height="14" rx="3" fill="{shade(n)}"/>'
    s += f'<text x="{W-146}" y="{ly+11}" font-family="{SANS}" font-size="12" fill="{MU}">More</text>'
    stamp = "Waiting for first update" if placeholder else f"Updated {today.isoformat()} (UTC)"
    s += f'<text x="30" y="{ly+11}" font-family="{MONO}" font-size="12" fill="{MU}">{stamp}  ·  leetcode.com/u/{USER}</text>'
    return s + "</svg>"


def main():
    today = datetime.now(timezone.utc).date()
    if "--placeholder" in sys.argv:
        svg = render({}, {"All": 0, "Easy": 0, "Medium": 0, "Hard": 0}, today, placeholder=True)
    elif "--demo" in sys.argv:
        import random; random.seed(3)
        days = {today - timedelta(days=i): random.choice([0, 0, 1, 2, 4, 8]) for i in range(400)}
        for i in range(9): days[today - timedelta(days=i)] = 2
        svg = render(days, {"All": 120, "Easy": 40, "Medium": 70, "Hard": 10}, today)
    else:
        days, solved = fetch()
        svg = render(days, solved, today)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(svg)
    print("wrote", os.path.normpath(OUT))


if __name__ == "__main__":
    main()
