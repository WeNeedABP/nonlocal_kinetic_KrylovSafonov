# Independent audit of SHC28 v1

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/material_short_step_strict_curvature_hinge_calibration.md.
Exact candidate blob: 6de2b4206e1e9ba0801605bfa8aa319a9457d04c.
Verdict: **NO_GAP_FOUND on the stated shrinking-interval actual-law scope.**

I read the full candidate and reconstructed its precise inputs from
NAC28 v2 and NDS28 v2. The interval shrinks with h; no fixed-horizon
native counterexample is being claimed.

## 1. Exact same-law chain rule

The underlying process remains NAC's full Cauchy baseline plus one
fixed nonnegative annular channel. Its bounded terminal Doob field
has b_q F_h=0. NDS gives the uniform complete paired bound
A_F<=C_F(h-t) and the material derivative bound C_T(h-t).

For either raw hinge argument r_i, the time-only barrier has no jump
increment and b_q r_i=C0(h-t). Smooth convex psi_zeta gives the
nonnegative paired remainder R_i, so the complete jump chain rule is
exactly
b_q a_i=psi_zeta'(r_i)C0(h-t)+(1/2) integral q R_i.
Moreover delta^2 r_i is plus or minus delta^2 F_h, which gives SHC4.

Taking C0>=lambda_* C_F/2 pays the first term of SHC4, while the
lower row lambda_* pays its remainder term with the displayed 1/2.
This proves the strict SHC5 coefficient. The argument is also valid
where psi'=0; then all paired curvature is nonnegative receiving
remainder. The smoothing parameter can tend to zero with h because
the calculation is at each fixed smooth field and does not require
a uniform second derivative of psi_zeta.

The two raw arguments sum to a strictly negative number. Thus the
bounded/disjoint support assertions hold for all senders and all
receivers, including full stable overshoots. The material derivative
bound follows directly from the bounded first derivative of psi.

## 2. Both-feature native budgets

For the original correct color, the deficit of the normalized hinge
is at most delta^(-1)(|F_h-I|+B_h+C zeta). NAC fidelity, the timed
shift and zeta=o(h^2) give SHC7.

The exact square chain rule for J=1-u0^2-u1^2 has nonpositive drift,
with both quadratic brackets retained. At the initial near-bit
state J<=2(1-u_I), so its expectation is O_delta(h^2).
This proves SHC8.

The increasing correct-feature drift is bounded by its initial
deficit. For the wrong feature, nonnegativity and disjointness give
its terminal expectation O_delta(h^2), which also bounds its expected
increasing drift. SHC5 therefore controls BOTH absolute paired
curvatures, not just the correct coordinate. SHC6 separately gives
the same h^2 integral scale for both absolute material derivatives.

## 3. Weighted observation and genuine entropy debit

On a correct-color path, 1-u_i^2<=2(1-u_i). On the other original
color, u_i^2<=u_i<=1-u_(1-i). Therefore the total variation distance
between the actual live squared-feature measures and the unchanged
original-color measures is O_delta(h^2). Positivity and unit mass
of the common fixed Cauchy convolution preserve this estimate.

The homogeneous binary conditional entropy has the stated
dimension-independent L1 modulus e(1+log(1/e)). One may complete
both subprobability arrays to probability arrays by placing missing
mass at one extra output atom with a fixed color, whose entropy is
zero, and apply the elementary common/remainder flag argument.
Only the color alphabet has size two; no output density floor or
finite output alphabet is required.

Thus the endpoint errors are O_delta(h^2 log(1/h))=o(h).
The actual NAC entropy debit is at least c h, so SHC12 follows for
small h. The observer is the same fixed Cauchy observer throughout;
nothing in this audit substitutes a Gaussian channel.

## 4. Exact conclusion

The construction supplies, simultaneously, the strict favorable
curvature drift, bounded disjoint native coordinates, the positive
square reservoir, and all listed O(h^2) native budgets. Its observed
entropy debit remains order h. Hence the asserted uniform short-step
linear payment, and any budget power greater than one half, fail
under those inputs alone.

The candidate correctly leaves a square-root bound, a fixed future
buffer, a scale-dependent clock and the full original macroscopic
problem open. No repair is needed.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
