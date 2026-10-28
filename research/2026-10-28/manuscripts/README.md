# Manuscript sources and reproducible builds

The five PDF/TeX pairs are complete research manuscripts produced during the conversation and incorporated on 28 October 2026. Their mathematical status and distinct contributions are recorded in [RESULTS.md](../RESULTS.md). The [frontier reconciliation](../FRONTIER.md) takes precedence over their historical open-problem descriptions where later repository work has supplied an interface.

Every source is standalone: there are no external `input`, image, bibliography-database, or custom-class dependencies. A standard TeX Live installation with `lmodern`, the AMS packages, `mathtools`, `geometry`, `microtype`, `booktabs`, `longtable`, `array`, `enumitem`, `xcolor`, `hyperref`, and `fancyhdr` suffices.

From this directory, rebuild a selected manuscript with:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error all_order_kinetic_compactness.tex
```

Alternatively, run `pdflatex -interaction=nonstopmode -halt-on-error` on the selected TeX file three times to settle the table of contents and cross-references. Auxiliary files are not part of this research collection. PDF bytes can differ across TeX versions or build times even when the source and typeset mathematics agree.

## Publication changes

- The mathematical text and source-pinned bibliography of each manuscript are retained.
- In `infinite_radial_fields_kinetic_regularity.tex`, one link to the companion nonperturbative manuscript was replaced with a repository URL. Its 13-page PDF was rebuilt and visually checked at the changed bibliography. This is a citation portability change, not a mathematical revision.
- The other four PDF/TeX pairs preserve their previously reviewed bytes.
- [SOURCE_INDEX.md](../SOURCE_INDEX.md) and [manifest.json](../manifest.json) record the exact committed artifact hashes and the original source hashes.

The unrestricted all-order theorem remains unproved in this collection. No manuscript title should be read as asserting it without the displayed additional hypotheses.
