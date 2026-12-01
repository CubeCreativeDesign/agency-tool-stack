#!/usr/bin/env python3
"""Render tools.json into tools.csv, README.md and index.html.

tools.json is the source of truth. Edit it, then run: python3 build.py
"""
import csv
import html
import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = ["name", "category", "type", "description", "repo_url", "homepage", "install"]
CATEGORIES = [
    "AI & LLM", "Claude add-ons", "Search & scraping", "SEO & web audits",
    "Data & docs", "Media", "Dev & CLI",
]
REPO = "https://github.com/CubeCreativeDesign/agency-tool-stack"
PAGES = "https://cubecreativedesign.github.io/agency-tool-stack/"


def load():
    rows = json.loads((HERE / "tools.json").read_text())
    order = {c: i for i, c in enumerate(CATEGORIES)}
    missing = {r["category"] for r in rows} - set(order)
    if missing:
        raise SystemExit(f"unknown categories: {missing}")
    return sorted(rows, key=lambda r: (order[r["category"]], r["name"].lower()))


def write_csv(rows):
    with open(HERE / "tools.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows({k: r.get(k, "") for k in FIELDS} for r in rows)


def md_cell(text):
    return text.replace("|", "\\|")


def link_md(r):
    if r["repo_url"]:
        return f"[{r['repo_url'].removeprefix('https://github.com/')}]({r['repo_url']})"
    if r["homepage"]:
        return f"no public repo, [website]({r['homepage']})"
    return "none"


def write_readme(rows, today):
    out = [
        "# Agency Tool Stack",
        "",
        f"The {len(rows)} tools that [Cube Creative Design](https://cubecreative.design/) runs on one shared Linux server "
        "to do SEO, content, research and reporting for pest control companies and private schools. "
        "Most of it is driven through [Claude Code](https://github.com/anthropics/claude-code).",
        "",
        f"**Browse and filter the list:** {PAGES}  ",
        "**Download:** [tools.csv](tools.csv)",
        "",
        f"Last updated {today}. Each row links to the GitHub repo, or to the vendor site when there's no public repo.",
        "",
        "## How we use it",
        "",
        "- Eight of us log in to one dedicated Linux server. Each person runs their own Claude Code session there.",
        "- Claude Code drives almost everything below: blog research and drafts, Joomla site work, SEO fixes, crawls, reports and video.",
        "- We self-host search (SearXNG), page scraping (Firecrawl) and local doc search (qmd) to keep costs and data in-house.",
        "- Audio runs on open models: faster-whisper for transcripts and Kokoro for text-to-speech.",
        "- Hermes, an open-source agent in our Slack, runs scheduled jobs and posts to LinkedIn after a human says yes.",
        "- A person approves anything that goes out.",
        "",
        "## Contents",
        "",
    ]
    counts = {c: sum(r["category"] == c for r in rows) for c in CATEGORIES}
    for c in CATEGORIES:
        anchor = c.lower().replace("&", "").replace(" ", "-")
        out.append(f"- [{c}](#{anchor}) ({counts[c]})")
    for c in CATEGORIES:
        out += ["", f"## {c}", "", "| Tool | What it does | Repo | Type |", "|---|---|---|---|"]
        for r in rows:
            if r["category"] == c:
                out.append(f"| **{md_cell(r['name'])}** | {md_cell(r['description'])} | {link_md(r)} | {r['type']} |")
    out += [
        "",
        "## What's left out",
        "",
        "- Package plumbing that came along with something else (npm, pip, wheel, corepack, type stubs, X.Org macros).",
        "- Our own in-house skills, scripts and private repos.",
        "- Desktop apps and hosted SaaS connectors. This list covers command-line tools, Python libraries and Claude add-ons.",
        "",
        "## Rebuild it on your own machine",
        "",
        "```bash",
        "python3 collect.py   # reads brew, uv, npm -g, pip and Claude plugins (written for macOS; adapt the sources for Linux) -> inventory.json",
        "# curate inventory.json into tools.json (drop private items, write descriptions)",
        "python3 build.py     # tools.json -> tools.csv, README.md, index.html",
        "```",
        "",
        "`collect.py` never reads MCP server configs, because those often hold API keys.",
        "",
        "## License",
        "",
        "MIT. Each listed tool has its own license. Check its repo.",
        "",
    ]
    (HERE / "README.md").write_text("\n".join(out))


def write_html(rows, today):
    tr = []
    for r in rows:
        name = html.escape(r["name"])
        if r["repo_url"]:
            link = f'<a href="{html.escape(r["repo_url"])}">{html.escape(r["repo_url"].removeprefix("https://github.com/"))}</a>'
        elif r["homepage"]:
            link = f'<span class="muted">no public repo,</span> <a href="{html.escape(r["homepage"])}">website</a>'
        else:
            link = '<span class="muted">none</span>'
        tr.append(
            f'<tr data-cat="{html.escape(r["category"])}">'
            f'<td class="name">{name}</td><td>{html.escape(r["description"])}</td>'
            f'<td class="cat">{html.escape(r["category"])}</td><td class="type">{html.escape(r["type"])}</td>'
            f'<td class="repo">{link}</td></tr>'
        )
    chips = "".join(
        f'<button class="chip" data-cat="{html.escape(c)}">{html.escape(c)}</button>' for c in CATEGORIES
    )
    page = TEMPLATE.replace("{{ROWS}}", "\n".join(tr)).replace("{{CHIPS}}", chips)
    page = page.replace("{{COUNT}}", str(len(rows))).replace("{{DATE}}", today).replace("{{REPO}}", REPO)
    (HERE / "index.html").write_text(page)


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Agency Tool Stack</title>
<meta name="description" content="The {{COUNT}} open-source tools, Claude add-ons and connectors a marketing agency runs on one shared Linux server.">
<style>
:root {
  --bg: #fbfaf7; --surface: #ffffff; --text: #1d1c1a; --muted: #6b6860; --line: #e6e2d9;
  --accent: #b4441f; --accent-soft: #f6e6df; --chip: #f1eee7;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #161513; --surface: #1e1d1a; --text: #ece9e2; --muted: #a29e94; --line: #34322d;
    --accent: #f08a62; --accent-soft: #3a261d; --chip: #2a2824;
  }
}
:root[data-theme="dark"] {
  --bg: #161513; --surface: #1e1d1a; --text: #ece9e2; --muted: #a29e94; --line: #34322d;
  --accent: #f08a62; --accent-soft: #3a261d; --chip: #2a2824;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--text);
  font: 16px/1.5 -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, sans-serif; }
