# Kasauti: Round 2 deck

The deck for GHCI 27 Hackathon, Round 2, Problem Statement 3, by Team Hash Code. The project itself, with all the evidence, is in [hey-rum-ba/kasauti](https://github.com/hey-rum-ba/kasauti).

| Path | What it is |
|---|---|
| `deck/kasauti-round2.pptx` | The deck: 20 slides with speaker notes |
| `deck/kasauti-round2-sources.xlsx` | Every number with its source, and how it was calculated |
| `slides.py`, `notes.py` | Slide text, logged corrections and speaker notes. Edit these |
| `build.py` | Takes the numbers from the Kasauti repository and writes `kasauti-round2.json` |
| `example.json`, `shots.js` | The held-out example on slide 13, and the script that takes both screenshots from the running prototype |
| `checked.json` | Test and count totals from the last check |
| `SLIDE_SOURCES.md`, `trace.py` | Every number on every slide next to its source, and the script that writes the table |
| `official.json` | Figures and excerpts copied from official pages |
| `post.py` | Adds the notes, two screenshots, the architecture diagram, links and one workbook sheet |
| `sheet.py` | Puts several slide images on one page for checking |
| `assets/` | The two prototype screenshots |

## Rebuild

You need the Kasauti repository next to this one, on the branch and commit named in the workbook, the slide-building plugin the scripts call, LibreOffice, and:

```bash
pip install python-pptx openpyxl jsonschema pillow pymupdf
```

```bash
KASAUTI_REPO=../kasauti bash go.sh
```

Slide images and the PDF go to `out/`, which is not saved here.

This is the only Round 2 deck. The older 16-slide `Kasauti_Round2.pptx` is retired: it reports the guard as 18 to 1, which was wrong, and shows a fix that was not a fix.

**The guard, on questions it had never seen.** Wrong answers reaching the user fell from 35 to 0 of 103 on the new set. Our first look, before we fixed a fault in our own parser, went only from 33 to 15 of 103. Slide 11 shows both. In the new set two hedged replies still went out with a wrong figure beside the right one, with the official rule as a note. The guard costs about as much as asking Opus 5.6 directly and adds about 10 seconds with Sarvam. Slide 12 says so.
