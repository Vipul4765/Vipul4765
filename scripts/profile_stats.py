"""Build the profile's SVG cards from public GitHub activity (Python 3.10+)."""
import json
import os
import re
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

USER = "Vipul4765"
API = "https://api.github.com"
TODAY = datetime.now(timezone.utc).date()
IST = timezone(timedelta(hours=5, minutes=30))
OUT = Path(__file__).resolve().parents[1] / "assets" / "stats"
INK, MUTED, GRID = "#faf5e9", "#b4c3d3", "#304055"
AQUA, BLUE, VIOLET, PEACH = "#68ded0", "#82b9ff", "#bc9aff", "#ffac82"
ACCENTS = (AQUA, BLUE, VIOLET, PEACH)
LANGUAGE_COLORS = {
    "Python": "#ffdb78", "C": "#85acff", "Roff": "#e8a1ca", "Makefile": "#96db9c",
    "HTML": PEACH, "Unclassified": "#b0bfd0", "JavaScript": "#f7cb70", "TypeScript": AQUA,
}


def read(url):
    headers = {"User-Agent": "Vipul4765-profile-stats"}
    if url.startswith(API + "/") and os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=40) as response:
        return response.read()


def api(path, **params):
    return json.loads(read(f"{API}{path}?{urlencode(params)}"))


def pages(path, **params):
    page = 1
    while True:
        items = api(path, page=page, per_page=100, **params)
        yield from items
        if len(items) < 100:
            return
        page += 1


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.days = {}
        self.selected = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.cells[attrs["id"]] = date.fromisoformat(attrs["data-date"])
        if tag == "tool-tip":
            self.selected = self.cells.get(attrs.get("for"))

    def handle_data(self, data):
        if self.selected:
            match = re.match(r"(No|[\d,]+) contributions? on ", data.strip())
            if match:
                value = match[1].replace(",", "")
                self.days[self.selected] = 0 if value == "No" else int(value)

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.selected = None


def calendar_history(created):
    history = {}
    for year in range(created.year, TODAY.year + 1):
        first = max(created, date(year, 1, 1))
        last = min(TODAY, date(year, 12, 31))
        params = urlencode({"from": first, "to": last})
        parser = Calendar()
        parser.feed(read(f"https://github.com/users/{USER}/contributions?{params}").decode())
        days = {d: n for d, n in parser.days.items() if first <= d <= last}
        if len(days) != (last - first).days + 1:
            raise ValueError(f"Incomplete contribution calendar for {year}")
        history.update(days)
    return history


def streaks(history):
    run = longest = 0
    for day in sorted(history):
        if day == TODAY and not history[day]:
            break  # Today is still available to extend yesterday's streak.
        run = run + 1 if history[day] else 0
        longest = max(longest, run)
    return run, longest


def label(x, y, value, size=16, color=INK, bold=False, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="system-ui, sans-serif" '
            f'font-size="{size}" font-weight="{650 if bold else 400}" '
            f'text-anchor="{anchor}" fill="{color}">{escape(str(value))}</text>')


def rect(x, y, width, height, fill, radius=0):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{fill}"/>'


def card(filename, title, subtitle, body, wide=False, height=220, accent=AQUA):
    width = 792 if wide else 390
    OUT.mkdir(parents=True, exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>'
           + '<defs><linearGradient id="bg" x2="1" y2="1" gradientUnits="objectBoundingBox">'
           + '<stop stop-color="#192a3d"/><stop offset="1" stop-color="#101922"/></linearGradient></defs>'
           + rect(0, 0, width, height, "url(#bg)", 12)
           + rect(22, 9, 36, 3, accent, 1.5)
           + label(22, 37, title, 24, bold=True)
           + label(22, 62, subtitle, 14, MUTED) + body + '</svg>\n')
    (OUT / (filename + ".svg")).write_text(svg, encoding="utf-8")


