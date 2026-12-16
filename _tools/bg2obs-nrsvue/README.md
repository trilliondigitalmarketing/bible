# bg2obs-nrsvue

Patched copy of [mkudija/BibleGateway-to-Obsidian-Catholic](https://github.com/mkudija/BibleGateway-to-Obsidian-Catholic) used to build `Scripture (NRSVUE)`.

## Rebuild

Run in an empty scratch folder, never inside the vault: the cleanup step rewrites every `.md` under the current directory.

```bash
gem install --user-install colorize optparse clipboard
mkdir ~/nrsvue-build && cp bg2md.rb bg2obs-nrsvue.sh fix-nrsvue.py ~/nrsvue-build && cd ~/nrsvue-build
bash bg2obs-nrsvue.sh -v NRSVUE -a      # fetch + upstream cleanup (run once)
python3 fix-nrsvue.py "Scripture (NRSVUE)"
```

Greek Esther and the Prayer of Azariah (separate books in the NRSVue) are built in a second, separate scratch folder, then moved into `19 - Esther` and `34 - Daniel`:

```bash
EXTRAS=1 END=1 bash bg2obs-nrsvue.sh -v NRSVUE -a
python3 fix-nrsvue.py "Scripture (NRSVUE)"
```

1-2 Esdras and 3-4 Maccabees are built the same way in their own scratch folder, then moved in as `⁷⁴  1 Esdras`, `⁷⁵  2 Esdras`, `⁷⁶  3 Maccabees` and `⁷⁷  4 Maccabees`. Rename the folders before running `make-bases.py`, because each Base's filter names its folder:

```bash
DEUTERO=1 END=3 bash bg2obs-nrsvue.sh -v NRSVUE -a
python3 fix-nrsvue.py "Scripture (NRSVUE)"
```

On Windows, convert `bg2obs-nrsvue.sh` to LF line endings before running it, and the generated notes to LF afterwards.

Optional: `START=0 END=6` (0-based book indexes) fetches a slice; `NO_CLEANUP=1` skips cleanup so slices can be merged and cleaned once.

Last, replace the book overview notes with Obsidian Bases (run from the vault root, once the extras are in place):

```bash
python3 _tools/bg2obs-nrsvue/make-bases.py "Scripture (NRSVUE)"
```

Each `✱ Book.base` shows that book's chapter notes as cards through a filter, so it adds no links to the graph. Link to one with its extension: `[[✱ Job.base|Job]]`. The filters name the folder path, so update them if `Scripture (NRSVUE)` or a book folder is renamed.

## Changes from upstream

- `bg2md.rb`: accepts Bible Gateway's current verse/chapter markup (`versenum opening`, `mid-paragraph`, `<p> <span id=`), keeps table verses (Joshua 12), psalm superscriptions, translation notes ("The Long Ending of Mark") and the Psalter's book headings, and renders the divine name as LORD/GOD.
- `bg2obs-nrsvue.sh`: 73-book loop fix, retries, resume, NRSVUE name mapping (Acts; Baruch 6 = Letter of Jeremiah; Daniel 13 = Susanna; Daniel 14 = Bel and the Dragon), the `EXTRAS=1` mode, heading-end markers, and a narrower chapter-header cleanup that no longer deletes the Sirach prologue.
- `fix-nrsvue.py`: strips site-chrome headings, converts leftover verse tags, escapes the translation's own `[[ ]]` brackets, puts headings on their own line, and wraps the second half of a verse that a section heading splits (e.g. Genesis 2:4b) in a `[!quote]` callout titled with its reference, and finally removes each chapter note's H1 title and navigation lines so the notes add no links of their own to the graph.

The NRSVue text is copyrighted by the National Council of Churches. Keep `Scripture (NRSVUE)` out of public repos.
