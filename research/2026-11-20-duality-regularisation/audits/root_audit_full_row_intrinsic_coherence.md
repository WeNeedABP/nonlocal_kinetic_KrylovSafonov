# Independent audit of full-row scale coherence

Date: 20 November 2026. Reviewer: `/root`.
Audited source: FRC34,
`../notes/challenge_full_row_clock_intrinsic_coherence.md`,
exact **68700b114eb28019397005f0ab07a44b64f1de3d**.
Outcome: **NO GAP FOUND in the frozen full-row identity and its
unweighted logarithmic resolvent bound.**

The complete FRC source and the complete GTC Gaussian-tail clock
construction, exact **86fa7af3b306a4043b5df81885b1d35ffba045de**, were
read. Differentiation always keeps the measurable full increment row
k fixed; no derivative of its physical source dependence occurs.

The tail identity gives `B=(theta/Q)^a` and
`d log B/d log theta=a(1-m/B)`. Gaussian differentiation gives
`2theta m'/m=tr(J_orig,0-I)`. Removing the genuine common Gaussian
branch changes the covariance by exactly
`c[1-c_- Q/theta]I`, proving FRC7. Eliminating
`f=g+log(1-g'/a)` then gives FRC10 with the displayed negative
second derivative and positive killing term. All coefficients are
uniformly bounded because m and B lie in `[lambda,Lambda]`.

The lower linear bound on `1-exp(-g/a)` is correct on the full
bounded range of g. For the exponential convolution v, direct
distributional differentiation gives
`v''=kappa^2 v-j_+/A_min` and `|v'|<=kappa v`.
Consequently its image under `-A d^2/du^2+2d/du+mu` dominates j_+.
The bounded whole-line maximum principle applies using the stated
small growing barrier, so g<=v. Squaring uses the finite mass of
the exponential kernel. The change `d log Q/du=m/B` has both stated
structural bounds and proves FRC16 on the same frozen row.

The source correctly declines to integrate FRC16 directly against
the stable jump measure: its symmetric decay exponent can be less
than a. The later NWR result uses a different natural-measure
resolvent and supplies a valid weighted replacement; it is not a
consequence of pretending this exponential convolution is bounded
on that measure. Neither result by itself transfers an actual
Q-dependent operational test through the row resolvent.
