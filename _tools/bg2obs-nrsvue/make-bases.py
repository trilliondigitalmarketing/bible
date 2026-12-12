#!/usr/bin/env python3
"""Replace each book's overview note (e.g. Job.md) with an Obsidian Base (Job.base).

A Base lists the book's chapter notes through a filter instead of wikilinks, so the
overview adds nothing to the graph. Run after fix-nrsvue.py, from the vault root:

    python3 _tools/bg2obs-nrsvue/make-bases.py "Scripture (NRSVUE)"

Greek Esther and the Prayer of Azariah must already be in the Esther and Daniel folders.
Each Base is a cards view showing one card per chapter. Links to a Base need the extension:
[[✱ Job.base|Job]].
"""
import os, re, sys

TEMPLATE = """filters:
  and:
    - 'file.inFolder("{root}/{folder}")'
    - '/^{prefix}-\\d+$/.matches(file.basename)'
formulas:
  chapter: 'number(file.basename.replace(/^.*-/, ""))'
properties:
  formula.chapter:
    displayName: Ch.
  file.name:
    displayName: Note
  note.Aliases:
    displayName: Reference
views:
  - type: cards
    name: Chapters
    order:
      - Aliases
    sort:
      - property: formula.chapter
        direction: ASC
    cardSize: 130
"""
PREFIX = "\u2731 "  # bases are named "✱ Job.base" so they sort above the chapter notes
SPECIAL = {"Greek Esther": "Est-Gk", "Prayer of Azariah": "Dn-PrAz"}
CHAPTER = re.compile(r"-\d+\.md$")

root = sys.argv[1].rstrip("/\\")
made = 0
for folder in sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))):
    path = os.path.join(root, folder)
    files = os.listdir(path)
    chapters = [f[:-3] for f in files if CHAPTER.search(f)]
    for name in [f[:-3] for f in files if f.endswith(".md") and not CHAPTER.search(f)]:
        if name in SPECIAL:
            prefix = SPECIAL[name]
        else:
            prefixes = {re.sub(r"-\d+$", "", c) for c in chapters} - set(SPECIAL.values())
            if len(prefixes) != 1:
                sys.exit(f"cannot work out the chapter prefix for {folder}: {sorted(prefixes)}")
            prefix = prefixes.pop()
        with open(os.path.join(path, PREFIX + name + ".base"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(TEMPLATE.format(root=os.path.basename(root), folder=folder, prefix=prefix))
        os.remove(os.path.join(path, name + ".md"))
        made += 1
print("bases written:", made)
