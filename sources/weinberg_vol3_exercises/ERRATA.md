# Inherited corrections

The exercise edition incorporates all 110 concrete correction sites in the
four-component correction set recorded in `../weinberg_vol3/ERRATA.md`. Every
correction was applied to the matching inherited chapter source while
preserving exercise hooks and the exercise edition's independent layout
adjustments.

The exercise prompts, solutions, source ledger, and source-fidelity records
were not changed as part of this errata port.

The rebuilt 541-page PDF has no LaTeX errors, undefined or duplicate
references, overfull boxes, PDF interpreter errors, or unembedded fonts. The
strict exercise-content gate remains blocked by pre-existing source-ledger and
source-fidelity audit findings documented in `RELEASE_VERIFICATION.md`.

## Second scan review (2026-12-01)

The corrections listed under "Second scan review" in
`../weinberg_vol3/ERRATA.md` are applied here too, to the inherited chapter
sources and to the Weinberg problem prompts of Chapters 25, 28 and 32. The
inherited displays in Sections 26.8, 27.4 and 27.9 keep this edition's own
line breaks. The canonical-source and prompt hash manifests are refreshed to
match. The fix of `A² + B²` to `A² − B²` in Eqs. (24.2.9), (24.2.10) and
(26.1.22), which this edition already had, is now in the canonical edition as
well.

## Reference-list check (2026-12-01)

The citation, author-name and author-index corrections in the section of the
same name in `../weinberg_vol3/ERRATA.md` are applied to the inherited
reference lists and `latex/backmatter/indexes.tex`. No exercise prompt or
solution changed. `../weinberg_vol3/verify_errata.py` checks this edition too.
