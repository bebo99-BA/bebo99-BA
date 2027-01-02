"""Draws assets/visuals/analytics.svg from the GitHub GraphQL API (standard library only)."""
import json, os, sys, urllib.request
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets/visuals/analytics.svg"
QUERY = """query($login:String!){ user(login:$login){
  followers{totalCount}
  repositories(first:100, ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC){
    totalCount nodes{ stargazerCount languages(first:10){edges{size node{name}}} } }
  contributionsCollection{ totalCommitContributions
    contributionCalendar{ totalContributions weeks{ contributionDays{contributionCount} } } } } }"""

def fetch(login, token):
    req = urllib.request.Request("https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        {"Authorization": f"bearer {token}"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if data.get("errors"):
        sys.exit(f"GitHub API error: {data['errors']}")
    return data["data"]["user"]

def t(x, y, s, size, fill="#E8F0EA", weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>')

def render(u):
    repos, cc = u["repositories"], u["contributionsCollection"]
    langs = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"])
             for w in cc["contributionCalendar"]["weeks"]]
    b = ""
    tiles = [(cc["contributionCalendar"]["totalContributions"], "Contributions, 1 year"),
             (cc["totalCommitContributions"], "Commits, 1 year"),
             (repos["totalCount"], "Public repositories"),
             (sum(r["stargazerCount"] for r in repos["nodes"]), "Stars earned")]
    for i, (v, label) in enumerate(tiles):
        x = 24 + i * 216
        b += (f'<rect x="{x}" y="24" width="204" height="118" rx="14" fill="#19251E" stroke="#246B4B"/>'
              + t(x + 102, 80, f"{v:,}", 40, "#48D597", 800, "middle") + t(x + 102, 118, label, 17, "#A8B9AD", 400, "middle"))
    b += t(24, 188, "Most used languages (by code size)", 22, weight=700)
    for i, (name, size) in enumerate(top):
        y, share = 214 + i * 38, size / total
        b += (t(24, y + 13, name, 18) + f'<rect x="240" y="{y}" width="540" height="14" rx="7" fill="#19251E"/>'
              f'<rect class="g" x="240" y="{y}" width="{max(14, 540 * share):.0f}" height="14" rx="7" fill="#48D597"/>'
              + t(876, y + 13, f"{share:.1%}", 18, "#A8B9AD", anchor="end"))
    b += t(24, 432, "Weekly activity, last 12 months", 22, weight=700)
    peak, step = max(weeks + [1]), 852 / max(len(weeks), 1)
    for i, n in enumerate(weeks):
        h = 4 + 100 * n / peak
        b += (f'<rect class="v" x="{24 + i * step:.1f}" y="{556 - h:.1f}" width="{step - 4:.1f}" height="{h:.1f}" rx="2" '
              f'fill="{"#48D597" if n else "#246B4B"}" style="animation-delay:{i * .02:.2f}s"/>')
    b += t(24, 586, f"{u['followers']['totalCount']:,} followers  ·  refreshed daily", 16, "#A8B9AD")
    return wrap(612, b)

def wrap(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" height="{h}" role="img" aria-label="GitHub analytics">'
            '<style>.g{transform-origin:240px 0;animation:g 1.2s ease-out both}@keyframes g{from{transform:scaleX(0)}}'
            '.v{transform-box:fill-box;transform-origin:bottom;animation:v .8s ease-out both}@keyframes v{from{transform:scaleY(0)}}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>'
            f'<rect width="900" height="{h}" rx="18" fill="#101714"/>{body}</svg>')

if __name__ == "__main__":
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    OUT.write_text(render(fetch(os.environ.get("GH_LOGIN", "bebo99-BA"), token)), encoding="utf-8")
