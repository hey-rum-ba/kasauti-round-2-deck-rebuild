# Kasauti: Round 2 deck

The deck for GHCI 27 Hackathon, Round 2, Problem Statement 3, by Team Hash Code. The project itself, with all the evidence, is in [hey-rum-ba/kasauti](https://github.com/hey-rum-ba/kasauti).

| Path | What it is |
|---|---|
| `deck/kasauti-round2.pptx` | The deck: 20 slides with speaker notes |
| `deck/kasauti-round2-sources.xlsx` | Every number with its source, and how it was calculated |
| `slides.py`, `notes.py` | Slide text, logged corrections and speaker notes. Edit these |
| `build.py` | Takes the numbers from the Kasauti repository and writes `kasauti-round2.json` |
| `official.json` | Figures and excerpts copied from official pages |
| `post.py` | Adds the notes, two screenshots, the architecture diagram, links and one workbook sheet |
| `sheet.py` | Puts several slide images on one page for checking |
| `assets/` | The two prototype screenshots |

## Rebuild

You need the Kasauti repository next to this one (built against commit `901d16a`), the hire-your-mck skill, LibreOffice, and:

```bash
pip install python-pptx openpyxl jsonschema pillow pymupdf
```

```bash
KASAUTI_REPO=../kasauti bash go.sh
```

Slide images and the PDF go to `out/`, which is not saved here.

## Known problem

The guard does not ask when something happened, so it can send a new rule to someone whose case falls under the old one. It did this once in 97 questions (`m108`). The result is now 17 to 2 of 97, corrected from 18 to 1 here and in the Kasauti repository. Slides 3, 8 and 12 say so.
