# Audit of the positive polynomial tail-envelope obstruction

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Status: **CHECKED; NO_GAP_FOUND in the stated envelope-only scope.**

Audited PTE version 1,
`../notes/native_spatial_tails_exclude_the_positive_polynomial_envelope_gate.md`,
blob `ee596a6e2816ef48dd476149fdf95ae5e963a174`.
The auditor independently checked the two exact inputs OST and CPF
earlier in this run; those audits are bound in PTE. This shared
input provenance is disclosed.

OST supplies a uniform positive event of mass `c L^(-d-2sigma)`
with spatial size comparable to L and bounded final velocity.
Intersecting its independent Gaussian unit-ball event preserves
that lower bound up to a fixed factor. Euclidean to infinity-norm
comparison gives `|F|_infinity>=c_0 L`, while the upper annulus and
bounded observation displacement give `h(F)>=exp(-C_h L^beta)`.
For sufficiently large L the bad-parent indicator in the literal
CPF12 envelope is one. All factors of PTE3 therefore follow.

Substituting `L=L_0 n^(1/beta)` gives the leading term
`(2d/beta)n log n`, the stated linear remainder, and
`-((d+2sigma)/beta) log n`. No optimization or unproved upper-tail
estimate is required. The constants are uniform over the native
smooth row and classical index because OST's selected-event bounds
are uniform. They can depend on the fixed source mass, old-source
age separation and the chosen cube radius, as stated.

With `n_z=ceil(exp(5z/8))`, the leading lower term is a positive
multiple of `z exp(5z/8)` for all sufficiently large z. A common
terminal-time interval stays in the required old-source strip.
Every finite z prefix is admissible before the native limit once
alpha is small enough. The uniform lower bound thus survives that
limit, and its integral diverges as the finite prefix endpoint
increases. This proves that CPF14 with one fixed structural cube
is false on this complete native population.

The positive envelope is not the loss of the optimal polynomial.
The constant predictor retains the uniform finite risk bound.
PTE correctly draws no lower bound for the actual color-dependent
polynomial approximation defect, no moment-indeterminacy conclusion,
and no counterexample to the original Holder target.
