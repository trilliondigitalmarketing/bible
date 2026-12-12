# Illustrations

610 public-domain images in `assets/illustrations/`, each embedded in the chapter note at the verse it depicts.

- 236 engravings from Gustave Doré's Bible (1866): 160 Old Testament and deuterocanonical plates from the Wikimedia Commons category "Doré's English Bible", and 76 New Testament plates cropped from Commons scans of the 1874 Polish edition (*Pismo Święte Starego i Nowego Testamentu*, vol. 2).
- 299 watercolours from James Tissot's *Life of Christ* (1886–1894, Brooklyn Museum), which follow the Gospels almost scene by scene. The image files come from the Brooklyn Museum's open collection; the manifest points at the matching Wikimedia Commons page.
- 75 paintings: Michelangelo, Rembrandt, Caravaggio, Raphael, Leonardo, Giotto, Bruegel, Rubens, John Martin and others.

Every image is marked public domain on Wikimedia Commons. `manifest.json` records each image's Commons source page, artist, title, year and verse.

## Files

- `manifest.json`: one entry per image.
- `embed-illustrations.py`: inserts `![[image|480]]` plus a caption after the matching verse and after each parallel verse, and keeps captions up to date. Safe to re-run; run it after rebuilding the notes:

```bash
python3 _tools/illustrations/embed-illustrations.py "Scripture (NRSVUE)"
```

## Naming

`NNNN Book C.V - Title (Artist).jpg`, for example `0010 Genesis 1.3 - The Creation of Light (Doré).jpg`. `NNNN` is the image's place on a single timeline of events (also stored as `timeline` in the manifest): the Old Testament in historical order, with the prophets, Job, Tobit, Esther and the Maccabees slotted into the period they belong to, then one harmonised life of Christ so that the same event from different Gospels sits together (the Tissot series keeps its own order between the events it shares with the other images), then Acts and Revelation. The gallery Base (`Scripture (NRSVUE)/Gallery.base`) sorts by that number and reads the reference, title and artist out of the file name, so keep the pattern when adding images. Numbers step by 10, so a new image can take a number in between without renaming the rest.

Images are resized to 1400 px on the long side.

## Parallel accounts and captions

An image is embedded at its own verse and again wherever the same event is told in another book (the Gospels mostly, plus Samuel/Kings against Chronicles and a few others). Those extra places are listed under `parallels` in `manifest.json`; 188 images have them, giving 966 embeds in all.

Every caption names the passage the picture belongs to:

- at its own verse: `Artist, Title (year) · Luke 2:17`
- at a parallel: `Artist, Title (year) · based on Luke 2:17 (parallel account)`

Parallels were assigned by hand, moment by moment, and left out where the accounts differ in what a picture would show (two demoniacs in Matthew against one in Mark, the Sermon on the Mount against Luke's level place).

## Colorization

The 237 black-and-white images (the 236 Doré engravings and Dürer's woodcut) were colorized by machine with DDColor (`ddcolor_modelscope` weights), so their colours are a model's guess, not the artist's. The original black-and-white files are kept at the git tag `bw-originals`.
