# Proofreading brief: Littlejohn, Physics 250

The lecture files were transcribed from the scans in one pass. This pass
makes them right. Read `TRANSCRIPTION_BRIEF.md` first; every rule there
still holds. Do not launch subagents. Edit only the files you were given.
Do not commit.

Work file by file, in the order given. For each file:

1. **House rules.** Run `python3 -I sources/littlejohn_phys250/check_rules.py
   <your file>` and fix every hit.
   - A fraction in inline math becomes a slash form: `X/{\sim}`,
     `\mathbb{Z}/2\mathbb{Z}`, `d\Phi_t^*/dt|_{t=0}`, `\partial/\partial x^i`,
     `\det(\partial x/\partial y)`, `(\hbar/m)\nabla\varphi`. Never `\dfrac`
     inline. A fraction inside a subscript or superscript becomes a slash.
   - `\big`, `\Big`, `\bigg`, `\Bigg` (with or without l/r) become
     `\left`/`\right` pairs. Where a bracket has to break across lines of an
     `align*`, keep `\Bigl ... \Bigr` and add `% keep-big` at the end of
     each such line.
   - Rerun the checker until it reports 0 problems for your file.
2. **Text.** Render every scan page of the file at about 110 dpi, and zoom in
   (crop at 220 dpi) wherever writing is small. Compare it line by line
   with the LaTeX source: every word, every symbol, every index (up/down,
   order, primes, tildes, bars, hats), every sign, every remark beside or
   under a formula, every inserted word. Fix what is wrong in place. Leave
   his slips and spellings as written (the brief says verbatim). Resolve
   `% UNCLEAR` notes where zooming settles them, and delete the note when
   it is settled.
3. **Figures.** Compile with `sh sources/littlejohn_phys250/test-unit.sh
   lectures/<file>.tex`, render the output, and set each figure beside its
   scan. Every label, arrow, dot and curve in the scan must be there, in the
   same arrangement. A figure that came out cramped or tiny is redrawn
   larger (typically 2-4in wide) so its labels do not collide. Keep the
   drawings clean.
4. Compile again: no errors, no overfull boxes.

Finish with a short report per file: what you changed (counts are fine for
routine fixes; describe substantive misreadings), any `% UNCLEAR` left, and
anything you could not fix.
