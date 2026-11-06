# Audit of the coarse telescope obstruction on a kinetic curve

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/krylov_jump_coarse_kinetic_curve_obstruction.md`,
Git blob `609b00003fa0609f5ff0fb63f698321be06d6810` (KCT).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction.
Root read the complete initial candidate, requested the explicit
`0<h<=H` range in the two displayed suprema, and checked the revised
scope. The Gaussian, phase and covariance calculations were reconstructed
below. This is not a formal certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: Genuine even annular rows and their
truncated covariance labels, coarse observed densities, the uniform
fine-noise asymptotic, power/potential/positive-Shannon edge bounds,
the linear-in-N loss including p=1, and the explicit failure of the
forward law. The result does not apply to an actual stable forward
law or to the native research populations.

VERDICT: **NO_GAP_FOUND** for the stated observation-level obstruction.

## Most fragile calculation reconstructed

In coordinates `U=x+h v`, `W=v`, the coarse Gaussian is `(0,Z)`.
The free-transport curve has strictly increasing coordinate
`u_h(A)=A+(t+h)A^2`, with derivative at least one on its fixed compact
parameter support. Thus its coarse density is exactly

    eta_(t,h)(U) g_(R0)(W-v_(t,h)(U)).

It is uniformly bounded with uniformly integrable first derivatives.
Its `U` support is uniformly bounded. Integrating its p-th power in
`W` gives a fixed Gaussian factor times `int eta^p`, so the power has
a positive lower bound uniform for `1<=p<=pbar<2`.

The fine Gaussian's `U` covariance parameter is
`c_sigma h^{2+2/sigma}`. On `h=u h_j`, `1<=u<=2`, the active shell
phase after coarse smoothing is

    n_j Psi(U),  Psi(U)=U+(h_j-h)v_(t,h)(U).

Here `Psi'=1+O(h_j)`, `Psi''=O(h_j)`. Its Gaussian damping is
`exp[-theta c_sigma u^{2+2/sigma}]` up to `O(h_j)` error. The smooth
amplitude translation costs `O(rho_j)` in L1; the quadratic phase
remainder costs at most `C n_j h_j(h_j rho_j)^2`, which tends to zero.
The cross covariance with `W` creates no additional phase, because the
oscillation is a function of `U` alone once the amplitude is frozen.

The potential `Q^2 P^{p-2}` is uniformly cone-Lipschitz for
`0<=P<=C`, `|Q|<=M P`, `1<=p<=pbar`. Its derivatives are bounded
there by constants times `P^{p-1}`, including at p=1 by continuity
along cone segments. The L1 asymptotics can therefore be used without
any lower density bound. Nonstationary phase with `Psi'>=1/2` removes
the linear cosine term and gives one half of the positive power mass
from the squared cosine. The resulting difference between the two
fine amplitudes has a strictly positive lower bound on every selected
age band, uniformly in p including p=1.

The normalized annular covariance is computed exactly in KCT11.
On the j-th band, larger annuli are absent, the j-th annulus is fully
included, and the sum of the smaller annuli is bounded by a geometric
tail in `L^{-(2-sigma)}`. Choose L first to make that error smaller
than the positive main term; choose rho_1 second to make all asymptotic
errors uniformly small. The age bands are disjoint. On their complement,
convexity of the potential and additional Gaussian convolution give a
nonnegative loss. The full logarithmic integral is therefore at least
`c N`, while the endpoint bounds remain uniform.

## Scope checks

Disjoint mark annuli and `epsilon=1/4` keep the actual row function in
`[3/4,5/4]`, with a full positive tail and increment evenness. Genuine
radial covariance differentiation has the stated bounded logarithmic
derivative. The curve retains the previously checked KPG projection
and Fourier conclusions.

It is essential that this curve is NOT a forward law for those rows.
Its velocity remains in a compact interval. A nonnegative velocity
test supported outside that interval has expectation identically zero,
but its generator is strictly positive at every occupied velocity
under any of the displayed positive full-tail rows. The weak forward
identity therefore fails. No actual-law or target counterexample is
implied by this obstruction.

ISSUES: No material gap found at the revised version. The actual
lower-activity forward equation and native profile/source input remain
concrete hypotheses that could still pay a coarse telescope.
