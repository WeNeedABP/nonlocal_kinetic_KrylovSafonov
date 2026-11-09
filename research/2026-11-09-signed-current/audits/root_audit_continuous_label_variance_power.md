# Root audit of the continuous-label variance-power current

Date: 2026-11-09 UTC. Reviewer: `/root`.
Frozen source: VPC,
`notes/continuous_label_conditional_variance_power_current.md`,
blob `47870297bb9c6b4cdad701c096a51fc21c54a9dc`.

Verdict: **CHECKED for the frozen-label full current bound and the
stated exact live-label correction under its product-rule hypotheses.**
The correction is not bounded uniformly by the native budget here.
The reviewer requested that its favorable bracket sign be retained;
the author derived the additional mixed moment commutators.

Variance is concave under mixing probability laws. Composing with
the increasing concave power and taking the mass perspective gives
the finite-measure concavity and homogeneity in VPC1. Differentiating
mass, first moment and second moment gives exactly VPC2. Its constant
part is nonnegative, and integration returns P times (V+epsilon) to
the power p. The tangent domination in VPC3 therefore has the stated
orientation for every receiving measure, not just probability laws.

The independent-pair formula gives the displayed coefficient-tilt
variance comparison; the mean displacement is bounded by the tilted
second moment about the old mean. Adding epsilon preserves the
bounded variance ratio. Direct substitution of those moments into
the tangent loss gives 1+p(t-1+d)-t to the power p. Its nonnegativity
comes from concavity, and its upper bound is C p uniformly in the
label law and epsilon. The zero-variance case has t=1 and d=0.

Relative derivatives of each nonnegative conditional label measure
give relative derivatives of its pair-variance numerator and of its
mass. Thus the first two derivatives of V are bounded by V times
the stated copy scales. Centering the mean derivatives and applying
Cauchy--Schwarz gives the square-root-V bounds. For the tangent loss,
the terms in its second output derivative contain respectively
V squared times S to the power p-2, V cubed times S to the power p-3,
or V times S to the power p-1, multiplied by C p P/r squared.
Each is bounded by C p P S to the power p/r squared because V<=S.
The mixed mean terms have the same bounds. Relative measure comparison
along a short segment moves this calculation to the incoming label
measure without assuming a label density.

For the full tail, both receiving tangent losses dominate the entropy
of the same coefficient-tilted incoming measure. Their paired current
is therefore at most the incoming gain. The small-mark second
difference and the finite large-mark rate give exactly VPC12 for
all 0<sigma<2. The residual coefficient must remain strictly positive;
the source states that condition. Passing epsilon to zero in the
integrated upper inequality does not assign an absolute integral to
an unregularized negative term, and no such assignment is made.

I independently reconstructed the live-label correction from the
three moment equations. Beyond their frozen-label evolutions, m1
has sources mu b_F C and mu Gamma(F,C); m2 has sources
mu(2F b_F+Gamma_F)C and mu Gamma(F squared,C). The perspective
derivatives in those two moments are -2p h u and p h. Decreasing
physical time consequently gives the two negative drift/bracket
terms and the two mixed terms with precisely the signs in VPC13.
At p=1, h=1 and Gamma(F squared,C1)=0, which recovers the ordinary
variance formula and checks the convention.

The bracket contribution is favorable. The other terms are still
paired with current copied tests; replacing their singular weights
by an unweighted native L1 budget is not justified. Fixed positive
epsilon and copy floor make the stated bounded-test calculation
legal under the assumed classical/product identities. A clipped
stopped field requires its actual semimartingale and exit terms;
the source explicitly excludes an unproved ancient-limit derivative.

Finally, the zero identity fine face is a fixed-label observation
statement. It does not give a p-independent rate, does not identify
the fixed-Student native face, and does not pay VPC13. The binary
PFR/CPI tests remain applicable special cases. This is a genuine
continuous-label frozen-current extension, not a completed native
closing argument or a counterexample to the target.
