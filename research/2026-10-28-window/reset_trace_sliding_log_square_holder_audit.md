# Independent audit of the sliding logarithmic square-budget theorem

Date: 2026-10-28. Reviewer: `/root/reset_trace`, separate from author
`/root/entropy_approximation`. Frozen candidate:
`entropy_approximation_sliding_log_square_holder.md` (SLW), blob
`cc3920fb418f52ba20d2aa992ec825100624fc97`.

Verdict: **NO_GAP_FOUND in the stated proper-class theorem**. This audit
reconstructs the complete SLW argument. The sliding-envelope extension
was discussed between workers; this review is independent scrutiny of
the frozen proof, not a claim of independent discovery.

The exact restricted approximation input FMA6 was independently audited
in `reset_trace_fixed_mask_restricted_tva_audit.md`, blob
`139a3d9145b67c91823f2ddc3c2083b5e3c2f967`, against FMA
`0555f5f3aedb0e39aa44a9bc5773610c102ce375`. For this audit I also reread
the complete inherited STF1--STF5, the complete EDH proper-class
corollary, and the current SAH7 fixed-time Bessel argument referenced
for strict enlargement. The previously audited EAD/HHC closure remains
an explicit dependency; it is not re-proved here.

## 1. The global-budget reference class

For deterministic even lambda<=l<=a<=b<=Lambda, the function a(w)
is a rank-one Hilbert factor, independent of every base variable, with
factor norm product at most Lambda. Every allowed coefficient has
remainder k-a whose square is bounded by
`(a-l)^2+(b-a)^2`. A global logarithmic integral of this quantity bounds
the small-increment EDH norm and the full weighted critical remainder
budget. Thus one exponent and constant are available uniformly over
all such triples with budget at most D. They do not require radiality,
homogeneity, or continuity of a, l or b.

The global, rather than merely small-increment, budget is what makes
this reference class invariant under arbitrarily large as well as small
dilations. FMA6 preserves the exact endpoint interval in its classical
approximants, so that EDH can be transferred to the bounded continuous
restricted viscosity class with these same uniform constants. This is
the correct interface; unrestricted Pucci approximation would not
preserve the reference budget.

## 2. Long windows give the global limit budget

The measure |w|^-d dw is invariant under w->r_n w. Hence the sliding
window bound with length L_n and budget B survives each original
blowup radius, regardless of its size. The clipped endpoints

    l_n=max(lambda,a_n'-e_n'),
    b_n=min(Lambda,a_n'+e_n')

are bounded even functions and enclose a_n'. Extract the three functions
together in weak-star L-infinity on compact increment annuli, or use
the separable L1 predual of the sigma-finite logarithmic measure for
a global weak-star subsequence. Positivity tests preserve the endpoint
ordering and bounds; reflection of tests preserves evenness.

