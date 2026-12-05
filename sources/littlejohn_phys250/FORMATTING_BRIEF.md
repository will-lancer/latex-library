# Formatting brief: Littlejohn, Physics 250

The typed lectures and Notes have the right content but look bad. This pass
fixes how they look. **Do not change content**: every word, symbol, index,
equation, remark and figure element stays, in the same order. You may move a
remark from inside a sentence to beside or under a display, split or join
displays, change how a figure is drawn, and change spacing and line breaks.
You may not reword, drop, add or "correct" anything. Littlejohn's slips stay.

Read `TRANSCRIPTION_BRIEF.md` for the macros and house rules (no inline
`\frac`, `\left`/`\right` for sized delimiters, no new macros). Do not edit
`latex/phys250.sty`, `units.tex` or any file you were not given. Do not
launch subagents. Do not commit.

## The look to aim for

Littlejohn's own typed notes, `originals/littlejohn-phys250/notes/manifold.pdf`
and `liegroup.pdf`. Open a few pages and keep them in mind: calm pages,
displays centred with even spacing, and small, clean figures drawn with
thin lines, simple closed curves, short axis stubs for R^n, and labels in
the text's math font at a readable size.

## What is wrong now (fix every instance)

- **Figures.** Many are too big, sprawl across the page, leave large empty
  areas, or have tiny labels lost in them. Several still contain a long
  sweeping arrow that only linked blocks on the handwritten page; that kind
  of arrow is not content and should go. Redraw so that each figure is
  compact (usually 1.5-3.5in wide, rarely taller than 2.5in), proportioned
  like the scan, with every label, dot, arrow and curve of the scan, labels
  legible and not colliding, consistent line widths across the volume.
  Side-by-side drawings in the scan stay side by side.
- **Remarks.** Notes stacked over or under a word inside running text
  (`\overset`, `\underset`, `\substack` in inline math) wreck the line
  spacing. Move them into a display, or set them as a parenthetical side
  note beside the nearest display, keeping the words exactly. Side notes
  that float awkwardly beside a figure or overflow a display go on their
  own line just below.
- **Spacing.** No large vertical gaps, no near-empty pages caused by an
  oversize figure, no heading stranded at the bottom of a page, no display
  jammed against text. Keep paragraph indentation consistent: a paragraph
  that continues after a display or figure is not indented; a new one is.
- **Displays.** Long displays break cleanly with `align*`/`multline*`;
  chains of equalities line up on `=`; boxed equations (`\boxed`) are not
  clipped; matrices and arrays are spaced evenly.
- **Odd constructions.** `\fbox{\parbox...}` boxes, ad hoc `\hspace`/`\vspace`
  hacks, `\emergencystretch` groups and manual `\\` line breaks in text should
  be replaced by clean standard markup wherever possible.

## Method

For each file, in order: compile with
`sh sources/littlejohn_phys250/test-unit.sh <path relative to latex/>`,
render every page (`pdftoppm -r 70 -png`), look at every page, fix what is
ugly, recompile, and look again until every page is clean. Compare figures
with the scans in `originals/littlejohn-phys250/lectures/` when redrawing,
so nothing is lost. Run `python3 -I sources/littlejohn_phys250/check_rules.py
<file>` at the end; it must report 0 problems, and the file must compile
with no errors and no overfull boxes.

Finish with a short report per file: what kinds of things you changed and
anything you could not make look right.
