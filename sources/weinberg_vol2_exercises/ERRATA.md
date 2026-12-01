# Volume II inherited corrections

The exercise edition incorporates all corrections recorded in
`../weinberg_vol2/ERRATA.md`. Every shared correction was applied to the
matching inherited chapter source while preserving the added exercises and
solutions.

The 2026-12-01 reference-list corrections, the Chapter 23 Bais–Primack
attribution with its two author-index entries, and the Green's spelling in
Sections 19.9, 20.1 and 20.3 are applied here as well. No exercise or solution
changed. `../weinberg_vol2/verify_errata.py` checks them in both editions.

An earlier exercise-only edit to Section 17.5 had rewritten the second
one-loop trace as a difference of two negative terms. Checked against the
scan, the original is the single product
`tr{[M0^-1 M1]^2 M0^-1 M2}`, and this copy now matches the canonical source.

The rebuilt 679-page exercise PDF has no LaTeX or reference errors, overfull
boxes, PDF interpreter errors, or unembedded fonts. The strict exercise-content
gate remains blocked by pre-existing source-ledger, source-fidelity, and stale
manifest findings documented in `RELEASE_VERIFICATION.md`.
