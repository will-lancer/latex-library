# Transcription brief: Littlejohn, Physics 250 (Fall 2015)

Every transcriber follows this file. The goal is a typed edition of Robert
Littlejohn's Physics 250 course at Berkeley: his handwritten lecture notes,
his two typed handouts (Notes 1 and 2) and his fourteen homework sets, all in
the page style of his own typed notes, collated by date.

Project root: `sources/littlejohn_phys250/`. Scans and PDFs:
`originals/littlejohn-phys250/{lectures,notes,hws}/`. Style file:
`latex/phys250.sty` (read it; do not edit it). Unit order: `latex/units.tex`.

## Ground rules

1. **Verbatim.** Write exactly what Littlejohn wrote, word for word, symbol
   for symbol: his abbreviations (iff, e.g., w.r.t., indep. of, defn,
   etc.), his capitalization, his parenthetical remarks, his "?" and "!".
   Do not paraphrase, summarize, complete, "improve" or correct the
   mathematics. Do not add sentences, captions, equation numbers or
   headings he did not write. Words he crossed out are left out. Words he
   inserted with a caret go where the caret points.
2. **Ignore** circled page numbers, the short dashes and ticks he puts in
   the left margin (lecture pacing marks), scanner specks, and any large
   arrow that sweeps across the page to connect blocks or to say "continue
   here". Those are not content.
3. **Keep every remark.** Small handwritten notes attached to a formula by a
   short arrow or brace ("the domain", "this is defn of RP^n", "r copies")
   are content. Typeset them with `\underbrace{...}_{\text{...}}`,
   `\overbrace`, `\underset{\substack{\uparrow\\ \text{...}}}{X}`, or as a
   side remark with `\sidenote{...}` (a `\qquad\text{...}` beside the
   display), whichever reads most like the scan. A remark in a box or in
   brackets beside a display goes in `\sidenote{...}` or on its own line
   just after the display.
4. When a word or symbol cannot be read with confidence after zooming in,
   write your best reading and put `% UNCLEAR: <what and why>` on the line
   above it. Never invent text to fill a gap.

## Layout macros (from `phys250.sty`)

| Source feature | LaTeX |
| --- | --- |
| Start of a lecture file | `\lecture{Thursday}{August 27, 2015}` (first line of the file) |
| Start of a typed Notes file | `\notes{1}{Manifolds, Tangent Vectors and Covectors}` |
| Start of a homework file | `\homework{Homework and Notes 1}{Due Friday, September 4, 2015}` (title lines exactly as printed) |
| Chapter or section heading ("Chapter 2. Mathematical preliminaries.", "1. Introduction") | `\sect{Chapter 2. Mathematical preliminaries.}` with the text as written, number included |
| Underlined topic label standing on its own line ("Classification of maps.") | `\topic{Classification of maps.}` |
| Underlined word or phrase inside a sentence (usually a term being defined) | `\emph{...}` |
| Line drawn across the page between topics | `\topicbreak` |
| Bold run-in label in typed homework ("About Homework:", "Reading Assignment:", "Notes.") | `\runin{About Homework:}` |
| Homework problem "1." | `\problem{1}` then the text |
| Homework part "(a)" starting a new paragraph | `\hwpart{a}` then the text |
| Figure | `\begin{lfigure} \begin{tikzpicture}...\end{tikzpicture} \end{lfigure}` |
| Captioned figure in typed Notes ("Fig. 3. ...") | `\lcaption{caption text}` inside `lfigure`, after the picture; it numbers itself |

Figures do not float; they sit exactly where they are in the text. Plain
paragraphs are separated by blank lines as usual. A paragraph that
continues after a display or a figure starts without a blank line or with
`\noindent`, as the sense requires.

## Mathematics

- Displays in the handwritten lectures are **unnumbered**: `\[ ... \]`,
  `align*`, `gather*`, `multline*`, `cases`. Align chains of equalities on
  `=` the way he lines them up. If he wrote an equation label himself, use
  `\tag{...}` with exactly his label.
