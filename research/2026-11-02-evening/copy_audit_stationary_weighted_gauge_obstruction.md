# Independent audit of the stationary weighted-gauge tradeoff

Date: 2026-11-03. Auditor: `/root/copy_current`.
Candidate: `trace_stationary_weighted_gauge_transport_obstruction.md`,
blob `c9cbd73cfa572ff0ea2b725223a443b3c0648380`.
Verdict: **NO_GAP_FOUND** for the elementary route-specific lemma.

The fixed-radius velocity jet bounds imply
P(D_M,w_0)>=1-alpha/4 for a w_0 depending only on the stated fixed
constants. Taking the alpha-th root gives the uniform lower bound
exp(-1/2); no M-dependent velocity radius is used. Homogeneity then
transfers the unit-shell outgoing bound exactly as

    r_M(D,W)^sigma W partial_D log r_M(D,W)<=J_T.

Equivalently partial_D(r_M^sigma)<=sigma J_T/W. Its integral from
D=0 to M^(-(1+sigma)), at the same fixed w_0, has a strictly positive
left side bounded below by exp(-sigma/2)-4^(-sigma). The stated
J_T>=c M^(1+sigma) follows with the displayed c. Absolute continuity
on positive closed D intervals and continuity at D=0 justify the
endpoint limit. No monotonicity of r_M in D is silently required.

The higher-dimensional directional restriction uses only the same
scalar hypotheses. The result does not place an extracted contact on
the unfavorable branch; nor does it cover one-sided curvature methods,
costs whose velocity comparison constant grows with M, or time-dependent
costs. Those exclusions and the actual contact/source normalization gate
are explicitly retained in the candidate. This audit does not elevate
the tradeoff to an obstruction for the target theorem.
