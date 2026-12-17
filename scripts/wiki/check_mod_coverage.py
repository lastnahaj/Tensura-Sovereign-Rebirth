#!/usr/bin/env python3
"""Validate and optionally regenerate the TSR mod coverage page, without network access.

Edit docs/assets/data/mod-coverage.json by project ID, then pass --write.
For the full public release audit supply --beta-zip PATH to the original archive
from CurseForge file 8833476. Never add the archive to the repository.
Copyright © 2026 Infinite Gaming Servers.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets/data"
SNAPSHOT = "client-mod-inventory-2026-09-20.json"
OUT = DOCS / "mod-coverage.md"
GROUPS = {
    "Character": "Skills, equipment and progression",
    "Settlements": "Teams, colonies, quests and trade",
    "World": "Worlds, structures and travel",
    "Production": "Workshops, food and storage",
    "Building": "Building and decoration",
    "Discovery": "Recipes, controls and maps",
    "Client": "Graphics, sound and client support",
    "Operations": "Configuration and operations",
    "Connections": "Integrations and compatibility",
    "Libraries": "Libraries and shared components",
}
LABELS = ("Guide", "Context", "Field note", "Technical", "Recheck")
SOLO = {309516, 455585, 416089}
BLOCKERS = {1040076, 1140209, 1489273}
RELEASE = "https://www.curseforge.com/minecraft/modpacks/tensura-sovereign-rebirth/files/8833476"


def check(ok, message):
    if not ok:
        raise SystemExit(f"Mod coverage: {message}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_inputs():
    canonical = (ROOT / "data" / SNAPSHOT).read_bytes()
    published = (ASSETS / "current-client-modlist.json").read_bytes()
    # A checkout using core.autocrlf must have the same logical inputs.
    norm = canonical.replace(b"\r\n", b"\n")
    check(norm == published.replace(b"\r\n", b"\n"), "published inventory differs from source")
    snapshot = json.loads(norm)
    data = json.loads((ASSETS / "mod-coverage.json").read_text(encoding="utf-8"))
    check(data["schema"] == 1 and data["candidate_sha256"] == digest(norm),
          "roster changed; review the exact snapshot before changing any links")
    check((snapshot["captured_on"], snapshot["minecraft"], snapshot["loader"],
           snapshot["profile"]) == ("2026-09-20", "1.21.1", "NeoForge", "client-runtime-reference"),
          "unexpected profile")
    mods = {m["curseforge_project_id"]: m for m in snapshot["mods"]}
    rows = {x["project"]: x for x in data["projects"]}
    check(len(mods) == snapshot["mod_count"] == len(snapshot["mods"]) == 299,
          "client project count or uniqueness changed")
    check(len(rows) == len(data["projects"]) and rows.keys() == mods.keys(),
          "coverage IDs must match all projects exactly once")
    check(len({m["filename"] for m in mods.values()}) == len(mods), "duplicate artifact")
    for pid, item in mods.items():
        check(item["enabled"] is True and item["source_url"] == f"https://www.curseforge.com/projects/{pid}",
              f"source or enabled flag changed for {pid}")
    check({pid for pid, r in rows.items() if r["v2_file"] is None} == SOLO,
          "wrong candidate-only projects")
    check({pid for pid, r in rows.items() if r["status"] == "Recheck"} == BLOCKERS,
          "review exact compatibility gates")
    v2 = data["v2"]
    pairs = dict(v2["other_manifest_pairs"])
    check(v2["source"] == RELEASE and len(pairs) == len(v2["other_manifest_pairs"]) == 46
          and pairs.keys().isdisjoint(rows), "invalid manifest-only records")
    pairs.update({pid: r["v2_file"] for pid, r in rows.items() if r["v2_file"] is not None})
    check(len(pairs) == len(set(pairs.values())) == 342
          and all(type(v) is int and v > 0 for v in pairs.values()), "invalid release IDs")
    counts = Counter(v2["chapter_quest_counts"].values())
    check(counts == {8: 8, 76: 1, 39: 1} and v2["chapter_quest_counts"]["minecolonies.snbt"] == 76
          and v2["chapter_quest_counts"]["when_dungeons_arise.snbt"] == 39, "quest count drift")
    return mods, rows, v2, pairs


def check_targets(rows):
    check(set(r["topic"] for r in rows.values()) == GROUPS.keys(), "unknown or empty category")
    for pid, row in rows.items():
        status = row["status"]
        page = row["page"]
        check(status in LABELS and len(row["note"]) >= 24 and not set("|\n<>").intersection(row["note"]),
              f"incomplete field note or invalid status for {pid}")
        check(status not in ("Guide", "Context", "Recheck") or page,
              f"{pid}: missing reference")
        if not page:
            continue
        target, _, anchor = page.partition("#")
        source = (DOCS / target).resolve()
        check(DOCS in source.parents and target.endswith(".md") and source.is_file(),
              f"{pid}: missing or invalid target {target}")
        text = source.read_text(encoding="utf-8")
        if anchor:
            headings = re.findall(r"(?m)^#{1,6}\s+(.+)$", text)
            slugs = {re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") for s in headings}
            check(anchor in slugs or f'id="{anchor}"' in text or "{#" + anchor + "}" in text,
                  f"{pid}: missing anchor {page}")
        if status == "Guide":
            check(target not in {"current-modlist.md", "mod-manifest.md", "mod-guide-directory/index.md"}
                  and len(text.split()) > 70, f"{pid}: a listing is not a task guide")


def archive_check(path, rows, v2, pairs):
    # Hash the exact artifact before reading anything within it. Never extract files.
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(block)
    check(sha.hexdigest() == v2["archive_sha256"], "wrong Beta V2 archive")
    with ZipFile(path) as z:
        raw = z.read("manifest.json")
        listing = z.read("modlist.html")
        check(digest(raw) == v2["manifest_sha256"] and digest(listing) == v2["modlist_sha256"],
              "release metadata digest mismatch")
        manifest = json.loads(raw.decode("utf-8-sig"))
        files = manifest["files"]
        check(len(files) == len(pairs) and all(f["required"] is True for f in files)
              and {f["projectID"]: f["fileID"] for f in files} == pairs, "release file pairs changed")
        check(manifest["minecraft"]["version"] == "1.21.1" and
              {"id": "neoforge-21.1.248", "primary": True} in manifest["minecraft"]["modLoaders"],
              "wrong release platform")
        matches = re.findall(r'projects/(\d+)">(.*?)</a>', listing.decode("utf-8"))
        names = {int(pid): html.unescape(name.split(" (by ")[0]) for pid, name in matches}
        check(len(matches) == len(names) == 296 and names.keys() == pairs.keys() & rows.keys(),
              "release HTML and candidate intersection differ")
        for pid, r in rows.items():
            if "v2_alias" in r:
                check(names.get(pid) == r["v2_alias"], f"invalid project alias {pid}")

        # Version-specific SNBT structure. Match only direct objects in the quests
        # list, excluding images, task/reward IDs, chapter metadata and quest_links.
        chapters = {}
        seen = set()
        for name in z.namelist():
            if not re.fullmatch(r"overrides/config/ftbquests/quests/chapters/[^/]+\.snbt", name):
                continue
            text = z.read(name).decode("utf-8").replace("\r\n", "\n")
            lists = re.findall(r"(?ms)^\tquests: \[(.*?)^\t\]$", text)
            check(len(lists) == 1, f"unexpected quest list in {name}")
            records = re.findall(r"(?ms)^\t\t\{$(.*?)^\t\t\}$", lists[0])
            check(records and len(records) == lists[0].count("\n\t\t{\n")
                  == lists[0].count("\n\t\t}\n"), f"unexpected SNBT layout: {name}")
            for record in records:
                ids = re.findall(r'(?m)^\t\t\tid: "([0-9A-F]{16})"$', record)
                check(len(ids) == 1 and ids[0] not in seen, f"invalid quest ID in {name}")
                seen.add(ids[0])
            chapters[name.rsplit("/", 1)[1]] = len(records)
        check(chapters == v2["chapter_quest_counts"] and len(seen) == 179, "quest mismatch")
    print("Beta V2 verified: 342 file pairs; 296 mod-list IDs; 10 chapters; 179 unique quest records.")


def render(mods, rows, v2):
    totals = Counter(x["status"] for x in rows.values())
    text = f"""---
