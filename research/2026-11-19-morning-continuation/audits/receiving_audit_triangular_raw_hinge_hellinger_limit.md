# Independent audit of THL32

Date: 19 November 2026 UTC. Reviewer: `/root/receiving`.
Target: `notes/native_triangular_raw_hinge_hellinger_limit.md`,
frozen blob `1542d61528aea33e707581a49ae033f849dd0dc0`.
Verdict: **NO_GAP_FOUND in the stated fixed-positive-age functional
limit and weighted-source identities**.

The complete initial source `835f7c4623eadcb6f6dc396a033dc306297d503d`
was read and Sections 1--6 reconstructed. The final revision adds the
explicit nonzero-mass premise for the Section 5 multipliers, requested
in this audit, and the root-requested warning that a limit conditional
weight is not automatically an original source-admissible field.
Both clarifications have been inspected. No generator convergence or
native current closure is included in this verdict.

## 1. The triangular losses and finite moment range

The live branch separation ensures that only the branch's own hinge
can be active at every permitted decision. Substituting
`a=delta/2+delta s/(2Q)` and
`W=i+(1-2i)alpha Y` gives THL4 exactly, including the one-half
normalization and sign of s. Its moment estimate uses only powers
through 2Q. The elementary product bound
`1+(M+a)/Q<=(1+M/Q)(1+a/Q)` gives the displayed exponential
prefactor e^(2M), while each binomial term is at most
`(2e C_m tau_+)^k`. The stated smallness more than suffices to sum
this finite geometric series.

The negative-height tail is uniformly small in the L1 cost by the
L2 cost bound and the second moment of Y^-. The positive-height tail
has the direct decaying exponential upper bound, including when the
positive part of its polynomial base vanishes. At no point is a
prelimit exponential moment of Y^- integrated. This is essential for
the actual stable-tail application.

## 2. Compactification and output convergence

Phase tightness and the compactified height line give a narrow
subsequence of the finite joint measures. The first negative-height
moment rules out mass at minus infinity. Plus infinity is permitted,
and its limiting weight is zero. Every fixed truncated negative
moment passes once n is large enough for that moment order. The
resulting all-order LIMIT moments imply the claimed small exponential
moment by the nonnegative power series; this does not imply the
inadmissible corresponding prelimit exponential assertion.

On compact heights and decisions the polynomial costs converge
uniformly. Multiplication by the bounded continuous translated K is
a legitimate weak test after cutoff. The two uniform height-tail
bounds remove the cutoff. Convexity gives compact-uniform convergence
in s from convergence on a dense set. Integrating K to one gives the
same convergence of total centered costs. Scheffe's lemma therefore
does give THL10 on the noncompact output space, including its output
tightness.

## 3. Actual minimizers and the real L1 risk

For two nonzero limiting weighted masses, positivity of K makes the
limiting candidate cost strictly convex and coercive at every output.
The two strict endpoint comparisons at a sufficiently large fixed
decision interval trap every finite-stage convex minimizer there.
Compact convergence then proves the claimed optimizer convergence;
the widening permitted interval contains this compact interval
eventually. If a limiting weighted mass is zero, the fixed-decision
limsup test followed by the appropriate infinite decision limit gives
zero minimum without requiring optimizer compactness in that case.

The real minima are dominated by their centered candidates. The latter
converge in L1, so their uniform integrability and tightness, together
with pointwise convergence, imply THL12. For the centered quadratic
regularizer, its nonconstant coefficient tending to zero gives the
same compact convergence. Its nonnegativity and zero value at the
center again dominate the REAL minimized loss by the real centered
cost. The regularizer's constant and evolution terms are not removed.

## 4. Exact weighted-source identities

With m_0,m_1>0 both observed densities are strictly positive. Jensen
under the probability K(y-z)dy gives
`F_i(z)^2<=int K(y-z)gamma_i(y)^2dy`; Tonelli then gives exactly
`int F_i^2 dnu_i<=m_(1-i)/4`. The first moment is H/2. The same
argument and Holder give THL15 with its stated mass powers. These
are estimates under nu_i, not under an unweighted live population.
Since the two output multipliers multiply to one-quarter, Cauchy--
Schwarz under the SAME observation gives THL16. The nonzero-mass
qualification avoids an undefined zero-times-infinity edge case.

For a separately specified smooth original amplitude, completing the
one physical receiver square gives THL17 directly. Expanding
`L_q(g^2 F)-2gF L_qg` gives the bracket in THL18; any unpaired
first-order compensation in F cancels by the even-row annulus
convention. The material derivative holds F fixed as explicitly
stated. Thus this is not a hidden physical derivative of a posterior.

For THL19 the concavity defect of sqrt(R_0 R_1), at a single mark,
is exactly one-half the old affinity times the square of the two
square-root density ratios. Symmetry moves the endpoint generator
through K, and the integrated translation generator of the affinity
is zero on a justified finite-current approximation. The positive
right side is otherwise defined by Tonelli. The source retains the
necessary signed-passage qualification.

## 5. Scope of the new limit

The compactified limit can be a genuine joint Young measure in
(z,Y). Its conditional exponential average is an amplitude in a
Radon--Nikodym representation, but it has not inherited an original
PDE, transport derivative, or true receiving value. The final source
now makes this distinction explicit before applying Section 6 to
separately specified smooth amplitudes. No physical generator, source,
true exit, or before-removal polynomial current is passed merely by
THL12. The source's retained joint-history obligation is therefore real
and correctly identified.
