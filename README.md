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

You need the Kasauti repository next to this one (built against commit `e14a487`), the hire-your-mck skill, LibreOffice, and:

```bash
pip install python-pptx openpyxl jsonschema pillow pymupdf
```

```bash
KASAUTI_REPO=../kasauti bash go.sh
```

Slide images and the PDF go to `out/`, which is not saved here.

## Known problem

At least one of the guard's 17 fixes (`m108`) was wrong, and a second (`m109`) may be. The 45-day rule covers only transactions from 1 January 2027, and the guard does not ask when the event happened. Slides 3, 8 and 12 say so. The Kasauti README still reports 18 to 1 with 0 right answers spoiled.
