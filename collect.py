#!/usr/bin/env python3
"""Collect the installed tool inventory from this Mac.

Reads Homebrew leaves, uv tools, global npm packages, top-level Python
packages and installed Claude Code plugins. Writes inventory.json with the
package metadata (description, homepage, repo) for each one.

The output is raw. tools.json is the curated, public list that build.py
renders. Rerun this script to see what changed, then update tools.json.

Usage: python3 collect.py [--catalog DIR]
"""
import argparse
import json
import re
import subprocess
import os
import sys
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
os.environ.setdefault("HOMEBREW_NO_AUTO_UPDATE", "1")
GITHUB_RE = re.compile(r"https?://github\.com/[\w.-]+/[\w.-]+")


def run(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=300).stdout
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"skip {cmd[0]}: {exc}", file=sys.stderr)
        return ""


def github_url(*candidates):
    for text in candidates:
        if not text:
            continue
        m = GITHUB_RE.search(str(text))
        if m:
            return m.group(0).removesuffix(".git").rstrip("/")
    return ""


def brew():
    leaves = run(["brew", "leaves"]).split()
    info = json.loads(run(["brew", "info", "--json=v2", "--installed"]) or "{}")
    by_name = {f["full_name"]: f for f in info.get("formulae", [])}
    rows = []
    for name in leaves:
        f = by_name.get(name, {})
        stable = (f.get("urls") or {}).get("stable", {}).get("url", "")
        rows.append({
            "source": "brew", "name": name.split("/")[-1], "package": name,
            "description": f.get("desc", ""), "homepage": f.get("homepage", ""),
            "repo": github_url(f.get("homepage"), stable, (f.get("urls") or {}).get("head", {}).get("url")),
            "install": f"brew install {name}",
        })
    return rows


def uv_tools():
    rows = []
    for line in run(["uv", "tool", "list"]).splitlines():
        if line and not line.startswith("-"):
            pkg = line.split()[0]
            rows.append({"source": "uv", "name": pkg, "package": pkg, "install": f"uv tool install {pkg}",
                         **pypi_meta(pkg)})
    return rows


def pypi_meta(pkg):
    out = run(["curl", "-s", f"https://pypi.org/pypi/{pkg}/json"])
    try:
        info = json.loads(out)["info"]
    except (ValueError, KeyError):
        return {"description": "", "homepage": "", "repo": ""}
    urls = info.get("project_urls") or {}
    return {"description": info.get("summary") or "", "homepage": info.get("home_page") or "",
            "repo": github_url(*urls.values(), info.get("home_page"))}


def npm():
    data = json.loads(run(["npm", "ls", "-g", "--depth=0", "--json"]) or "{}")
    rows = []
    for pkg in data.get("dependencies", {}):
        view = json.loads(run(["npm", "view", pkg, "description", "homepage", "repository.url", "--json"]) or "{}")
        rows.append({
            "source": "npm", "name": pkg, "package": pkg,
            "description": view.get("description", ""), "homepage": view.get("homepage", ""),
            "repo": github_url(view.get("repository.url"), view.get("homepage")),
            "install": f"npm install -g {pkg}",
        })
    return rows


def pip():
    pkgs = json.loads(run([sys.executable, "-m", "pip", "list", "--not-required", "--format=json"]) or "[]")
    rows = []
    for p in pkgs:
        try:
            md = metadata.metadata(p["name"])
        except metadata.PackageNotFoundError:
            md = {}
        urls = [u.split(",", 1)[-1] for u in (md.get_all("Project-URL") or [])] if md else []
        rows.append({
            "source": "pip", "name": p["name"], "package": p["name"],
            "description": md.get("Summary", "") if md else "", "homepage": md.get("Home-page", "") if md else "",
            "repo": github_url(*urls, md.get("Home-page") if md else ""),
            "install": f"python3 -m pip install {p['name']}",
        })
    return rows


def plugins():
    base = Path.home() / ".claude" / "plugins"
    try:
        installed = json.loads((base / "installed_plugins.json").read_text())
        markets = json.loads((base / "known_marketplaces.json").read_text())
    except (OSError, ValueError):
        return []
    rows = []
    for key in installed.get("plugins", installed):
        name, _, market = key.partition("@")
        repo = (markets.get(market, {}).get("source") or {}).get("repo", "")
        rows.append({
            "source": "claude-plugin", "name": name, "package": key, "description": "", "homepage": "",
            "repo": f"https://github.com/{repo}" if repo else "",
            "install": f"/plugin install {key}",
        })
    return rows


def catalog_index(cat_dir):
    """Map (ecosystem, package) -> catalog entry from tool-catalog YAML."""
    try:
        import yaml
    except ImportError:
        return {}
    idx = {}
    for f in sorted(Path(cat_dir).glob("*.yaml")):
        for tool in yaml.safe_load(f.read_text()) or []:
            for eco, pkg in (tool.get("packages") or {}).items():
                if pkg:
                    idx[(eco, str(pkg).lower())] = tool
    return idx


ECO = {"brew": "brew", "pip": "pypi", "uv": "pypi", "npm": "npm"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", default=str(HERE.parent / "tool-catalog" / "catalog"))
    args = ap.parse_args()

    rows = brew() + uv_tools() + npm() + pip() + plugins()
    idx = catalog_index(args.catalog)
    for r in rows:
        hit = idx.get((ECO.get(r["source"], ""), r["package"].lower()))
        if hit:
            r["catalog_summary"] = hit.get("summary", "")
            r["repo"] = r["repo"] or github_url(hit.get("repo"))
    (HERE / "inventory.json").write_text(json.dumps(rows, indent=2) + "\n")
    print(f"{len(rows)} rows -> inventory.json")


if __name__ == "__main__":
    main()