def metrics(filename, title, subtitle, values):
    body = ""
    for i, (name, value) in enumerate(values):
        x, y = 22 + (i % 2) * 178, 74 + (i // 2) * 67
        body += rect(x, y, 168, 60, "#223247", 7)
        body += label(x + 10, y + 28, f"{value:,}", 24, ACCENTS[i], True)
        body += label(x + 10, y + 49, name, 13, INK)
    card(filename, title, subtitle, body, accent=VIOLET if filename == "streaks" else BLUE)


def ranking(filename, title, subtitle, counts, percent=False):
    total = sum(counts.values())
    body = ""
    for i, (name, count) in enumerate(sorted(counts.items(), key=lambda p: (-p[1], p[0]))[:4]):
        y = 92 + 33 * i
        number = f"{100 * count / total:.1f}%" if percent else f"{count:,}"
        color = LANGUAGE_COLORS.get(name, AQUA)
        body += label(22, y, name) + label(368, y, number, 16, color, True, "end")
        body += rect(22, y + 7, 346, 4, GRID, 2)
        body += rect(22, y + 7, round(346 * count / (total if percent else max(counts.values())), 2), 4, color, 2)
    card(filename, title, subtitle, body or label(22, 112, "No public activity in this period.", color=MUTED))


def monthly(history):
    months = Counter()
    for offset in reversed(range(12)):
        index = TODAY.year * 12 + TODAY.month - 1 - offset
        months[date(index // 12, index % 12 + 1, 1)] = 0
    for day, count in history.items():
        month = day.replace(day=1)
        if month in months:
            months[month] += count
    body = ""
    for i, (month, count) in enumerate(months.items()):
        x = 26 + i * 62
        h = round(87 * count / max(1, max(months.values())))
        color = ACCENTS[(month.month - 1) // 3]
        body += rect(x, 180 - h, 40, max(1, h), color, 3)
        body += label(x + 20, 173 - h, f"{count:,}", 14, INK, True, "middle")
        body += label(x + 20, 204, month.strftime("%b"), 14, MUTED, anchor="middle")
    card("monthly", "Contributions by month", f"GitHub contribution calendar  ·  through {TODAY:%d %b %Y}", body, True)


def main():
    profile = api(f"/users/{USER}")
    history = calendar_history(date.fromisoformat(profile["created_at"][:10]))
    repos = [r for r in pages(f"/users/{USER}/repos", type="owner") if not r["private"] and not r["fork"]]
    languages, repo_counts, commit_counts, hours = (Counter() for _ in range(4))
    start = TODAY - timedelta(days=364)
    for repo in repos:
        path = f"/repos/{USER}/{quote(repo['name'], safe='')}"
        primary = repo["language"] or "Unclassified"
        repo_counts[primary] += 1
        languages.update(api(path + "/languages"))
        if repo["size"] == 0 or repo["pushed_at"][:10] < start.isoformat():
            continue
        for item in pages(path + "/commits", author=USER, since=f"{start}T00:00:00Z"):
            stamp = datetime.fromisoformat(item["commit"]["author"]["date"].replace("Z", "+00:00"))
            if start <= stamp.astimezone(timezone.utc).date() <= TODAY:
                commit_counts[primary] += 1
                hours[stamp.astimezone(IST).hour // 6] += 1

    def authored(kind):
        return api("/search/issues", q=f"author:{USER} is:{kind} is:public", per_page=1)["total_count"]

    metrics("overview", "Public GitHub work", "Current totals", [
        ("Original public repos", len(repos)),
        ("Repository stars", sum(r["stargazers_count"] for r in repos)),
        ("Pull requests opened", authored("pr")), ("Issues opened", authored("issue"))])
    current, longest = streaks(history)
    metrics("streaks", "Contribution streaks", "GitHub contribution calendar", [
        ("Current streak · days", current), ("Best streak · days", longest),
        ("Active days · 365d", sum(n > 0 for d, n in history.items() if d >= start)),
        ("Lifetime contributions", sum(history.values()))])
    monthly(history)
    ranking("languages", "Code by language", "Share of bytes in original public repositories", languages, True)
    ranking("repositories", "Repos by language", "Original public repos by primary language", repo_counts)
    ranking("commits", "Commits by language", "Last 365 days · by repo’s primary language", commit_counts)
    slots = ["00–06", "06–12", "12–18", "18–24"]
    metrics("hours", "Commit times", "Last 365 days · six-hour windows in India", [(s + " IST", hours[i]) for i, s in enumerate(slots)])
    weekdays = Counter()
    for day, count in history.items():
        if day >= start:
            weekdays[day.weekday()] += count
    body = ""
    for i, name in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        x = 32 + i * 107
        n = weekdays[i]
        h = round(87 * n / max(1, max(weekdays.values(), default=0)))
        color = PEACH if n == max(weekdays.values(), default=0) else VIOLET
        body += rect(x + 36, 180 - h, 4, max(1, h), color, 2)
        body += f'<circle cx="{x + 38}" cy="{180 - h}" r="5" fill="{color}"/>'
        body += label(x + 38, 167 - h, f"{n:,}", 15, INK, True, "middle")
        body += label(x + 38, 204, name, 15, MUTED, anchor="middle")
    card("weekdays", "Activity by weekday", "Contributions over the last 365 days", body, True, accent=VIOLET)


if __name__ == "__main__":
    main()
