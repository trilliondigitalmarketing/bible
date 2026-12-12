#!/usr/bin/env python3
"""Embed each illustration in manifest.json after the verse it depicts.

Run from the vault root:  python3 _tools/illustrations/embed-illustrations.py "Scripture (NRSVUE)" [--dry-run]

Every image is embedded at its own verse with the caption
    *Artist, Title (year) · Luke 2:17*
and again at each verse listed under "parallels" (the same event told in
another book), where the caption says which passage the picture belongs to:
    *Artist, Title (year) · based on Luke 2:17 (parallel account)*

Safe to re-run: an image already embedded in a note is left in place and only
its caption is brought up to date.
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

# what to embed where: note path -> list of (verse, file, caption)
jobs = {}
for e in manifest:
    base = f"{e['artist']}, {e['title']} ({e['year']})"
    ref = f"{e['book']} {e['chapter']}:{e['verse']}"
    places = [(e["abbr"], e["chapter"], e["verse"], f"*{base} · {ref}*")]
    for p in e.get("parallels", []):
        places.append((p["abbr"], p["chapter"], p["verse"], f"*{base} · based on {ref} (parallel account)*"))
    for abbr, chapter, verse, caption in places:
        path = os.path.join(root, folders.get(abbr, ""), f"{abbr}-{chapter:02d}.md")
        jobs.setdefault(path, []).append((verse, e["file"], caption))

added = recaptioned = unchanged = 0
missing = []
for path, items in jobs.items():
    if not os.path.isfile(path):
        missing += [f for _, f, _ in items]; continue
    raw = open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    before = text
    for verse, file, caption in items:
        embed = f"![[{file}|{WIDTH}]]"
        at = text.find(embed)
        if at != -1:
            start = at + len(embed) + 1
            end = text.find("\n", start)
            end = len(text) if end == -1 else end
            if text[start:end] == caption:
                unchanged += 1
            elif text[start:end].startswith("*"):
                text = text[:start] + caption + text[end:]; recaptioned += 1
            else:
                text = text[:start] + caption + "\n" + text[start:]; recaptioned += 1
            continue
        head = re.search(rf"^###### v{verse} *$", text, flags=re.M)
        if not head:
            missing.append(file); continue
        nxt = BOUNDARY.search(text, head.end())
        cut = nxt.start() if nxt else len(text)
        text = text[:cut].rstrip("\n") + "\n\n" + f"{embed}\n{caption}\n\n" + text[cut:]
        added += 1
    if text != before and not dry:
        open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print(("would add" if dry else "added"), added, "| captions updated", recaptioned,
      "| already right", unchanged, "| no matching verse", missing)
