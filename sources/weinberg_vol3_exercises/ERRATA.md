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

## Text skim (2026-12-01)

Clear defects in this edition's sources, found without a new scan comparison.
The journal-citation audit and the pre-existing strict exercise-gate findings
were left as they stood.

- Section 25.3: removed two `\linebreak` commands that split the paragraph
  beginning "requiring that Eq. (25.3.4) be consistent...".
- Section 26.3: removed `\linebreak` between "Eqs." and (26.2.17).
- Section 31.2: removed `\newline` between "interaction" and (31.1.34).
- Subject index: "couplins" to "couplings".
- Chapter 24, reference 14: "Synchotron" to "Synchrotron".
- Editorial exercises and solutions: unaccented "Poincare" to "Poincaré" in
  the Poincaré lemma and the super-Poincaré algebra, matching the spelling
  used in the rest of this edition. The two source-fidelity hashes that this
  spelling change would otherwise have made stale were refreshed. Hashes that
  were already stale were not rewritten.
