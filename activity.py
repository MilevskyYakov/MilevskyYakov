"""Neon activity card: the same contribution calendar GitHub shows on the profile.

Run: GITHUB_TOKEN=... python3 activity.py   (falls back to `gh auth token` locally)
Writes assets/activity.svg. Exits non-zero on any API problem so CI never commits a broken card.
"""
import json
import os
import subprocess
import sys
import urllib.request
from datetime import date, timedelta
from xml.sax.saxutils import escape

from build import C, CHAR, frame, write

LOGIN = "MilevskyYakov"
QUERY = """query($login:String!){user(login:$login){contributionsCollection{
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def token() -> str:
    t = os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError) as e:
        sys.exit(f"No GITHUB_TOKEN and `gh auth token` failed: {e}")


def fetch() -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token()}", "Content-Type": "application/json", "User-Agent": "profile-activity"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        sys.exit(f"GraphQL error: {payload.get('errors')}")
    return payload["data"]["user"]


def streaks(days: list[tuple[date, int]], today: date) -> tuple[int, int]:
    longest = run = 0
    for _, n in days:
        run = run + 1 if n else 0
        longest = max(longest, run)
    current, past = 0, [d for d in days if d[0] <= today]
    if past and past[-1][1] == 0:  # today may still be empty
        past = past[:-1]
    for _, n in reversed(past):
        if not n:
            break
        current += 1
    return current, longest


def level(n: int, peaks: list[int]) -> int:
    if n == 0:
        return 0
    return 1 + sum(n > p for p in peaks)


def tile_row(tiles: list[tuple[str, str, str]], w: int) -> list[str]:
    out, tw = [], (w - 60 - (len(tiles) - 1) * 12) / len(tiles)
    for i, (label, val, col) in enumerate(tiles):
        x = 30 + i * (tw + 12)
        out.append(
            f'<rect x="{x:.0f}" y="26" width="{tw:.0f}" height="78" rx="8" fill="{col}" fill-opacity=".06" stroke="{col}" stroke-opacity=".7" filter="url(#soft)"/>'
            f'<text x="{x+tw/2:.0f}" y="70" font-size="28" font-weight="800" text-anchor="middle" fill="{col}" filter="url(#glow)">{escape(val)}</text>'
            f'<text x="{x+tw/2:.0f}" y="92" font-size="10.5" text-anchor="middle" fill="{C["mut"]}">{label}</text>'
        )
    return out


def render(user: dict, today: date) -> str:
    """Same calendar GitHub shows on the profile: last year, weeks Sun..Sat."""
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [[(date.fromisoformat(d["date"]), d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]]
    days = [d for wk in weeks for d in wk if d[0] <= today]
    cur, longest = streaks(days, today)
    active = sum(1 for _, n in days if n)
    best = max((n for _, n in days), default=0)
    w = 900
    out = tile_row([
        ("CONTRIBUTIONS", f"{cal['totalContributions']:,}", C["y"]),
        ("ACTIVE DAYS", str(active), C["c"]),
        ("BEST DAY", str(best), C["r"]),
        ("CURRENT STREAK", f"{cur}d", C["y"]),
        ("LONGEST STREAK", f"{longest}d", C["c"]),
    ], w)

    gap, x0, y0 = 3, 70, 150
    cell = int((w - x0 - 30) / len(weeks)) - gap
    counts = sorted(n for _, n in days if n)
    peaks = [counts[int(len(counts) * q)] for q in (0.25, 0.5, 0.75)] if counts else [0, 0, 0]
    palette = ["#221d0b", C["y"] + "55", C["y"] + "aa", C["y"], C["c"]]
    month_seen = set()
    for wi, wk in enumerate(weeks):
        x = x0 + wi * (cell + gap)
        for d, n in wk:
            if d > today:
                continue
            di = (d.weekday() + 1) % 7  # Sunday first, like GitHub
            lv = level(n, peaks)
            y = y0 + di * (cell + gap)
            glow = ' filter="url(#soft)"' if lv >= 3 else ""
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{palette[lv]}"{glow}/>')
        first = wk[0][0]
        if first.day <= 7 and (first.year, first.month) not in month_seen and wi < len(weeks) - 2:
            month_seen.add((first.year, first.month))
            out.append(f'<text x="{x}" y="{y0-10}" font-size="11" fill="{C["mut"]}">{first.strftime("%b").upper()}</text>')
    for di, lbl in ((1, "MON"), (3, "WED"), (5, "FRI")):
        out.append(f'<text x="30" y="{y0 + di*(cell+gap) + cell*0.85:.0f}" font-size="10" fill="{C["mut"]}">{lbl}</text>')
    h = y0 + 7 * (cell + gap) + 40
    legend_x = w - 30 - 5 * 16 - 34
    out.append(f'<text x="{legend_x-44}" y="{h-18}" font-size="10" fill="{C["mut"]}">less</text>')
    for i, col in enumerate(palette):
        out.append(f'<rect x="{legend_x + i*16}" y="{h-28}" width="12" height="12" rx="2" fill="{col}"/>')
    out.append(f'<text x="{legend_x + 5*16 + 4}" y="{h-18}" font-size="10" fill="{C["mut"]}">more</text>')
    out.append(f'<text x="30" y="{h-18}" font-size="10" fill="{C["mut"]}">// last 12 months · public + private · updated {today.isoformat()}</text>')
    return frame(w, int(h), "".join(out))


def main() -> None:
    user = fetch()
    write("activity.svg", render(user, date.today()))
    print("activity.svg written")


if __name__ == "__main__":
    main()
