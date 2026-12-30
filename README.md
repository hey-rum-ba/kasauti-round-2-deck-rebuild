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

You need the Kasauti repository next to this one (built against commit `8bbad21`), the hire-your-mck skill, LibreOffice, and:

```bash
pip install python-pptx openpyxl jsonschema pillow pymupdf
```

```bash
KASAUTI_REPO=../kasauti bash go.sh
```

Slide images and the PDF go to `out/`, which is not saved here.

## The guard result

We first reported 18 to 1. One fix was wrong: the guard sent a new rule to someone whose case fell under the old one (`m108`). Counted properly that was 17 to 2 of 97. The guard now sends both figures, with their dates, when a rule covers only later events, and the result is 17 to 1. The fix came from this same test, so the last step is not independent evidence. Slides 3, 8 and 12 say so.
