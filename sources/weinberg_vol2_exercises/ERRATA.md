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

## 2026-12-01 exercise skim

Editorial exercise text had used the differential macro `\dd` where the
italic letter \(d\) was intended. In math mode that macro is a roman
differential with a thin space, so it split index pairs, quark labels, and
ordinary words. The inherited chapter text was left unchanged. No citation
or author-index entry was edited.

| Location | Correction |
|---|---|
| S.15.6, S.15.9 | Replaced `f^b{}_{\dd e}`, `C^a{}_{\dd e}`, and `C^a{}_{\dd e]}` with the index pair `de`. |
| S.17.10 | Replaced the four-gluon leg `\dd\sigma` with `d\sigma`, and `f^{\dd ec}` with `f^{dec}`. |
| Weinberg solution 18.1 | Replaced `\Gamma_{\rm scalar,\dd iv}` with `\Gamma_{\rm scalar,div}`. |
| Weinberg solution 18.3 | Replaced `b''_{\rm \dd esired}` with `b''_{\rm desired}`. |
| S.18.4, S.18.8 | Replaced the dimension in `[g]=[\text{momentum}]^{2-\dd}` and `(2\pi)^{2\dd}` with italic \(d\). |
| S.19.1 | Replaced `\xi^{-\dd}`, `|t|^{\dd\nu}`, `2-\alpha=\dd\nu`, and the infrared bound `\dd\leq2` with italic \(d\). |
| S.19.7 | Replaced `m_{u,\dd}` with `m_{u,d}`. |
| S.20.2 | Replaced the OPE remainder `O(\dd\geq4)` with `O(d\geq4)`. |
| S.20.3 | Replaced the beta-function coefficient `-\dd g^4` with `-d g^4`. |
| S.20.6 | Replaced `A_{2\dd}` with `A_{2d}`. |
| S.22.3, S.22.4, S.22.8 | Replaced `U_{\dd L}`, `U_{\dd R}`, `u-\dd`, `\{u,\dd\}`, the cubic charge `3\dd^3`, `(d-4)/\dd`, and the numerator `\dd` in the loop integral with italic \(d\). |
| S.23.20 | Replaced `D_{5\dd}` with `D_{5d}`. |

Prompt and solution hashes in `source-fidelity-audit.json` were refreshed
only where the supplementary text above changed the computed digest. Records
whose stored digest already matched the corrected text were left in place.
Canonical-source, canonical-export, and Weinberg-prompt manifests were not
changed.
