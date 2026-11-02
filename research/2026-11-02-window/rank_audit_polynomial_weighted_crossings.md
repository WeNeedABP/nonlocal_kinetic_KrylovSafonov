# Independent audit: polynomial weighted crossing moments

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `root_polynomial_weighted_crossing_moments.md`, read in full.
Result: NO_GAP_FOUND in the explicitly bounded-jump, required-H^p-moment
scope. No ordinary graph trace was inferred.

The polynomial P_k=(v-v')(1+v^2+v'^2)^k has degree 2k+1. Its centered
second differences on the bounded mark ball are bounded by a constant
times (1+|v|+|v'|)^(2k-1)|mark|^2. The even row and finite second-mark
moment therefore pay the drift in PWM4 without differentiating the
row. Its drift integral and supremum have finite Lp norm under PWM1,
so subtracting the drift from P_k(V,V') gives a true H^p martingale.

The product with the bounded continuous finite-variation G_e(D) has
no cross variation. Its finite-variation term is exactly
g_e(D)(V-V')^2 F_k(V,V'), which is nonnegative. The remaining terms in
PWM5 are bounded endpoint, martingale-transform and drift terms in
Lp, uniformly in e. Thus PWM2 supplies actual uniform integrability.

The global path-velocity event E_B is only used as an indicator under
the original law. Its complement is paid by Holder and PWM2. At fixed
B the unweighted universal BPT estimate pays the small-W tube after
multiplication by the bounded F_k. Fixed positive speed cutoffs have
finitely many transverse meetings, with no velocity jump at a meeting
by the independent-copy annular compensation argument. Their weights
therefore converge by the deterministic time-to-D change of variable.
The stated order of cutoff removal is valid and avoids any assumed
polynomial BPT theorem.

Finally the polynomial secant bound follows by integrating eta' on
the interval between the two actual crossing velocities. It controls
the aggregate entropy flux by the weighted positive pressure measure.
The exact moment order in PWM1 is sufficient; a full stable law with
infinite such moments is not included. The last limitation paragraph
correctly keeps these incoming-velocity bounds distinct from a product
with the ordinary field u on a pressure carrier.