- Typed Notes and homework keep their printed equation numbers exactly.
  `equation`/`align` number automatically from (1) in each file; check the
  numbers match the PDF. Where the printed labels are not 1, 2, 3, ... (for
  instance "(10.1)" in Homework 10, or a repeated number) use `\tag{10.1}`
  on every display so the labels match the PDF exactly. Write references
  to equations and figures as literal text ("Eq. (3)", "Fig. 2"); do not
  use `\label`/`\ref`.
- **Fractions (house rule).** Never `\frac` in inline math: write `a/b`,
  `(1/2)x`, `\partial f/\partial x`, `dx^\mu/dt`. In display math full-size
  `\frac` is fine, but never `\tfrac`, and never a `\frac` inside a
  subscript or superscript (use a slash there). A handwritten stacked ½
  inline becomes `1/2`.
- Sized delimiters: `\left( ... \right)`, `\left[ ... \right]`,
  `\left\{ ... \right\}`, `\left. ... \right|`. No `\big`, `\Big` unless a
  bracket must break across lines of an `align`.
- Number sets `\mathbb{R}`, `\mathbb{C}`, `\mathbb{Z}`, `\mathbb{R}P^n`,
  `\mathbb{C}P^n`. Lie algebras `\mathfrak{g}`. A vector he marks with an
  arrow over the letter is set **bold** as in his typed notes: `\bm{E}`,
  `\bm{x}`, unit vectors `\hat{\bm{e}}_i`. Script letters `\mathcal{X}`.
  Upright `d` is not his style: write `dx`, `d\omega`, `\int f\,dx`.
- Use only amsmath/amssymb/mathtools/bm/tikz/tikz-cd. Do not define new
  macros. Commutative diagrams go in `tikzcd` inside `\[ ... \]`.
- Text inside math: `\text{...}`. Use `\colon` for `f\colon X\to Y`, and
  `\mapsto` for ↦.

## Figures

Every drawing is redrawn in TikZ inside `lfigure`, matching the scan: the
same shapes (blobs, circles, curves, axes, surfaces), the same labels in the
same places, the same arrows and dots, the same relative sizes and
positions. Clean it up so it looks good (smooth closed curves via
`plot[smooth cycle]` through a few points, even line weights, labels that
do not collide) but do not add or drop anything. Keep each figure at most
about 4.5in wide and usually 1.2-2.5in tall. Two drawings side by side in
the scan stay side by side (`\hspace` between them, or two `tikzpicture`s
on one line). A handwritten remark that sits beside a drawing goes into
the picture as a node, or right after the figure if it is a sentence of
the text.

## Source mapping

Put `% scan p. N` (N = page number of the PDF page) on its own line where
each scan page's content begins. This is the only kind of comment you add,
besides `% UNCLEAR:` notes.

## Checking your work

1. Compile your file alone with
   `sh sources/littlejohn_phys250/test-unit.sh lectures/lec-2015-08-27.tex`
   (path relative to `latex/`). It must compile with no errors and no
   overfull boxes; fix any it reports.
2. Render the output (`pdftoppm -r 70 -png <pdf> <prefix>`) and look at
   every page beside the corresponding scan page. Check each figure
   against its scan, and reread the text against the scan once more,
   line by line, for dropped words, dropped remarks and misread symbols.

## Rendering the scans

Render scan pages yourself into your own scratch directory (under
`/private/tmp/`), for example
`pdftoppm -r 110 -png -f 3 -l 3 <scan.pdf> /private/tmp/<you>/p` and read the
PNG. For small or messy handwriting, crop at higher resolution:
`pdftoppm -r 220 -png -f 3 -l 3 -x 0 -y 1200 -W 1900 -H 700 <scan.pdf> <prefix>`
(x, y, W, H are pixels at that resolution). Zoom in whenever a subscript,
index position, prime, sign or Greek letter is in doubt. Indices matter:
get up/down placement and order right.

## Scope

Write only the files you were assigned. Do not touch `phys250.sty`,
`units.tex`, `master.tex` or other transcribers' files. Do not commit.
Finish with a short report: files written, scan pages covered, every
`% UNCLEAR` spot, and any judgment call a reviewer should check.
