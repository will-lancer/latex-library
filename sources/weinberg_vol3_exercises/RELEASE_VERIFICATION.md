# Release verification

Status: **work in progress**

Canonical source: `../weinberg_vol3`

Verified errata export:
`../../weinberg-vol3-exercises.pdf`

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
errata-build hash is recorded separately below.

## 2026-12-01 text skim rebuild

Rebuilt after the text skim recorded in `ERRATA.md`. Page count is unchanged.
`INDEX_PAGINATION.md` re-renders unchanged. Canonical-source and canonical-export
hashes were not regenerated, because this pass does not change the canonical
edition.

- Exercise PDF: 542 pages, SHA-256
  `b5c839330e253f25085388e3f565746a7c21ae5061a287819fed9a390a453c83`.
- `./build_and_verify.sh --draft` passed: no LaTeX errors, no undefined
  references, no overfull boxes, and the PDF passes text extraction,
  Ghostscript interpretation, and the embedded/subset-font check.
- `../weinberg_vol3/verify_errata.py` passes (186 assertions).
- The strict gate still reports 94 findings, the same pre-existing
  source-ledger and source-fidelity set. Two fidelity hashes that this skim
  would otherwise have made newly stale were refreshed; hashes that were
  already stale were left stale.

## 2026-12-01 scan proofread and reference-list rebuild

Both editions were rebuilt after the second scan review and the reference-list
check recorded in `../weinberg_vol3/ERRATA.md`. The canonical-source and
canonical-export hash manifests were regenerated; `INDEX_PAGINATION.md`
re-renders unchanged.

- Canonical PDF: 373 pages, SHA-256
  `fc6446736b8c84e3889f49a7c301c13ab60aa49d0018a01e886da815558c23d7`.
- Exercise PDF: 542 pages, SHA-256
  `10d10a29bebe1837a75bc23379df447ee6c0f38924073c67d0aa8cd5c12757f2`.
- Both builds have no LaTeX errors, no undefined references, and no overfull
  boxes. Both PDFs pass text extraction, Ghostscript interpretation, and the
  embedded/subset-font check. The changed Chapter 27 and 28 reference pages
  and the author-index page of the canonical PDF were inspected visually.
- `../weinberg_vol3/verify_errata.py` passes (186 assertions across the
  three Volume III editions).
- The draft audit passes with 39 W and 103 S exercises, each with its
  solution. The strict gate reports 94 findings, the same set as before this
  rebuild.

## 2026-08-01 errata rebuild

The inherited four-component text was synchronized with the correction set in
`../weinberg_vol3/ERRATA.md` and rebuilt successfully.

- Canonical PDF: 373 pages, SHA-256
  `e031856555caaca5425dd7c4539652a95f6f129b5998b4344871b7f6b3db84e2`.
- Exercise PDF: 541 pages, SHA-256
  `7da395ae65c738bc13bc03b52ece291e797315c64d0a5cce482b2e27c66a19ff`.
- Both PDFs passed LaTeX error/reference checks, text extraction, Ghostscript
  interpretation, embedded/subset-font checks, and affected-page visual QA.
- The exercise PDF also has zero overfull boxes.
- The final integration check corrected the free/summed gauge-index flow in
  the post-(27.4.19) mass-matrix relation and visually rechecked that page in
  the canonical and exercise PDFs.

The strict exercise-content gate still fails on pre-existing editorial audit
state outside this errata port: one stale Weinberg-prompt hash, five unknown
source IDs, incomplete/obsolete source-fidelity records (including 59 records
not yet passed), and unused ledger entries. Canonical-source and canonical-PDF
isolation hashes are current and pass. A stable exercise PDF was refreshed for
the requested errata port, but the overall edition remains work in progress.