title: Mod coverage
description: Find a guide by mod, check the September client snapshot against Beta V2 and identify projects that still need compatibility testing.
---

# Mod coverage

Looking for a mod by its in-game name? Use **Find on page** to search all 299 entries, or [search by filename](current-modlist.md). Each project name opens its CurseForge record. The **September 20, 2026 client candidate** supplies the version field. It can differ from the filename or be missing. Use the exact filename when reporting a problem.

[Choose a guide by task](mod-guide-directory/index.md) · [Install the right pack](join.md) · [Download the comparison data](assets/data/mod-coverage.json)

## What changed between the two lists?

- **[Beta V2, September 7]({v2['source']}):** The download's `modlist.html` lists **296 projects**. All 296 match a project ID in the September 20 candidate. The other **46** of the 342 required entries in `manifest.json` are not in that HTML list. They are recorded separately, not counted as 46 more mods.
- **[September 20 candidate](assets/data/current-client-modlist.json):** All 299 records have their enabled flag set. [Bountiful](#project-309516), [Kambrik](#project-455585) and [Simple Voice Chat](#project-416089) are not in either Beta V2 list. Do not add them manually to match this page.
- **Live realm:** A shared project ID does not guarantee an identical file, active feature, working integration or server permission. Use your confirmed profile. A V2 file number identifies the export, not the candidate version.

!!! warning "Three entries need a separate compatibility check"
    [Ice and Fire](#project-1040076), [its Tensura bridge](#project-1140209) and [Unique Monsters](#project-1489273) appear in both lists. Earlier [server compatibility results](compatibility-matrix.md) do not settle what happens with the exact exported files.

## How to read the entries

**Guide** ({totals['Guide']}) links to a practical task. **Context** ({totals['Context']}) links to related policy or a broader system, not a walkthrough. **Field note** ({totals['Field note']}) gives a starting check here without claiming a full guide. **Technical** ({totals['Technical']}) is for support or shared components. **Recheck** ({totals['Recheck']}) marks the older compatibility findings above. Counts describe documentation, not test results.

"""
    for key, heading in GROUPS.items():
        n = sum(r["topic"] == key for r in rows.values())
        text += f"- [{heading}](#{key.lower()}) ({n})\n"
    for key, heading in GROUPS.items():
        text += f"\n## {heading} {{#{key.lower()}}}\n\n"
        if key == "Libraries":
            text += ("If startup fails, match the exact file to the dependency and loader named "
                     "in the first error. These components are not separate progression steps.\n\n")
        text += "| Project and candidate version | Where to start |\n| --- | --- |\n"
        for pid, m in sorted(mods.items(), key=lambda x: x[1]["name"].casefold()):
            row = rows[pid]
            if row["topic"] != key:
                continue
            name = html.escape(m["name"], quote=False)
            version = html.escape(m["version"], quote=False) if m["version"] != "NONE" else "Version not reported"
            label = f'[{row["status"]}]({row["page"]})' if row["page"] else f'**{row["status"]}**'
            v2_file = f'V2 file {row["v2_file"]}' if row["v2_file"] else "Not in V2 lists"
            alias = " · " + html.escape(row["v2_alias"], quote=False) if "v2_alias" in row else ""
            note = html.escape(row["note"], quote=False)
            if row["topic"] == "Libraries" and m["filename"] in note:
                name_parts = re.sub(r"([_.+-])", r"\1<wbr>", html.escape(m["filename"]))
                note = "Candidate file: " + name_parts
            text += (f'| <span id="project-{pid}"></span>[{name}]({m["source_url"]}){alias}<br>'
                     f'<small>{version} · {v2_file}</small> | {label}: {note} |\n')
    return text + """
## What the archive can tell you

**Names can change.** [Walkers](#project-868922) maps to Woodwalkers by project ID, not by a name match. [Quest Installer](#project-1326883) identifies the Minecolonies Questline. An unfamiliar label is not necessarily a new system.

**Keep quest counts separate.** Beta V2 includes 179 distinct quest records across ten chapter files: eight act chapters with eight each, 76 MineColonies records and 39 for When Dungeons Arise. These are entries in the download, not a count of active realm objectives or a count of rewards. See [Quests and shops](quests-and-shop.md).

**Compare like with like.** The [design freeze](mod-manifest.md) and [server administration notes](server-administration.md) serve different purposes. A missing client entry does not tell you which server-only tools are installed. A retained configuration file does not tell you that its mod loaded.

The comparison uses CurseForge project IDs. The [data file](assets/data/mod-coverage.json) includes Beta V2 file IDs, the extra manifest pairs, chapter counts and source hashes. To reproduce it, run `python scripts/wiki/check_mod_coverage.py` in the source repository. Supply `--beta-zip` followed by the path to the original Beta V2 download to verify the archive as well.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--beta-zip", type=Path, help="original CurseForge 8833476 archive")
    parser.add_argument("--write", action="store_true", help="regenerate docs/mod-coverage.md")
    args = parser.parse_args()
    mods, rows, v2, pairs = read_inputs()
    check_targets(rows)
    if args.beta_zip:
        archive_check(args.beta_zip, rows, v2, pairs)
    body = render(mods, rows, v2)
    if args.write:
        OUT.write_bytes(body.encode("utf-8"))
    check(OUT.read_text(encoding="utf-8") == body, "page is stale; regenerate with --write")
    print(f"Mod coverage OK: {len(rows)} unique projects; " +
          ", ".join(f"{k}: {v}" for k, v in sorted(Counter(r["status"] for r in rows.values()).items())))


if __name__ == "__main__":
    main()
