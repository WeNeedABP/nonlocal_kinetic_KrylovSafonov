# Independent audit of UCP32 uphill cone paths

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.
Candidate: `notes/alternative_semiconvex_prior_uphill_cone_paths.md`,
version 1.1, frozen blob
`84f68b5c380d4045665e93172d34e5ecc5db7077`.
Verdict: **NO_GAP_FOUND in the bounded-mark source-weighted Hilbert
energy lemma and its stated hard-cap application.**

The initial complete candidate `c5953af7e12faf82a333800ef32d7122a7c55591`
was read. I requested explicit retention of the inherited amplitude
threshold and m-dependent Hessian constants in Section 4. The revised
section and final scope were read, and its frozen hash checked above.
The abstract inequality and path construction did not change.

For the hard-cap application I read the complete HLC32 source
`1ebd563ca1b228bb7b1c50e4796836dd92aada3a`, its root audit, and the
complete WNC32 source and matching root audit. Their underlying
Fourier/kernel proofs are used in their audited scopes, not re-proved
here. The present review independently reconstructs UCP's geometric,
measure, source-weight and scaling arguments.

## 1. A valid uphill first segment exists

The identity in UCP3 is exact: the horizontal components cancel and
the two vertical scalar coefficients sum to one. For the specified
left and right subintervals, t-s>=1/8 and both scalar magnitudes are
at most eight. Thus each phase segment has norm at most
8 sqrt(2)|w|.

At fixed (z,w), grad log P(z).D_r w is an affine function of r.
It has at most one zero unless identically zero, so one of the two
disjoint slope blocks has a constant weak sign. The scalar coefficient
of D_s w in UCP3 is negative and that of D_t w is positive. Therefore
one of the two segments has a nonnegative initial score projection.
Taking it first makes the intermediate density at least
exp(-64 M R^2)P(z), by integrating the lower logarithmic Hessian bound.
No upper score bound, endpoint density ratio, or monotonicity of P is
required. The construction also covers w=0 and a vanishing affine
score by either allowed order; the mark-zero set does not affect the
stable integral.

The Hilbert square triangle inequality then yields UCP5 with its
original source weight on the first segment and the actual translated
source weight on the second. Its coefficient is correct because the
intermediate point is the uphill endpoint, regardless of segment order.

## 2. Selection is removed before any variable change

The eligible block can depend on (z,w), and the uphill order can also
depend on these variables. The proof does NOT change variables through
that selected map. It first averages over a product of intervals with
fixed measure 1/256, then bounds the resulting selected expression by
the sum of the nonnegative expressions for both blocks and both orders.
This legitimately removes all selection indicators.

For each remaining fixed pair (s,t), the second source variable is
translated by a fixed linear function of w. For that fixed w the map
z->z+a is Lebesgue-measure preserving. After that translation, the
mark substitution w'=c w has

    |w|^(-d-sigma)dw=|c|^sigma |w'|^(-d-sigma)dw'.

Equivalently the joint transformation is block triangular and has
the expected scalar mark Jacobian; it introduces no additional source
Jacobian. The magnitude bound |c|<=8 puts all transformed marks inside
8R. Integrating the unused slope variable produces only fixed constants.
All surviving weights are the SAME original P evaluated at their new
source variable. This is exactly the claimed source-weighted energy.

The argument uses only nonnegative integrals and the Hilbert norm
inequality. Tonelli and integral localization cover infinite energies
and measurable Hilbert-valued u without a finite-dimensional assumption.
No assertion about a mark-diagonal evaluation follows from this fact.

## 3. Hard-cap scale, cap, and constants

Under S_h=diag(c h^(1+1/sigma),c h^(1/sigma)), let the normalized
source density be P_tilde(Z)=|det S_h|P(S_h Z). The source Jacobian
then cancels in every energy. The physical vertical mark substitution
w=c h^(1/sigma)W contributes c^(-sigma)h^(-1). The normalized WNC
Levy measure has the coefficient t_eff=a c^(-sigma), since ds=h dr
cancels the h^(-1) from its stable mark measure. Consequently

    E_vertical,physical = c^(-sigma)h^(-1) E_vertical,normalized,
    D_M = t_eff E_weighted_cone,normalized.

Their ratio is exactly 1/(a h), as in UCP7; there is no lost kinetic
age factor. For the birth row a nu, its additional a cancels that factor.

On the entire stated J, 1+s>=1/8. Hence the WNC weight is at least
8^(-m), and the cap is at least 8^(-1/sigma). The chosen
R0=8^(-1-1/sigma) gives 8R0=8^(-1/sigma), so EVERY path mark required
by UCP2 is allowed by the actual cap. Endpoints of these intervals
are harmless measure-zero boundaries.

HLC's mixture formula supplies only the lower log-Hessian bound,
which is precisely what UCP uses. Version 1.1 explicitly keeps
t_eff>=T0(d,sigma,m), C_m in that bound and in the exponential, and
does not introduce an unnecessary half-amplitude condition. Thus the
displayed 8^m is not misleadingly treated as the only m dependence.

## 4. Certified scope and remaining cost

This proves the comparison for a fixed small vertical core. The proof
does not compare all endpoint marks up to the maximal hard cap: their
two-segment path may require an unavailable larger mark. It also does
not convert a growing-power Bayes regret into a Hilbert square without
additional estimates, or supply a free large-m absorption constant.
Those limitations are stated in the candidate.

The result is a useful actual-prior improvement over arbitrary-prior
path comparisons, but no integrated native-current payment, full
endpoint comparison, communication theorem, or target resolution is
certified by this audit.
