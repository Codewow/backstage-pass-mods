#!/usr/bin/env python3
"""Validate mods.json and keep the README's mod table in sync.

  python tools/modlist.py check     validate mods.json and fail if README.md is out of date (CI runs this)
  python tools/modlist.py readme    rewrite the table in README.md from mods.json
  python tools/modlist.py online [id ...]
                                    maintainer check over the GitHub API: repo is public, has a published release
                                    with a .zip (or setup zip), and the zip's backstage-mod.json id/version match

Standard library only (Python 3.9+). Set GITHUB_TOKEN to raise the API rate limit for `online`.
"""
import io
import json
import os
import re
import sys
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODS = os.path.join(ROOT, "mods.json")
README = os.path.join(ROOT, "README.md")
BEGIN, END = "<!-- mod-table:begin -->", "<!-- mod-table:end -->"

ID_RE = re.compile(r"^[a-z0-9]+(\.[a-z0-9-]+)+$")
REPO_RE = re.compile(r"^[A-Za-z0-9-]+/[A-Za-z0-9._-]+$")
CATEGORIES = ["core", "songs", "tools", "gameplay", "visual", "modes", "other"]
CATEGORY_TITLES = {"core": "Core", "songs": "Songs", "tools": "Tools", "gameplay": "Gameplay",
                   "visual": "Visual", "modes": "Game modes", "other": "Other"}
REQUIRED = ["id", "name", "author", "category", "description", "repo", "license", "requires"]
ALLOWED = set(REQUIRED) | {"tags", "install", "status"}
# Names that would make a listing look official or point at the game's trademarks are not allowed in mod names.
BANNED_NAME_WORDS = ["official"]


def load():
    with open(MODS, encoding="utf-8") as f:
        return json.load(f)


def validate(data):
    errors = []
    if data.get("format") != 1:
        errors.append("format must be 1")
    mods = data.get("mods")
    if not isinstance(mods, list):
        return errors + ["mods must be a list"]
    ids = set()
    for i, m in enumerate(mods):
        where = f"mods[{i}] ({m.get('id', '?')})"
        for k in REQUIRED:
            if k not in m:
                errors.append(f"{where}: missing '{k}'")
        for k in m:
            if k not in ALLOWED:
                errors.append(f"{where}: unknown field '{k}'")
        mid = m.get("id", "")
        if not ID_RE.match(mid):
            errors.append(f"{where}: id must look like 'yourname.modname' (lowercase letters, digits, dots, dashes)")
        if mid in ids:
            errors.append(f"{where}: duplicate id")
        ids.add(mid)
        if m.get("category") not in CATEGORIES:
            errors.append(f"{where}: category must be one of {', '.join(CATEGORIES)}")
        if not REPO_RE.match(m.get("repo", "")):
            errors.append(f"{where}: repo must be 'owner/name' of a public GitHub repository")
        name = m.get("name", "")
        if not 3 <= len(name) <= 60:
            errors.append(f"{where}: name must be 3-60 characters")
        if any(w in name.lower() for w in BANNED_NAME_WORDS):
            errors.append(f"{where}: name must not suggest an official product")
        desc = m.get("description", "")
        if not 20 <= len(desc) <= 300:
            errors.append(f"{where}: description must be 20-300 characters")
        if not isinstance(m.get("requires", []), list):
            errors.append(f"{where}: requires must be a list of mod ids")
        if m.get("install", "mod") not in ("mod", "setup"):
            errors.append(f"{where}: install must be 'mod' or 'setup'")
        if m.get("status", "active") not in ("active", "unmaintained", "delisted"):
            errors.append(f"{where}: status must be active, unmaintained or delisted")
        tags = m.get("tags", [])
        if len(tags) > 8 or any(len(t) > 24 for t in tags):
            errors.append(f"{where}: at most 8 tags of up to 24 characters")
    for m in mods:
        for r in m.get("requires", []):
            if r not in ids:
                errors.append(f"{m.get('id')}: requires '{r}', which is not in the list")
    return errors