For each fixed annulus R^-1<|w|<R, eventually L_n>2 log R, so this
annulus lies in one permitted sliding window. On it,

    (a_n'-l_n)^2+(b_n-a_n')^2<=2(e_n')^2.

Weak-star convergence implies weak L2 convergence on this finite-measure
annulus, since L2 test functions there belong to L1. The squared norm of
the two-component vector (a_n'-l_n,b_n-a_n') is weakly lower
semicontinuous. Its limiting integral is therefore at most 2B. Increasing
R and monotone convergence give the global budget at most 2B. This
does not commute a weak limit with max, min, or squaring; the proof
correctly retains the separately extracted endpoints and reference.

No information about the original base dependence is lost here: the
envelope and reference were deterministic increment functions for each
input, and kinetic/Galilean base translations leave them so. Optional
orthogonal coordinate changes preserve the measure and radial windows.

## 3. Failure quantifiers and restricted operator passage

Fix alpha strictly below the single reference exponent for D=2B and
also below min(1,sigma). If any finite window class has a uniform
weighted same-time alpha estimate, STF2 yields the desired positive
Euclidean estimate. Negating this alternative supplies, for every
chosen L_n tending to infinity, normalized classical inputs with
unbounded same-time alpha seminorm. Thus the proof needs only one
fixed exponent. It does not assert compactness for alpha tending to
zero or infer failure at a fixed exponent from a weaker quantifier.

The complete STF argument applies to the original inputs using only
the original stable bounds. Its boundary-weighted near-maximizing
blowup gives expanding boxes, vanishing rescaled sources, the sharp
same-time seminorm, and the normalized distinct values at time zero.
Its phase-envelope temporal argument gives local boundedness and
equicontinuity at this fixed alpha. Its original exterior receiving
tail has the explicitly vanishing error proportional to
`(S_n^semi)^-1 R_n^(alpha-sigma)`. These are exactly the compactness
and tail premises needed in SLW5.

At a patched test contact, the small increments are paid by the C2
test and give C epsilon^(2-sigma). The intermediate and far receiving
growth gives C M^(alpha-sigma)+o_n(1) for the large increments. On
the fixed middle annulus, the normalized receiving values converge
uniformly. Positive and negative parts are Lipschitz functions of
the second difference, so their replacement by the limit incurs a
uniformly vanishing error against the uniformly bounded coefficients.
The remaining limit pairing is linear in each endpoint. Its test is
an L1 function for logarithmic measure, because the extra |w|^-sigma
factor is bounded on that annulus. Weak-star endpoint convergence
therefore pays it. Neither pointwise coefficient convergence nor
angular regularity is required.

The essential-source interface is handled in the correct order. At
fixed large M and large n, first truncate the ORIGINAL classical
restricted extremal at receiving radius M lying inside its classical
region. Its base-variable dependence is continuous: the small increments
are dominated by compact continuous Hessian bounds, and all receivers
out to M remain in a compact classical region. The removed tail is
uniformly bounded by C M^(alpha-sigma)+o_n(1). The resulting almost-
everywhere inequality therefore extends to every base. Only then is
the local touching test inserted at a contact point. Monotonicity in
the receivers gives the appropriate viscosity inequality. This avoids
evaluating a measurable source representative at a contact and avoids
discarding an uncontrolled outside-small-ball tail at fixed sigma.

Letting n tend to infinity first and then removing epsilon and M gives
the restricted limiting sandwich for l,b. Its deterministic reference
a has the global 2B budget already proved. No actual-law martingale
identification or unrestricted coefficient selection enters this step.

## 4. Liouville contradiction, constants, and strict scope

Apply the FMA6 reference estimate to the ancient limit after scalar
clipping at height C R^alpha on a radius-R kinetic box. The function
is unchanged on all local receivers up to a fixed multiple of R;
the altered tail costs C R^(alpha-sigma). After dilation the solution
bound and scaled source bound are O(R^alpha), while the global endpoint
budget is unchanged. Send the classical approximation error to zero
at each fixed R. At a fixed equal-time pair, scaled Euclidean separation
is O(R^-1), so the estimate gives C R^(alpha-gamma), tending to zero.
The limit is constant in phase at each negative time and by continuity
also at the terminal cap, contradicting the two normalized values.

Hence some finite L_* has the uniform fixed-alpha same-time estimate.
STF2 and the usual interior localization give a positive Euclidean
exponent, such as alpha/(1+sigma), and a finite structural constant.
The compactness argument is qualitative and supplies no numerical
L_* or quantitative dependence of those constants. The statement
correctly asserts only their existence for fixed structural parameters
and B.

The sparse-band specialization is valid. For log bands of width W
whose left endpoints are separated by at least L>=W, any interval of
length L contains at most W of occupied log length: if two bands meet
it, their two partial lengths sum to at most W. Taking the safer gap
L+W also gives the claimed inclusion. Infinitely many such bands can
have infinite total square budget while satisfying the sliding bound.

The cited strict separation from bounded-Hilbert-plus-square-Dini
representations is also sound. At a fixed admissible time, independent
Rademacher labels in a non-time phase coordinate are orthonormal under
the diffuse phase probability. Band averages of a hypothetical residual
have square-summable L2 norms by Jensen and the uniform critical budget;
the Hilbert-valued Bessel coefficients of the physical factor tend to
zero while the averaged increment factors remain bounded. Their
pairing cannot reproduce a fixed nonzero Rademacher amplitude without
residual norms bounded away from zero on infinitely many bands. Fixing
time is essential to cover the time-dependent Hilbert factor class.
This is a separation of coefficient classes, not a bad solution.

The theorem still imposes one deterministic envelope over every base
point and a sufficiently long-window square budget. Arbitrary full-
amplitude activity at every logarithmic scale need not meet it; moving
time/state-dependent envelopes are not covered. Thus this is a rigorous
proper-class extension with the displayed dependencies, and the exact
unrestricted research problem remains unresolved.
