#!/usr/bin/env python3
"""Embed each illustration in manifest.json after the verse it depicts.

Run from the vault root:  python3 _tools/illustrations/embed-illustrations.py "Scripture (NRSVUE)" [--dry-run]
Safe to re-run: an image already embedded in a note is skipped.
"""
import json, os, re, sys

root = sys.argv[1].rstrip("/\\")
dry = "--dry-run" in sys.argv
here = os.path.dirname(os.path.abspath(__file__))
manifest = json.load(open(os.path.join(here, "manifest.json"), encoding="utf-8"))
WIDTH = 480
BOUNDARY = re.compile(r"^(###### |### |## |> \[!|---$|\*\*\*$)", re.M)

folders = {}
for d in os.listdir(root):
    if os.path.isdir(os.path.join(root, d)):
        for f in os.listdir(os.path.join(root, d)):
            m = re.match(r"(.+)-(\d+)\.md$", f)
            if m:
                folders[m.group(1)] = d

added = skipped = 0
missing = []
for e in manifest:
    path = os.path.join(root, folders.get(e["abbr"], ""), f"{e['abbr']}-{e['chapter']:02d}.md")
    if not os.path.isfile(path):
        missing.append(e["file"]); continue
    raw = open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    if f"![[{e['file']}" in text:
        skipped += 1; continue
    head = re.search(rf"^###### v{e['verse']} *$", text, flags=re.M)
    if not head:
        missing.append(e["file"]); continue
    nxt = BOUNDARY.search(text, head.end())
    cut = nxt.start() if nxt else len(text)
    block = f"![[{e['file']}|{WIDTH}]]\n*{e['artist']}, {e['title']} ({e['year']})*\n\n"
    text = text[:cut].rstrip("\n") + "\n\n" + block + text[cut:]
    added += 1
    if not dry:
        open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print(("would add" if dry else "added"), added, "| already there", skipped, "| no matching verse", missing)
