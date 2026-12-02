# Release verification

Status: **work in progress**

Canonical source: `../weinberg_vol2`

Verified errata export:
`../../weinberg-vol2-exercises.pdf`

## 2026-12-01 exercise skim rebuild

The differential macro `\dd` had been used for the italic letter \(d\) in
editorial exercise text. Those occurrences were corrected; the list is in
`ERRATA.md`. Inherited chapter text was not edited. The draft build script
was rerun for this edition only.

- Exercise PDF: 679 pages, SHA-256
  `a00a5f56a3683cfa96f8051db4dc89cb32dd9c6070d6bd60031a1de0e7563066`,
  zero overfull boxes.
- The PDF passes LaTeX error/reference checks, text extraction, Ghostscript
  interpretation, and the embedded/subset-font check.
- The 128-assertion errata regression passes. The draft audit passes, with
  171 warnings. The strict gate remains blocked by the pre-existing
  source-ledger and source-fidelity findings that this skim did not reopen.
  Only supplementary prompt and solution hashes whose text changed were
  refreshed. Canonical-source, canonical-export, and Weinberg-prompt
  manifests were not changed.

## 2026-12-01 reference-list rebuild

Both editions were rebuilt after the reference-list check in
`../weinberg_vol2/ERRATA.md`, and the canonical-source and canonical-export
hash manifests were regenerated.

- Canonical PDF: 432 pages, SHA-256
  `999b8bbdb86f725a5cff28157a3abc16d14ac4d2dd15072554779adc3689f1b4`,
  zero overfull boxes.
- Exercise PDF: 679 pages, SHA-256
  `440894fbca3a452f8969cddc820c5c499da7c2cd00384f0e307c110e74498caa`,
  zero overfull boxes.
- Both PDFs pass LaTeX error/reference checks, text extraction, Ghostscript
  interpretation, and the embedded/subset-font check. The changed Chapter 23
  reference page and the first author-index page of the canonical PDF were
  inspected visually.
- The 128-assertion errata regression passes. The draft audit passes. The
  strict gate reports 187 findings, the same set as before this rebuild.

## 2026-12-01 scan proofread rebuild

Every chapter of the canonical source was compared with the scanned book
and the fixes were mirrored here. The inherited chapter files now match the
canonical ones apart from the backmatter. The 17.5 trace is back to the
original product form, and the canonical, prompt, and export hash manifests
were regenerated.

- Canonical PDF: 432 pages, SHA-256
  `f374d8917103dfc8d93e0ebeef28a953a043d0f0582a0e467a0ac895bdf7c387`,
  zero overfull boxes.
- Exercise PDF: 679 pages, SHA-256
  `8edd4bf5bd5a8781753cd6613f57de443089fb6c43edd77b684e2b305b704cc3`,
  zero overfull boxes.
- The 86-assertion errata regression passes. The draft audit passes. The
  strict gate is still blocked by the same pending source-fidelity records
  and unused ledger entries as before.

## 2026-08-01 errata rebuild

The 55 shared corrections in `../weinberg_vol2/ERRATA.md` were mirrored into
this edition, together with one exercise-only determinant-expansion repair.

- Canonical PDF: 434 pages, SHA-256
  `facaa63bd5c9610969e43ae56933d913eb038af82d0e802147e6466dee84f279`.
- Exercise PDF: 679 pages, SHA-256
  `3a9c8e7e6b7ecfd5f2162191a0b7a4d5c0acd55f17888a47a81f634268b99066`.
- The 75-assertion errata regression passes.
- Both PDFs passed LaTeX error/reference checks, text extraction, Ghostscript
  interpretation, embedded/subset-font checks, and affected-page visual QA.
- The exercise PDF has zero overfull boxes.

The strict exercise-content gate remains blocked by unrelated pre-existing
editorial state: stale canonical and prompt hashes, stale source-fidelity
fields, 55 source-fidelity records not yet passed, and unused ledger entries.
Only hashes attributable to this errata work were refreshed. The physical PDF
checks pass, but the overall exercise edition remains work in progress.

The final strict-release record will include:

- chapter-by-chapter W/S exercise and solution counts;
- sources represented and any justified chapter count exceptions;
- full-volume page count;
- strict audit, LaTeX reference, layout, PDF parse, and font results;
- representative visual-QA pages from the beginning, middle, and end;
- a supplementary-solutions-to-original-references transition check;
- visual verification of both inherited-index pagination notices and the
  generated source/displayed-label/physical-PDF crosswalk;
- the series-wide supplementary duplication audit;
- build/export identity and SHA-256.

No strict-release hash is recorded until every strict gate passes; the verified
errata-build hash is recorded separately above.
