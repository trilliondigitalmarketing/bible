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
    # translation notes and Psalter book headings marked by bg2md.rb become H3 headings
    s = re.sub(r"\s*@@TNS@@\s*(.*?)\s*@@TNE@@\s*", lambda m: "\n\n### " + m.group(1) + "\n\n", s)
    # verse numbers Bible Gateway marks as mid-line
    s = re.sub(r"\s*<sup class=\"versenum[^\"]*\">\s*(\d+[a-z]?(?:[,\u2013-]\d+)?)\s*</sup>", lambda m: "\n\n###### v" + m.group(1).replace(",", "-").replace("\u2013", "-") + "\n", s)
    s = re.sub(r'<i class="selah">([^<_]*)_', r"_\1_", s)
    s = re.sub(r"<versenum id=\"\d+\"/>", "", s)
    # Greek Esther: a chapter that opens at a verse other than 1 leaves an empty v1 header
    s = re.sub(r"###### v1 *\n\s*(?=###### v)", "", s)
    s = re.sub(r"\n{4,}", "\n\n\n", s)
    # NRSVue's own [[double brackets]] (e.g. Jn 7.53-8.11) would become Obsidian wikilinks: escape them
    a, b = s.find("\n***\n"), s.rfind("\n***\n")
    if 0 <= a < b:
        body = re.sub(r"(?<!\\)\[\[", r"\\[\\[", s[a:b]); body = re.sub(r"(\[\^\w+\])|(?<!\\)\]\]", lambda m: m.group(1) or r"\]\]", body)
        s = s[:a] + body + s[b:]
    # a section heading that falls mid-verse (e.g. Genesis 2.4b) leaves the rest of that verse
    # without a verse header: wrap that text in a callout titled with its reference
    title = re.search(r"^# (.+ \d+) \(", s, flags=re.M)
    if title:
        def wrap(m):
            prev = re.findall(r"^###### v(\S+)", m.string[:m.start()], flags=re.M)
            text = m.group(2).strip("\n")
            if not prev or not re.search(r"[A-Za-z]{3}", text):
                return m.group(0)
            quoted = "\n".join(("> " + ln).rstrip() if ln.strip() else ">" for ln in text.split("\n"))
            return f"{m.group(1)}> [!quote] {title.group(1)}:{prev[-1]}b\n{quoted}\n"
        s = re.sub(r"^(## [^\n]+\n\n)((?!#|---|\*\*\*|>)[\s\S]*?\n)(?=\n*(?:#{2,6} |---|\*\*\*))", wrap, s, flags=re.M)
    # last step: drop the H1 title and the top/bottom navigation lines, so chapter notes carry
    # no wikilinks of their own and Obsidian's graph only shows links the vault owner makes
    head = re.match(r"\A(---\n.*?\n---\n)?# [^\n]* \(NRSVUE\)\n\n[^\n]*\[\[[^\n]*\n\*\*\*\n+", s, flags=re.S)
    if head:
        s = (head.group(1) or "") + s[head.end():]
        s = re.sub(r"\n+\*\*\*\n[^\n]*\[\[[^\n]*\n?\Z", "\n", s)
    if s != o: f.write_text(s, encoding="utf-8"); n += 1
print("files changed:", n)
