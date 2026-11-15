# Audit of the velocity-uniform natural small-scale maximal bound

Date: 2026-11-15 UTC. Auditor: `/root/spatial_trace`.

Candidate: `../notes/alternate_natural_small_scale_maximal_bound_uniform_in_velocity.md`,
NMO version 1, exact Git blob
`59ed9f40f7a93c23bfb906d97918acde30c1ba57`.

Verdict: **CHECKED / NO_GAP_FOUND**, at its stated small-displacement,
complete-natural-law scope. This audit does not assert a spatial trace
estimate, an exact-fiber dispersion bound, or resolution of the target.

## Exact input and law

I reopened NLA v2, Sections 4--5, especially NLA10--12 in
`../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
Its actual natural generator has row
`Q=q g(v+w)/g(v)` and the canonical drift displayed in NMO1.
The original multiplier q is increment-even; Q need not be even.
The proof retains the complete large-mark law and uses no derivative
of q or any independence between a receiver and its future residual.

For the Student ground, its bounded logarithmic gradient gives
`g(v+w)/g(v)<=C` and `|g(v+w)/g(v)-1|<=C|w|` on `|w|<=1`,
uniformly in v. The large-tail convolution estimate is also uniform.
For large v, split the receiver into `|v+w|<=|v|/2` and its
complement. In the first region, `|w|` is comparable with `|v|`,
and integrability of g bounds the integral divided by g(v).
In the complement, `g(v+w)<=C g(v)` and the tail measure outside
the unit ball is finite. Bounded v is immediate. The upper bound
on q therefore gives both assertions of NMO3, for every `r<=1`.

## Canonical truncation and conditional maximal inequality

The truncation identity NMO4 has the correct sign. Changing the
generator convention from compensation on the unit ball to
compensation on the ball of radius r subtracts
`int_(r<|w|<=1) w Q nu(dw)` from the drift. Substituting b_g
leaves the small integral of `w q(g-ratio-1)` and the annular
integral of `-w q`. The latter is zero by original evenness on
the fixed symmetric annulus. No conditionally convergent small
integral of `w q` is introduced: the remaining integrand is
bounded by `C|w|^2`, and is absolutely integrable for all
`0<sigma<2`. Thus `|b_r|<=C r^(2-sigma)` is uniform.

At a genuine stopping time S, the conditional expected number of
marks larger than r is at most `C u r^(-sigma)`. The stopped
small-mark martingale has conditional second moment at most
`C u r^(2-sigma)`, and the vector-valued L2 maximal inequality
has the same bound up to a structural constant. These statements
use predictable compensators on the actual continuation; they
do not condition a future good event into the compensator.

If `u<=c_0 r^sigma`, then the drift displacement is at most
`C c_0 r^2<=r/2` after choosing c_0, because `r<=1`.
On absence of larger marks, displacement greater than r then
requires the small martingale to exceed r/2. The two exceptional
probabilities are bounded by `C u r^(-sigma)`. For larger u,
increasing C makes this bound at least one. This proves NMO7
with the stated cap by one, for all admissible u.

Choose A sufficiently large that `C A^(-sigma)<=1/2`, and then
choose h_0 with `A h_0^(1/sigma)<=1`. Substitution
`r=A u^(1/sigma)` proves NMO8 without dependence on the initial
velocity, label, stopping history, or individual smoothness constants.
The exact identity `X_(S+u)-X_S-uV_S=int_0^u(V_(S+a)-V_S) da`
then proves NMO9 on the same event. Transport has no unrecorded
jump or drift term.

## Scope and remaining obligation

The restriction to displacement radii at most one is essential.
The actual natural law contains a fixed positive product-reset
rate. From an arbitrarily large starting velocity, a reset into
a fixed receiving ball makes an arbitrarily large jump with a
probability proportional to u. Thus no all-starting-velocity
extension `C u r^(-sigma)` for arbitrarily large r follows, and
NMO correctly disclaims it.

This lemma removes the compact-start dependence of the good
small-oscillation event in BSA and BSL. The receiving compacts
and spatial validity buffer must still be chosen for the fixed
source geometry. It does not bound the difference of one native
field at the ballistic and actual positions, even though these
positions are close. In particular the actual spatial root
increment in BSA10 / BSL10 remains unpaid.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