def table(data):
    by_id = {m["id"]: m for m in data["mods"]}
    lines = []
    for cat in CATEGORIES:
        entries = [m for m in data["mods"] if m["category"] == cat and m.get("status", "active") != "delisted"]
        if not entries:
            continue
        lines.append(f"### {CATEGORY_TITLES[cat]}")
        lines.append("")
        lines.append("| Mod | Description | Author | Needs |")
        lines.append("|---|---|---|---|")
        for m in sorted(entries, key=lambda x: x["name"].lower()):
            link = f"[{m['name']}](https://github.com/{m['repo']})"
            dl = f"[download](https://github.com/{m['repo']}/releases/latest)"
            status = " *(unmaintained)*" if m.get("status") == "unmaintained" else ""
            needs = ", ".join(by_id[r]["name"] for r in m.get("requires", []) if r in by_id) or "-"
            desc = m["description"].replace("|", "\\|")
            lines.append(f"| {link}{status}<br>{dl} | {desc} | {m['author']} | {needs} |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def readme_with_table(text, data):
    a, b = text.index(BEGIN) + len(BEGIN), text.index(END)
    return text[:a] + "\n" + table(data) + text[b:]


def gh(url):
    req = urllib.request.Request(url, headers={"User-Agent": "backstage-pass-mods-checker", "Accept": "application/vnd.github+json"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", "Bearer " + tok)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def online(data, only):
    problems = 0
    for m in data["mods"]:
        if only and m["id"] not in only:
            continue
        tag = f"{m['id']} ({m['repo']})"
        try:
            repo = json.loads(gh(f"https://api.github.com/repos/{m['repo']}"))
            if repo.get("private") or repo.get("archived"):
                print(f"FAIL {tag}: repository is private or archived"); problems += 1; continue
            rel = json.loads(gh(f"https://api.github.com/repos/{m['repo']}/releases/latest"))
        except Exception as e:
            print(f"FAIL {tag}: {e} (needs a public repo with a published, non-draft release)"); problems += 1; continue
        zips = [a for a in rel.get("assets", []) if a["name"].lower().endswith(".zip")]
        if not zips:
            print(f"FAIL {tag}: release {rel.get('tag_name')} has no .zip asset"); problems += 1; continue
        if m.get("install", "mod") == "setup":
            print(f"ok   {tag}: {rel.get('tag_name')} ({zips[0]['name']})"); continue
        z = next((a for a in zips if a["name"].lower().startswith(m["id"])), zips[0])
        try:
            with zipfile.ZipFile(io.BytesIO(gh(z["browser_download_url"]))) as zf:
                man = json.loads(zf.read("backstage-mod.json").decode("utf-8-sig"))
        except Exception as e:
            print(f"FAIL {tag}: {z['name']} has no readable backstage-mod.json at its root ({e})"); problems += 1; continue
        if man.get("id") != m["id"]:
            print(f"FAIL {tag}: zip manifest id is '{man.get('id')}'"); problems += 1; continue
        ver, rtag = str(man.get("version", "")), str(rel.get("tag_name", "")).lstrip("vV")
        note = "" if ver == rtag else f"  (warning: manifest version {ver} != tag {rel.get('tag_name')})"
        print(f"ok   {tag}: {rel.get('tag_name')} ({z['name']}){note}")
    return problems


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "check"
    data = load()
    errors = validate(data)
    if errors:
        print("mods.json has problems:")
        for e in errors:
            print("  - " + e)
        return 1
    with open(README, encoding="utf-8") as f:
        text = f.read()
    want = readme_with_table(text, data)
    if cmd == "readme":
        with open(README, "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
        print("README.md table updated")
        return 0
    if cmd == "check":
        if want != text:
            print("README.md is out of date: run `python tools/modlist.py readme` and commit the result")
            return 1
        print(f"mods.json ok ({len(data['mods'])} mods), README.md in sync")
        return 0
    if cmd == "online":
        return 1 if online(data, set(argv[2:])) else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
