#!/usr/bin/env python3
"""Post-fixes for bg2obs output on current Bible Gateway markup (NRSVUE)."""
import re, sys, pathlib
root = pathlib.Path(sys.argv[1]); n = 0
for f in root.rglob("*.md"):
    s = o = f.read_text(encoding="utf-8")
    # site-chrome headings the scraper now picks up after the passage
    s = re.sub(r"\n## Font Size\b.*?(?=\n---|\n\*\*\*)", "\n", s, flags=re.S)
    # end-of-heading markers written by bg2obs-nrsvue.sh: put the heading on its own line
    s = re.sub(r" *@@HEND@@ *", "\n\n", s)
    # verse numbers Bible Gateway marks as mid-line
    s = re.sub(r"\s*<sup class=\"versenum[^\"]*\">\s*(\d+[a-z]?(?:[,-]\d+)?)\s*</sup>", lambda m: "\n\n###### v" + m.group(1).replace(",", "-") + "\n", s)
    s = re.sub(r'<i class="selah">([^<_]*)_', r"_\1_", s)
    s = re.sub(r"<versenum id=\"\d+\"/>", "", s)
    # Greek Esther: a chapter that opens at a verse other than 1 leaves an empty v1 header
    s = re.sub(r"###### v1 *\n\s*(?=###### v)", "", s)
    s = re.sub(r"\n{4,}", "\n\n\n", s)
    # NRSVue's own [[double brackets]] (e.g. Jn 7.53-8.11) would become Obsidian wikilinks: escape them
    a, b = s.find("\n***\n"), s.rfind("\n***\n")
    if 0 <= a < b:
        body = re.sub(r"(?<!\\)\[\[", r"\\[\\[", s[a:b]); body = re.sub(r"(?<!\\)\]\]", r"\\]\\]", body)
        s = s[:a] + body + s[b:]
    if s != o: f.write_text(s, encoding="utf-8"); n += 1
print("files changed:", n)
