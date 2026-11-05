# Parent verification of the weighted occupation improvement

Reviewer: `/root`. Date: 2026-10-26.
Complete source: `weighted_spatial_occupation_translation_20261026.md`,
frozen `0e57db429d73a893c02151adaee5501828eb7fd6`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** Provenance:
the parent proposed the weighted Lp argument; quantitative_coupling
independently reconstructed and wrote the complete proof. This parent
check is not a fresh-origin independent audit. RTO/WOC and FKC were
separately reconstructed beforehand.

The two restrictions on p have different jobs. p>sigma makes the
p-th jump rate of H_epsilon integrable at zero. p<1+sigma permits an
integrable spatial weight rho=(1+|z-X0|)^(-a), a>1, whose reciprocal
Holder weight uses only moment a(p-1)<sigma. p<=2 permits the pure-jump
quadratic-variation bound by the sum of p-th jump magnitudes.

The tail argument uses the actual compensator and does not require
independent increments: above R/4 count large jumps; below R/4 use the
square-integrable symmetric compensated martingale. No large-jump first
moment is taken. It yields E sup|V|^q<infinity for q<sigma, and the
pathwise bound sup|X-X0|<=T sup|V| gives the needed spatial moment even
when q<1. No invalid concave Jensen step is used.

For the strip martingale, integrate its maximal p-bound against
rho^(-(p-1)). The strip integral contributes precisely
C Delta(1+|X-X0|)^(a(p-1)); the jump rate is uniformly bounded by
C epsilon^(-p-sigma). Weighted Holder and Jensen then give
C Delta^(1/p) epsilon^(-1-sigma/p), with no deterministic support radius.
Local L2 construction and the weighted bound justify stochastic Fubini
and the global L1 current. The original occupation product identity
has unchanged endpoints and drift.

Balancing epsilon^kappa with the new current gives
theta=kappa/(p*kappa+p+sigma). The drift exponent exceeds theta by
(p-1)(kappa+1)/(p*kappa+p+sigma)>0. The explicit all-order choice
p=1+sigma/2, a=3/2 meets every strict constraint. p=2 is permitted when
sigma>1. For sigma<1 the actual finite-variation proof instead gives
theta=kappa/(kappa+1+sigma), without an imposed spatial bound.

The FKC clock argument uses only the resulting random primitive TV
bound, so replacing its earlier localized exponent is valid. All
existence, common-initial-velocity, autonomous-reference and interval
qualifications remain. No statement about joint time-space occupations,
arbitrary moving selectors or same-time solution traces is obtained.
