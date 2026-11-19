# Independent audit of the full-slope stable observer

Date: 2026-11-19 UTC. Auditor: `/root/receiving`.

CANDIDATE_VERSION: SLO32 v1,
`../notes/root_full_slope_stable_horizon_telescope.md`,
Git blob `3b6118142e5b1ee25932e86809cb5461f671c2de`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent agent mathematical review.
The complete source was read at its initial hash
`a5c6abcba94ae6d49847f22d858e5fca7037ef8d`; the final zero-density
convention and plane-wave addition were then read. The prior HCO31
and HCA31 sources had also been read completely during this agent's
receiving research. No external theorem is imported by this audit.

SCOPE_CHECKED_AND_NOT_CHECKED: all-slope Levy measure, stable-law
scaling and density, exact sharp convolution ordering, frozen-prior
convex-potential logarithmic telescope, and the extra physical
copy generator. No native history inequality, source-law density,
receiving comparison, or target Holder theorem is established.

VERDICT: **NO_GAP_FOUND at the stated auxiliary scope.**
This is written mathematical scrutiny, not formal verification.

## Levy integrability and nondegeneracy

For fixed u, substitute z=(1+u^2)^(1/2)w in the radial w integral.
The integral of min(1,|D_u w|^2) against nu is exactly a dimensional
positive constant times (1+u^2)^(sigma/2). Thus m>1+sigma gives
the required integrability in u for every fixed positive r.
The density g in SLO10 is bounded by (epsilon+m)rho, so the
derivative has the same integrable majorant on compact r intervals.

Writing u=rz gives SLO2. Its remaining directional integral is
continuous by the integrable 1+|z|^sigma majorant. It is positive
on the phase unit sphere: if eta+rz xi vanishes for almost every
z, both xi and eta vanish. Compactness then proves the two-sided
SLO3 estimate. The exact anisotropic scaling in SLO4 follows by
direct substitution in the characteristic exponent. Polynomial
Fourier multipliers of exp(-Psi) are integrable; Fourier inversion
therefore gives the claimed bounded smooth density. The source
does not assert an ambient density for the singular Levy measure,
nor a finite first moment at sigma<=1.

## Sharp convolution ordering reconstructed

For R>=r and every real u, rho(u/R)>=rho(u/r), so the
measure inequality SLO5 is literal. If kappa is at most
(R/r)^epsilon, the difference of the two Levy measures is
nonnegative, symmetric and Levy-integrable. Its characteristic
exponent is the difference of the original exponents. This proves
the independent additive factor SLO6.

For necessity, suppose the quotient is a characteristic function.
Both stable exponents are real, and its modulus at most one
forces F>=0. Sigma homogeneity then makes exp(-tF) a characteristic
function for every t>0 by ordinary spatial dilation; no unproved
infinite-divisibility assertion is needed.

For a smooth test supported away from the phase origin, its value
at zero vanishes. Subtracting this zero Fourier integral and
dividing by t gives an integrable majorant C|hat(phi)||zeta|^sigma.
The limit is the signed Levy integral in SLO7. Near a nonzero
velocity and slopes close to zero, the ratio of the two slope
weights is arbitrarily close to (R/r)^epsilon. If kappa is
larger, choose an ambient nonnegative test supported in such a
slope interval. The signed Levy integral is strictly negative,
contrary to the nonnegative integrals on the left. The map
u=x dot v/|v|^2 on the support distinguishes the slopes in every
dimension. The argument remains valid when that support has
positive codimension.

## Convex potential and telescope

The function |q|^2 p^(gamma-2) is jointly convex for
1<gamma<2. In one scalar q direction the Hessian determinant is
2(2-gamma)(gamma-1)q^2 p^(2gamma-6)>=0, and the transverse q
directions have positive Hessian. The continuous zero-density
extension along |q|<=Mp is explicitly retained in the final
source. Jensen under a common convolution gives the required
monotonicity. Bounded kernel density and finite prior mass give
the stated finite L^gamma integral.

The same-age amplitude convolution gives
V_a(r)>=V_(kappa a)(r). The horizon ordering with
L>=kappa^(1/epsilon) gives
V_(kappa a)(r)>=V_a(Lr). Integrating their difference proves
SLO8--9. The identity involving the two boundary strips is exact,
including overlapping strips. Nonnegativity and monotonicity of
V_a give the last bound log(L)V_a(delta). Throughout, both
mu and eta are fixed; no physical-time or mark-varying
coefficient family is implicitly telescoped.

## Physical generator and fragile interface

For Xi_r(x,v)=(x+rv,v), r=T-t, the time derivative of rv is
-v and cancels the original free transport. A physical velocity
mark therefore has exactly the phase increment D_r w. Independently,
the decreasing copy age contributes -a G_r. Differentiating
the all-slope weight gives precisely g in SLO10, so the signs
and supports in SLO12 are correct.

The decisive scope boundary is genuine: a single physical slope
cannot dominate the all-slope copy measure at any positive
amplitude. A smooth nonnegative test near another slope proves
the measure failure. The added plane wave
exp(i xi dot(x-rv)) makes the corresponding quadratic-energy
distinction explicit: every physical D_r increment vanishes,
while the copy symbol is positive for xi!=0.

Thus exact amplitude absorption has been obtained by CHANGING
the observer and its physical-clock operator. It does not repair
the ordinary kinetic-copy ordering, pay the new operator, or
supply a target-sufficient entropy sign. This distinction is
maintained in the source's conclusion and next action.
