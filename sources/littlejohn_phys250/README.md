# Littlejohn, Physics 250: Geometry and Topology for Physicists

Robert Littlejohn's Physics 250 at Berkeley, Fall 2015, typed in the page
style of his own typed notes. The edition has 25 handwritten lectures, his
two typed handouts (Notes 1 and Notes 2) and all fourteen homework sets,
collated by date. The originals come from the
[course page](https://bohr.physics.berkeley.edu/classes/250/f15/250.html) and
are kept in [`originals/littlejohn-phys250/`](../../originals/littlejohn-phys250/).

Open [`pdfs/littlejohn-phys250/littlejohn-phys250.pdf`](../../pdfs/littlejohn-phys250/littlejohn-phys250.pdf).
To rebuild, run `sh build.sh` from this directory. The build stops on any
overfull box or broken reference. Use `sh test-unit.sh lectures/lec-2015-08-27.tex`
to compile one file alone, and `python3 -I check_rules.py` to check the house
rules on fractions and delimiters.

## Page style

`latex/phys250.sty` copies the layout of Littlejohn's typed PDFs. The
measurements were taken from the PDFs themselves.

- **Notes 1 and the lectures.** These follow Notes 1, which is plain TeX at
  `\magnification=\magstephalf`. Computer Modern is set at 10.95pt on a 16.43pt
  baseline with a 6in measure. Each page has a bold running head and the
  page number at the outer edge. Section headings are bold and numbered as
  he numbers them. Figure captions are small type with a bold "Fig. n.".
- **Notes 2 and the homework.** These follow his homework layout. Computer
  Modern is set at 10pt on a 15pt baseline with the same measure. The page
  number is centred at the top as –n– and there is no running head. Problem
  numbers and part labels are bold.

Each unit opens with his four-line bold title block. For a lecture it reads
"Physics 250 / Fall 2015 / Lecture Notes / <date>", and the running head is
"Lecture Notes: <date>". Page numbers run through the whole volume.

## Order

Units follow the dates on the course page. Each homework comes after the
lecture of the Friday a week before it was due, which is when it was posted.
The reading assignments that name lecture dates agree with this placement. Notes 1 stands
where the course page puts it, in place of the lecture of October 2, and the
handwritten notes of October 5 follow it. Notes 2 comes after the lecture of
October 16, and the extra handwritten notes of October 23 come after
Homework 8. The full order is in `latex/units.tex`.

## Transcription

The lectures are word for word, including his abbreviations, spelling slips
and parenthetical asides. Crossed-out words, circled page numbers, the pacing
marks in the left margin and the large arrows that link blocks on a page are
left out. Small remarks attached to a formula by an arrow or brace are kept,
as under- and overbraces or as side notes beside the display. An underlined
term becomes italic, an underlined heading on its own line becomes a bold
heading, and a line ruled across the page becomes a short centred rule.
Vectors he marks with an arrow are set bold, as in his typed notes. The
lecture displays are unnumbered, because the handwritten notes number none.
Labels he wrote himself, such as (A) to (E) on October 23, are kept. Spots
that could not be read with confidence carry a `% UNCLEAR` comment in the
source. Every figure is redrawn in TikZ.

The typed Notes and homework reproduce his PDFs, equation numbers included.
Fractions follow the house rule: a slash in running text and in scripts, and
full-size fractions in displays. Sized delimiters use `\left` and `\right`.

## Files

| Path | Contents |
| --- | --- |
| `latex/master.tex` | Entry point |
| `latex/phys250.sty` | Page style and the unit macros |
| `latex/frontmatter.tex` | Title page and contents |
| `latex/units.tex` | Every unit, in order |
| `latex/lectures/lec-2015-MM-DD.tex` | One file per handwritten lecture |
| `latex/notes/notes1.tex`, `notes2.tex` | The typed handouts |
| `latex/hw/hw01.tex` to `hw14.tex` | The homework sets |
| `SOURCE_MAP.md` | Source PDF for each file |
| `TRANSCRIPTION_BRIEF.md`, `PROOFREAD_BRIEF.md`, `FORMATTING_BRIEF.md` | Rules the transcription, proofreading and layout passes followed |
| `check_rules.py` | House-rule checker |
