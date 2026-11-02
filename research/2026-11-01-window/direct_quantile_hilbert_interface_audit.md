# Independent audit of the quantile Hilbert interface

Date: 2026-11-02. Auditor: `/root/direct_route`.
Source: `carrier_packing_quantile_hilbert_interface.md`, read in full.
Verdict: PASS QHI1--5 in their stated bounded-jump finite-moment scope.

The actual coupling bound gives metric absolute continuity of the
quantile curve with L2 metric derivative bounded by (E|V_t|^2)^(1/2).
The Hilbert derivative therefore exists in L2 in time. Testing against
phi'(Q_t) identifies it with the actual barycenter: if their difference
annihilates all such tests, its signed pushforward by Q_t has zero
distributional derivative and finite mass on R, hence is zero. Since
non-atomicity makes Q_t injective, this proves the identification without
an unproved density assertion about a specially chosen test family.

Uniform convergence of cumulative distributions to a continuous limit
and continuity of actual X give convergence of the ranks in probability.
Their exact common uniform marginal pays the L2 approximation in QHI4;
there is no unjustified continuity assumption on the Borel graph field.
Conditional Jensen then proves strong L2 continuity at each actual
monokinetic time. At exceptional non-graph times only weak continuity
has been proved, exactly as the source says.

For the normal cone, the primitive p of an L2 normal is continuous,
nonnegative, vanishes at both endpoints, and satisfies integral p dQ=0.
The integration by parts also works for unbounded Q in L2: near zero,
|p(m)|<=sqrt(m)||n||_(L2(0,m)), while sqrt(m)|Q(m)| remains bounded
for monotone Q in L2; hence p(m)Q(m)->0. The other endpoint is identical.
Strict increase makes dQ charge every open interval. A nonzero continuous
nonnegative p would be positive on an interval and contradict the zero
integral. Thus the Hilbert normal is exactly zero.

The ordinary-a.e. condition Q_m=0 on a rough pressure support does not
supply this complementarity with the full Stieltjes measure dQ, and a
mass derivative of a measure is not an L2 force. The source correctly
leaves both the force regularity and the normal-cone identification as
unpaid premises. No Hilbert work chain rule, energy conservation, or
exclusion of the arbitrary Borel graph follows from QHI alone.
