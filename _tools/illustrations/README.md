# Illustrations

264 public-domain images in `assets/illustrations/`, each embedded in the chapter note at the verse it depicts.

- 234 engravings from Gustave Doré's Bible (1866): 158 Old Testament and deuterocanonical plates from the Wikimedia Commons category "Doré's English Bible", and 76 New Testament plates cropped from Commons scans of the 1874 Polish edition (*Pismo Święte Starego i Nowego Testamentu*, vol. 2).
- 30 paintings: Michelangelo, Rembrandt, Caravaggio, Raphael, Leonardo, Bruegel and others.

Every file is marked public domain on Wikimedia Commons. `manifest.json` records each image's Commons source page, artist, title, year and verse.

## Files

- `manifest.json`: one entry per image.
- `embed-illustrations.py`: inserts `![[image|480]]` plus a caption after the matching verse. Safe to re-run; run it after rebuilding the notes:

```bash
python3 _tools/illustrations/embed-illustrations.py "Scripture (NRSVUE)"
```

## Naming

`NN Book C.V - Title (Artist).jpg`, for example `01 Genesis 1.3 - The Creation of Light (Doré).jpg`. The gallery Base (`Scripture (NRSVUE)/✱ Illustrations.base`) reads the reference, title and artist out of the file name, so keep the pattern when adding images.

Images are resized to 1400 px on the long side.
