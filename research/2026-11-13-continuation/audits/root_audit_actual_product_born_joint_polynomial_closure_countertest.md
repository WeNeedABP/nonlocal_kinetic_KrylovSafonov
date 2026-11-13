# Root audit of the actual-law polynomial closure countertest

Date: 2026-11-13 UTC. Reviewer: /root.
Source: JPC v1, 098631a6c39c051cf603f034cb559b58207c0939.
Verdict: **NO_GAP_FOUND in the stated auxiliary calibration**.
The reviewer supplied the scaled-reproducer lemma and now checks its use,
the independently constructed actual-law lower bound, and all scope limits.

## Scaled-reproducer argument

For w bounded below by a polynomial times exp(-C|z|^beta), beta<1, the
Gevrey kernel psi_B with beta<gamma<1 has finite reciprocal-weight L2 norms
for each fixed positive B, uniformly over compact translates. All
polynomials reproduce under convolution with psi_B. Weighted L2 convergence
of polynomials consequently implies local uniform convergence to a continuous
representative of the limit, for each fixed B. Positivity of w identifies
this representative almost everywhere and transfers any essential bound
to a global bound.

Passing to the limit first at fixed B gives F=F*psi_B. Hence
||grad F||infinity <= B ||F||infinity ||grad psi||1. Taking B down to zero
proves that every bounded member of the polynomial closure is constant.
No uniform-in-B reciprocal-weight bound was used. The order of limits is
essential and correct.

## Full stable continuation

The constant original even stable row is admissible. The bit is independent
of the Student birth velocity and the two birth positions are compact.
For the uncolored law, the three disjoint large-jump time intervals are
separated. Conditional on the actual event of one jump in each and no other
large jumps, the remaining compensated small process has a positive
probability of bounded maximal size. Initial velocities can also be
restricted to a bounded event of positive probability.

The affine map (w1,w2) to terminal (x,v) has determinant
|a1-a2|^n bounded away from zero. With w3 in a unit ball around a sufficiently
large fixed multiple of (1+|x|+|v|)e1, the coefficients of w3 in both solved
marks are nonzero and uniformly separated from zero. All three mark sizes
are between structural multiples of that radius and exceed one.
The product of their genuine stable densities therefore gives a polynomial
lower component everywhere. Complementary paths are retained in the full
law; this is only a lower-component calculation.

## Observation and nonconstant posterior

Restricting v near d and x within O(epsilon) of f-tau v in the exact
Gaussian/receiver convolution gives the stated subexponential lower bound
for the weighted joint observation. The Gaussian height cancels the
restricted x volume, so the claimed uniformity for bounded positive
epsilon is valid. All joint moments follow from the two endpoint weights.

The posterior is the ratio of the two translates of the positive,
integrable unweighted kernel K; the common h(f) cancels exactly. If this
ratio were constant, integration would force the proportionality factor
to be one. K would then be periodic in a nonzero spatial direction,
incompatible with its positivity and integrability. Thus the posterior is
bounded and nonconstant, and its distance to the closed polynomial subspace
is strictly positive.

This verifies an ACTUAL product-born full-tail calibration. It does not
supply the project's common near-bit profile with errors tending to zero.
No uniform positive defect in an arbitrary native countersequence is
asserted. The exact target remains unresolved.
