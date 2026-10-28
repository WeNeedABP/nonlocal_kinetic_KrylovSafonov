# Proof synthesis and method record — 28 October 2026

**The unrestricted all-order kinetic Hölder estimate remains unresolved.** This collection incorporates the mathematical work developed in the accompanying research conversation: five complete manuscripts, the extensions and limitations of their methods, and their scoped internal reviews. It supplements the repository's existing results; it does not replace the later approximation, Hilbert-factor, spatial-label, or Gaussian-reset theorems.

The integration base is `8a13ae54de19358f105aa1e4070f6c9af8f3ab6e`. The final compactness manuscript was developed against `055480d0f65a62d408e1dc4648bffb9277e7092a`; earlier manuscripts identify their own source snapshots. [FRONTIER.md](FRONTIER.md) reconciles those snapshots with the six intervening commits. In particular, historical statements that the original-class two-sided viscosity approximation is missing are superseded by the repository's TVA/TRC/GPO results.

## Reading guide

| Document | Purpose |
|---|---|
| [RESULTS.md](RESULTS.md) | Complete result and scope map, including the distinct contributions of the earlier manuscripts. |
| [AUDIT.md](AUDIT.md) | Detailed reconstruction of the final energy, renewal, and nonkinetic arguments, with the corrections that the final statements incorporate. |
| [FRONTIER.md](FRONTIER.md) | Compatibility with the repository's current actual-label, Gaussian-reset, information-rate, and future-copy routes. |
| [LESSONS.md](LESSONS.md) | Failed implications, useful diagnostics, and the precise operations still requiring proof. |
| [Scoped review archive](audits/README.md) | Seventeen substantive internal review records, with historical scope retained. |
| [Supplementary notes](notes/README.md) | Additional derivations and diagnostics not fully reproduced in the manuscripts. |
| [SOURCE_INDEX.md](SOURCE_INDEX.md) | Exact file hashes, manuscript source snapshots, and integration provenance. |

## Complete manuscripts

| Manuscript | Pages | Scope | Source |
|---|---:|---|---|
| [Near-local kinetic regularity](manuscripts/near_local_kinetic_regularity.pdf) | 24 | Self-contained exposition of the exact near-local theorem and its local occupation, tube, viscosity, and weighted-blowup chain. | [TeX](manuscripts/near_local_kinetic_regularity.tex) |
| [Beyond near-local regularity](manuscripts/beyond_near_local_kinetic_regularity.pdf) | 34 | Kernel, nonlinear, quantitative, hybrid-diffusion, frozen spectral, weak-angular, and higher-regularity extensions, with explicit limits. | [TeX](manuscripts/beyond_near_local_kinetic_regularity.tex) |
| [A nonperturbative route to all fractional orders](manuscripts/nonperturbative_all_order_kinetic_regularity.pdf) | 18 | All-order regularity for finitely many radial coefficient fields; uniform-complexity equivalence; exact unrestricted obstruction. | [TeX](manuscripts/nonperturbative_all_order_kinetic_regularity.tex) |
| [Infinitely many radial fields](manuscripts/infinite_radial_fields_kinetic_regularity.pdf) | 13 | Direction-indexed Hilbert-label budget, infinite sparse bands, shared-factor controls, and the intrinsic budget obstruction. | [TeX](manuscripts/infinite_radial_fields_kinetic_regularity.tex) |
| [A compactness route to all-order regularity](manuscripts/all_order_kinetic_compactness.pdf) | 34 | Exact segregation, logarithmic and Dini bounds, actual stopped laws, full jump energy, sharp renewals, and a separate nonkinetic obstruction. | [TeX](manuscripts/all_order_kinetic_compactness.tex) |

These are 123 pages of exposition. The manuscripts are dated research snapshots, not competing live status documents. Read their hypotheses with [RESULTS.md](RESULTS.md) and [FRONTIER.md](FRONTIER.md). Mathematical content is preserved. One companion-manuscript hyperlink in the infinite-radial manuscript was changed to a repository URL and its PDF rebuilt for portability.

## Main additional results in the final manuscript

For a bounded classical profile $0\le U\le1$ with $TU=L_kU+H$, source bound $|H|\le\varepsilon$, and initial color deficit $\delta$, the actual stopped law satisfies

$$
\mathbb E\int_0^\tau\Gamma_kU(Z_r)\,dr\le\delta+\varepsilon T_*.
$$

The exact Bernoulli-variance calculation controls all jump scales. The discounted residual law retains the energy of the full original kernel. Smooth velocity-product commutators are consequently $O(\sqrt{\delta+\varepsilon T_*})$. This does not justify velocity translation or differentiation of a merely measurable coefficient.

Original-jump children born in a fixed interior Borel set $B$, with tag rate $q$ and observation age $\ell$, have density $w$ relative to their parent occupation $\mu$ satisfying

$$
\int w^2\,d\mu\le\bigl(1+(q\ell)^{-1}\bigr)\mu(B).
$$

At shrinking jump scales, the densities converge against every fixed Borel test when $\liminf q\ell>0$; convergence is strong in finite relative $L^p$ when $q\ell\to\infty$. Directional retention is a distinct age regime. The result does not produce a common nonzero limit for the two original colors or supply a changing-law reset trace.

Finally, the manuscript constructs one increment-even stable-comparable Borel generator on a velocity circle with two actual martingale laws from the same Haar source and mutually singular occupations. This is a counterexample to a generic nonkinetic martingale-mixing assertion. It is not a kinetic spatial counterexample, a common-selection theorem, or a refutation of the requested classical estimate.

## Review and reproduction

The reviews are separate internal LLM reconstructions, not formal verification or external peer review. Their scope is recorded explicitly; the unrestricted dynamical step is not certified.

All five TeX sources are standalone. [The manuscript build instructions](manuscripts/README.md) list the standard LaTeX packages and commands. The repository's [exact target](../../launch_message.txt), [checkpoint](../../checkpoint.md), and [source index](../../SUMMARY.md) remain the project-wide entry points.
