import datetime as dt
import json
import os
import subprocess
import tempfile
import urllib.request
from collections import defaultdict
from pathlib import Path

USER = os.environ["GH_USER"]
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN", "")
EXCLUDE_PREFIXES = ("node_modules/", "target/", "dist/", "build/", ".next/", "vendor/")
EXCLUDE_EXTS = (".lock", "-lock.json", ".sum", ".min.js", ".min.css", ".svg", ".png", ".jpg", ".webp")

def gh_get(url: str):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

def list_repos():
    repos, page = [], 1
    while True:
        batch = gh_get(
            f"https://api.github.com/user/repos?per_page=100&page={page}&affiliation=owner"
            if TOKEN
            else f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}"
        )
        if not batch:
            break
        repos.extend(batch)
        page += 1
    return repos

def collect_daily_loc():
    cutoff = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=371)).strftime("%Y-%m-%d")
    daily = defaultdict(lambda: [0, 0])  # [added, deleted]

    with tempfile.TemporaryDirectory() as tmp:
        for repo in list_repos():
            if repo.get("fork"):
                continue
            name = repo["name"]
            url = repo["clone_url"]
            if TOKEN and url.startswith("https://"):
                url = url.replace("https://", f"https://x-access-token:{TOKEN}@", 1)
            dest = Path(tmp) / name
            res = subprocess.run(
                ["git", "clone", "--filter=blob:none", "--no-checkout", url, str(dest)],
                capture_output=True,
            )
            if res.returncode != 0:
                continue

            log = subprocess.run(
                [
                    "git", "-C", str(dest), "log", "--all",
                    f"--since={cutoff}", "--no-merges", "--numstat",
                    "--format=COMMIT_DATE:%ad", "--date=short",
                ],
                capture_output=True, text=True,
            )
            cur_date = None
            for line in log.stdout.splitlines():
                if line.startswith("COMMIT_DATE:"):
                    cur_date = line.split(":", 1)[1].strip()
                    continue
                parts = line.split("\t")
                if len(parts) != 3 or not cur_date:
                    continue
                add_s, del_s, path = parts
                if path.startswith(EXCLUDE_PREFIXES) or path.endswith(EXCLUDE_EXTS):
                    continue
                if add_s.isdigit() and del_s.isdigit():
                    daily[cur_date][0] += int(add_s)
                    daily[cur_date][1] += int(del_s)
    return daily

def color_for_add(n: int) -> str:
    if n <= 0: return "#161b22"
    if n < 100: return "#0e4429"
    if n < 400: return "#006d32"
    if n < 1200: return "#26a641"
    return "#39d353"

def render_svg(daily: dict) -> str:
    today = dt.datetime.now(dt.timezone.utc).date()
    start = today - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)  # align to Sunday

    total_add = sum(v[0] for v in daily.values())
    total_del = sum(v[1] for v in daily.values())
    days_active = max(1, len(daily))
    avg_add = total_add // days_active

    cell, gap = 11, 3
    grid_x, grid_y = 56, 92
    rects, bars = [], []

    for col in range(53):
        x = grid_x + col * (cell + gap)
        col_add = col_del = 0
        for row in range(7):
            d = start + dt.timedelta(days=col * 7 + row)
            if d > today:
                continue
            add_n, del_n = daily.get(d.isoformat(), (0, 0))
            col_add += add_n
            col_del += del_n
            y = grid_y + row * (cell + gap)
            rects.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" '
                f'fill="{color_for_add(add_n)}"><title>{d}: +{add_n} / -{del_n}</title></rect>'
            )

        bar_x = grid_x + col * (cell + gap) + 4
        h_add = min(28, int((col_add / 2500) * 28))
        h_del = min(28, int((col_del / 2500) * 28))
        if h_add:
            bars.append(f'<rect x="{bar_x}" y="{235 - h_add}" width="3" height="{h_add}" rx="1" fill="#39d353"/>')
        if h_del:
            bars.append(f'<rect x="{bar_x}" y="237" width="3" height="{h_del}" rx="1" fill="#d97742"/>')

    width = grid_x + 53 * (cell + gap) + 24
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="295" viewBox="0 0 {width} 295" role="img" aria-label="Lines of code written per day">
  <rect x="1" y="1" width="{width-2}" height="293" rx="10" fill="#0d1117" stroke="#21262d"/>
  <text x="24" y="38" fill="#f0f6fc" font-family="system-ui, -apple-system, sans-serif" font-size="18" font-weight="700">Lines of Code Written Per Day</text>
  <text x="24" y="58" fill="#8b949e" font-family="system-ui, -apple-system, sans-serif" font-size="12">Daily LoC additions &amp; deletions · Last 12 months (auto-updated)</text>
  <text x="{width-24}" y="42" text-anchor="end" fill="#8b949e" font-family="ui-monospace, monospace" font-size="11">Total: <tspan fill="#39d353">+{total_add:,}</tspan> / <tspan fill="#d97742">-{total_del:,}</tspan> · Avg: <tspan fill="#39d353">+{avg_add:,}</tspan>/d</text>
  <text x="24" y="{grid_y + 2*14 + 8}" fill="#8b949e" font-family="system-ui, sans-serif" font-size="11">Mon</text>
  <text x="24" y="{grid_y + 4*14 + 8}" fill="#8b949e" font-family="system-ui, sans-serif" font-size="11">Wed</text>
  <text x="24" y="{grid_y + 6*14 + 8}" fill="#8b949e" font-family="system-ui, sans-serif" font-size="11">Fri</text>
  {''.join(rects)}
  <line x1="{grid_x}" y1="236" x2="{width-24}" y2="236" stroke="#21262d" stroke-width="1"/>
  {''.join(bars)}
  <text x="24" y="278" fill="#8b949e" font-family="system-ui, sans-serif" font-size="11">Lines Added (green) vs Deleted (amber/coral) · Excludes lockfiles &amp; build dirs</text>
</svg>
'''

def main():
    out = Path("assets/loc-heatmap.svg")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_svg(collect_daily_loc()), encoding="utf-8")

if __name__ == "__main__":
    main()