main { max-width: 1120px; margin: 0 auto; padding: 40px 16px 64px; }
h1 { font-size: clamp(1.8rem, 4vw, 2.6rem); line-height: 1.1; margin: 0 0 8px; letter-spacing: -0.02em; }
.lede { color: var(--muted); max-width: 62ch; margin: 0 0 24px; }
.lede a, footer a { color: var(--accent); }
.controls { position: sticky; top: 0; background: var(--bg); padding: 12px 0; z-index: 2;
  border-bottom: 1px solid var(--line); }
input[type=search] { width: 100%; padding: 10px 14px; font: inherit; color: var(--text);
  background: var(--surface); border: 1px solid var(--line); border-radius: 8px; }
input[type=search]:focus { outline: 2px solid var(--accent); outline-offset: 1px; }
.chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
.chip { font: inherit; font-size: 0.85rem; padding: 4px 10px; border-radius: 999px; cursor: pointer;
  border: 1px solid var(--line); background: var(--chip); color: var(--text); }
.chip[aria-pressed=true] { background: var(--accent); border-color: var(--accent); color: #fff; }
.count { color: var(--muted); font-size: 0.85rem; margin-top: 8px; }
table { width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 0.95rem; }
th { text-align: left; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--muted); padding: 10px 8px; border-bottom: 1px solid var(--line); cursor: pointer; user-select: none; }
th[aria-sort=ascending]::after { content: " \\2191"; }
th[aria-sort=descending]::after { content: " \\2193"; }
td { padding: 10px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
td.name { font-weight: 600; white-space: nowrap; }
td.cat, td.type { color: var(--muted); font-size: 0.85rem; white-space: nowrap; }
td.repo a { color: var(--accent); text-decoration: none; overflow-wrap: anywhere; }
td.repo a:hover { text-decoration: underline; }
.muted { color: var(--muted); }
footer { margin-top: 32px; color: var(--muted); font-size: 0.85rem; }
@media (max-width: 720px) {
  thead { display: none; }
  table, tbody, tr, td { display: block; width: 100%; }
  tr { padding: 12px 0; border-bottom: 1px solid var(--line); }
  td { border: 0; padding: 2px 0; }
  td.name { font-size: 1.05rem; }
  td.cat::after { content: "\\00a0\\00b7\\00a0"; }
  td.cat, td.type { display: inline; }
  td.repo { margin-top: 4px; }
}
</style>
</head>
<body>
<main>
  <h1>Agency Tool Stack</h1>
  <p class="lede">The {{COUNT}} tools <a href="https://cubecreative.design/">Cube Creative Design</a> runs on one shared Linux server
  for SEO, content, research and reporting. Most of it runs through
  <a href="https://github.com/anthropics/claude-code">Claude Code</a>. Every row links to its repo.</p>
  <div class="controls">
    <input type="search" id="q" placeholder="Search tools, e.g. scrape, pdf, mcp" aria-label="Search tools">
    <div class="chips" role="group" aria-label="Filter by category">
      <button class="chip" data-cat="" aria-pressed="true">All</button>{{CHIPS}}
    </div>
    <div class="count" id="count" aria-live="polite"></div>
  </div>
  <table>
    <thead><tr><th data-col="0">Tool</th><th data-col="1">What it does</th><th data-col="2">Category</th>
      <th data-col="3">Type</th><th data-col="4">Repo</th></tr></thead>
    <tbody id="rows">
{{ROWS}}
    </tbody>
  </table>
  <footer>Updated {{DATE}}. Source, CSV and the script that builds this page:
    <a href="{{REPO}}">{{REPO}}</a>. MIT licensed.</footer>
</main>
<script>
(function () {
  var q = document.getElementById('q'), body = document.getElementById('rows'),
      rows = Array.prototype.slice.call(body.rows), chips = document.querySelectorAll('.chip'),
      count = document.getElementById('count'), cat = '';
  function apply() {
    var term = q.value.trim().toLowerCase(), shown = 0;
    rows.forEach(function (r) {
      var ok = (!cat || r.dataset.cat === cat) && (!term || r.textContent.toLowerCase().indexOf(term) !== -1);
      r.hidden = !ok; if (ok) shown++;
    });
    count.textContent = shown + ' of ' + rows.length + ' tools';
  }
  q.addEventListener('input', apply);
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      cat = c.dataset.cat;
      chips.forEach(function (x) { x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
      apply();
    });
  });
  document.querySelectorAll('th').forEach(function (th) {
    th.addEventListener('click', function () {
      var col = +th.dataset.col, dir = th.getAttribute('aria-sort') === 'ascending' ? -1 : 1;
      document.querySelectorAll('th').forEach(function (x) { x.removeAttribute('aria-sort'); });
      th.setAttribute('aria-sort', dir === 1 ? 'ascending' : 'descending');
      rows.sort(function (a, b) {
        return dir * a.cells[col].textContent.localeCompare(b.cells[col].textContent);
      }).forEach(function (r) { body.appendChild(r); });
    });
  });
  apply();
})();
</script>
</body>
</html>
"""


def main():
    rows = load()
    today = date.today().isoformat()
    write_csv(rows)
    write_readme(rows, today)
    write_html(rows, today)
    print(f"{len(rows)} rows -> tools.csv, README.md, index.html")


if __name__ == "__main__":
    main()
