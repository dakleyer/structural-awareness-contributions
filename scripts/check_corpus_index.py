#!/usr/bin/env python3
"""Check the maintained navigation and optionally export the tracked file catalogue."""
from __future__ import annotations

import argparse
import json
import posixpath
import re
import subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
INDEX = "governance/CORPUS_INDEX.md"
PUBLICATIONS = "research/structural-awareness/publications"
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)")
AREA_HEADER = "| Area | Reader entry | Files |"


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def tracked_entries(revision: str) -> dict[str, dict[str, str]]:
    entries = {}
    for entry in git("ls-tree", "-r", "-z", "--full-tree", revision).split(b"\0"):
        if entry:
            attributes, name = entry.split(b"\t", 1)
            mode, kind, object_id = attributes.decode("ascii").split()
            path = name.decode("utf-8")
            entries[path] = {"mode": mode, "kind": kind, "object": object_id}
    return entries


def section(body: str, heading: str) -> str:
    after_heading = body.split(f"\n{heading}\n", 1)[1]
    return re.split(r"(?m)^#{1,2} ", after_heading, maxsplit=1)[0]


def repository_target(source: str, link: str) -> tuple[str, str]:
    parsed = urlsplit(link)
    path = unquote(parsed.path)
    if parsed.scheme or parsed.netloc or path.startswith("/"):
        raise ValueError(f"{source}: expected a repository-relative link: {link}")
    destination = posixpath.normpath(posixpath.join(posixpath.dirname(source), path)) if path else source
    return destination, unquote(parsed.fragment)


def heading_anchors(body: str) -> set[str]:
    anchors = set()
    counts: Counter[str] = Counter()
    # The reader entries use ordinary ATX headings or an explicit HTML anchor.
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+?)\s*$", body):
        slug = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        suffix = f"-{counts[slug]}" if counts[slug] else ""
        anchors.add(slug + suffix)
        counts[slug] += 1
    anchors.update(re.findall(r"""<(?:a|span)\b[^>]*\b(?:id|name)=["']([^"']+)""", body))
    return anchors


def check_index(entries: dict, read):
    areas = {}
    routes = []
    errors = []
    for line in section(read(INDEX), "## Corpus areas").splitlines():
        if not line.startswith("|") or line == AREA_HEADER or re.fullmatch(r"[|\s:-]+", line):
            continue
        name, reading, folder = (cell.strip() for cell in line.strip("|").split("|"))
        folder_link = LINK.fullmatch(folder)
        readers = LINK.findall(reading)
        if not folder_link or not readers or name in areas:
            raise ValueError(f"{INDEX}: incomplete or duplicate area {name!r}")
        directory, fragment = repository_target(INDEX, folder_link[1])
        if fragment:
            raise ValueError(f"{INDEX}: a folder cannot use an anchor: {folder}")
        areas[name] = directory
        routes.extend((INDEX, link) for link in readers)

    counts: Counter[str] = Counter()
    inventory = []
    for path, attributes in entries.items():
        matches = [
            name for name, directory in areas.items()
            if ("/" not in path if directory == "." else path.startswith(directory + "/"))
        ]
        if len(matches) != 1:
            errors.append(f"{path}: expected one corpus area, found {matches}")
            continue
        name = matches[0]
        counts[name] += 1
        inventory.append({"path": path, "area": name, **attributes})
    errors.extend(f"Area has no tracked files: {name}" for name in areas if not counts[name])

    homepage = read("README.md").split("<details>", 1)[0]
    homepage_links = [link for link in LINK.findall(homepage) if not urlsplit(link).netloc]
    if INDEX not in [repository_target("README.md", link)[0] for link in homepage_links]:
        errors.append("The homepage must link to the corpus index before the background section.")
    routes.extend(("README.md", link) for link in homepage_links)
    for source, link in routes:
        target, anchor = repository_target(source, link)
        if target not in entries:
            errors.append(f"{source}: missing reader entry {link}")
        elif anchor and anchor not in heading_anchors(read(target)):
            errors.append(f"{source}: missing heading {link}")
    return errors, counts, inventory


def check_editions(entries: dict, read) -> tuple[list[str], int]:
    manifest = json.loads(read(f"{PUBLICATIONS}/publication-manifest.json"))
    current = manifest["current_canonical_english_editions"]
    edition_paths = Counter(article[kind] for article in current["articles"] for kind in ("pdf", "docx"))
    receipts = Counter(item["file"] for item in current["files"])
    publication_index, _, anchor = current["index"].partition("#")
    body = read(f"{PUBLICATIONS}/{publication_index}")
    table = section(body, "## Current English editions").split("<details>", 1)[0]
    downloads = Counter(link for link in LINK.findall(table) if link.endswith((".docx", ".pdf")))
    errors = []
    if anchor not in heading_anchors(body):
        errors.append(f"Publication manifest refers to an absent edition heading: {current['index']}")
    if edition_paths != receipts or edition_paths != downloads or any(n != 1 for n in edition_paths.values()):
        errors.append("The current articles, edition receipts and public download links must match one to one.")
    expected_pairs = current["main_articles"] + bool(current["supplement"])
    if current["language"] != "en" or len(edition_paths) != 2 * expected_pairs:
        errors.append("The current English edition file count disagrees with the manifest.")
    for item in current["files"]:
        path = f"{PUBLICATIONS}/{item['file']}"
        if entries.get(path, {}).get("object") != item["git_blob"]:
            errors.append(f"Missing file or stale Git identity in edition manifest: {path}")
        if not re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) or item["bytes"] <= 0:
            errors.append(f"Invalid edition receipt: {path}")
    return errors, len(edition_paths)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, help="write the checked file catalogue as JSON")
    args = parser.parse_args(argv)
    revision = git("rev-parse", "HEAD").decode("ascii").strip()
    entries = tracked_entries(revision)

    def read(path: str) -> str:
        return git("show", f"{revision}:{path}").decode("utf-8")

    errors, counts, inventory = check_index(entries, read)
    edition_errors, edition_file_count = check_editions(entries, read)
    errors.extend(edition_errors)
    if errors:
        print("CORPUS INDEX: FAIL")
        print("\n".join(errors))
        return 1
    if args.inventory:
        args.inventory.write_text(json.dumps({"commit": revision, "files": inventory}, indent=2) + "\n", encoding="utf-8")
    print(f"CORPUS INDEX: PASS ({len(entries)} tracked files across {len(counts)} areas, "
          f"{edition_file_count} current article downloads matched by Git identity)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
