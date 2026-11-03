# Independent audit of the additive spatial exponent ceiling

Date: 3 November 2026. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND.**

Read completely:
`root_additive_spatial_exponent_sharpness.md` (ASX),
blob `f3167edc3368add0b492277575cdf33febbdbea9`.

The family uses one fixed coefficient \(k_0\in[\lambda,\Lambda]\)
and
\[
 f_r(t,x,v)=r^\sigma\chi(v/r)
                 \cos(x_1/r^{1+\sigma}).
\]
It is smooth, bounded on the entire required exterior velocity
domain, and independent of time. The two derivative computations
are exact:
\[
 v\cdot\nabla_x f_r
   =-(v_1/r)\chi(v/r)\sin(x_1/r^{1+\sigma}),
 \qquad
 L_{k_0}f_r
   =k_0(L_1\chi)(v/r)\cos(x_1/r^{1+\sigma}).
\]
The first expression is uniformly bounded by compact support of
\(\chi\); the second is uniformly bounded by the absolutely
convergent small-mark second-difference/large-mark tail split.
Thus the forcing defined by the exact equation is uniformly
bounded, with every structural parameter and the kernel fixed.

At \(t=3/4,v=0\), the two interior positions \(0\) and
\(\pi r^{1+\sigma}e_1\) have function difference \(2r^\sigma\).
Their quotient at exponent \(\alpha\) is exactly
\(2\pi^{-\alpha}r^{\sigma-\alpha(1+\sigma)}\), which diverges
precisely when \(\alpha>\sigma/(1+\sigma)\). The exterior norm
does not diverge. Therefore no estimate of the target's stated
bounded-forcing form can have a larger exponent, even for this
fixed additive row.

The argument is in all dimensions, with no change of
ellipticity tuple, and its time and velocity points lie inside
the required target cylinder. The convention for exponents
above one is handled correctly by embedding into any intermediate
subunit exponent. The construction does not refute the original
request for SOME positive exponent and does not show failure at
the endpoint. It proves the claimed upper ceiling exactly.

