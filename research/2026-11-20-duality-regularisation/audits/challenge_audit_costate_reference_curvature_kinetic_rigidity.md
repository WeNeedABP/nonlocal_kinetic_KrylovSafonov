# Independent audit of reference-paid costate curvature and kinetic rigidity

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: CHR34,
`../notes/mollification_costate_reference_curvature_and_hormander_rigidity.md`,
exact **4adc29c90fbab037f825ed741000e789417ba582**.

VERDICT: **NO_GAP_FOUND** in the declared global-costate reference
estimate and weak-limit rigidity theorem. This does not transfer
the weak limit to native anchors or the optimizing source measures.

The full candidate, GOC34 at its audited current version, OHC34,
and the COMPLETE literal ZBU32 source were read. The reviewer
independently reconstructed the additive two-jump density argument,
the weak increment limit, and the large-velocity transport step.
No original-law density or unproved current comparison is used.

## 1. Native multiplier and growth normalization

The choice m=c_*/alpha stays within the original classifier's
ceiling. With e_alpha=exp(-B/alpha), choosing B beyond both
displayed noise exponents makes their contribution exponentially
small compared with alpha. Thus J_opt<=C alpha and GOC's strict
reference margin gives tau<=C alpha.

The normalized literal ZBU fields satisfy C4 globally: inside
the approximation box the exact native anchor barriers bound
W_j; outside it, M_j<=C(1+R_j)^alpha is bounded by the receiving
point's small-power growth. The cutoff is supported only at those
large receiving positions. After multiplication by tau/alpha no
stage-dependent R_j^alpha factor remains at a fixed receiver.
Choosing beta strictly above the coercive exponent and 2alpha,
and below min(1,sigma), therefore gives the uniform C5 growth.
The original source bound in C6 is needed only at live sources.

## 2. The additive reference is testing a global backward equation

The exact mild Bellman equation has the sign
(T+L_ell)psi+g+P=0 with P>=0. Its backward representation is C9:
the actual exterior payoff is negative, while g and P enter with
positive time integrals. Rearranging it gives
E int P=psi+E[tau chi F_exit]-E int g. The upper value bound,
subcritical additive maximal moment and full-receiver growth
therefore prove C10 with the stated sign of the exit payment.

Choosing the constant baseline as a legitimate control gives the
lower value bound; together with the upper bound and prescribed
exterior value this proves C11. On a fixed compact and remaining
time delta, the same moment estimate gives O(delta), including
the exterior factor chi_exit<=delta. The near-terminal statement
therefore follows without regularity of a rough forward law.

This reference use is valid precisely because the costate and its
equation are global in the starting source. It does not replace
an original optimizing-law source estimate by a reference estimate.

## 3. Lebesgue coverage is explicit and uses only the additive process

A sufficiently small positive Gaussian finite-jump density lies
below ell|w|^(-d-sigma) at every nonzero mark. Removing it leaves
an independent additive even Levy process. A bounded-supremum
event for that residual has positive probability by its subcritical
moment. Two selected Gaussian jumps in fixed disjoint early time
windows give a phase map with determinant (s_2-s_1)^d bounded
above and below for all observation times in [t_1,t_2].

For bounded targets and residual paths the required two marks
stay bounded, so the Gaussian densities have a uniform positive
lower bound. The entire resulting path remains in a larger fixed
box. This proves the stated killed-reference lower density and
therefore C12 from the NONNEGATIVE potential estimate C10.
No independence of a source-dependent native residual is asserted.

## 4. Weak concavity and the kinetic transport argument

For each fixed source compact and mark annulus, C12 makes the
positive second differences tend to zero in Lebesgue L1. Testing
against nonnegative functions and shifting the velocity variables
passes this statement under the local weak-star limit. Velocity
mollification turns it into midpoint concavity; continuity in the
mark extends an almost-everywhere mark inequality to all marks.
The global two-sided sublinear bound forces every resulting
concave velocity function to be constant. This proves C15 without
evaluating a weak limit at an anchor.

Dropping the nonnegative penalty yields the distributional
transport inequality. The nonlocal tail passage is justified by
the uniform |v|^beta growth and beta<sigma; the fractional
Laplacian of a compact velocity test decays like |v|^(-d-sigma).
The limiting velocity-constant function has L_ell a=0.

A unit-mass velocity bump of mean R e and width O(R) converts
v.grad_x a into R e.grad_x a. After division by R, the source
error is O(R^(beta-1)) and the time derivative error is O(1/R).
Using both e and -e proves spatial constancy. A fixed compact
velocity test then gives a distributional upper bound for a'(t),
so the bounded a has a local BV representative. The uniform
near-terminal bound gives its zero terminal trace.

The result is a phase-flat WEAK costate. Its products with changing
optimizing measures, point values at the initial anchors, and
finite-operation value comparisons are still separate obligations.
The audit does not turn C17 into the requested Holder theorem.
