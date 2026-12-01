# Volume I errata

This exercise edition mirrors the source corrections recorded in the canonical
Volume I tree at `../weinberg_vol1/ERRATA.md`.

## 2026-08-01 audit

- Section 3.8: removed the duplicated word in “the the `eigenphase'.”
- Section 5.7: corrected “theories of a charged massive particles” to
  “theories of charged massive particles,” and “a electromagnetic” to “an
  electromagnetic.”
- Section 7.7: corrected “an redundant coupling” to “a redundant coupling.”
- Appendix 7.A: restored the missing verb in “constraints can be `solved'.”
- Section 12.2: corrected “a unconventional renormalization point” to “an
  unconventional renormalization point.”

## 2026-12-01 proofread against the scan

The canonical tree was proofread page by page against the scanned book. Every
correction listed in the 2026-12-01 section of `../weinberg_vol1/ERRATA.md` is
applied to the matching chapter files here and to the Weinberg problem
statements in `latex/exercises/chapterNN/weinberg-exercises.tex`.

## 2026-12-01 reference-list check

The reference-list corrections and the Section 10.4 spelling fix in the
section of the same name in `../weinberg_vol1/ERRATA.md` are applied to the
matching chapter files here. No problem statement or solution changed.
`audit_errata.py` checks every one of them in both editions.

## 2026-12-01 exercise-edition skim

The exercise edition was skimmed for broken commands, unmatched delimiters,
mistaken spacing, source line breaks inside a sentence, placeholder text, and
small typos. No scan comparison was made. One typesetting error was corrected.

- Chapter 12, supplementary solution S.11: the compound
  “integration-by-parts” was split across a source line as “integration-”
  followed by “by-parts”, which typesets as “integration- by-parts”. The
  lines are joined.
