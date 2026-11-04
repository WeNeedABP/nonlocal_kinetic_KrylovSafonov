# Independent audit of the finite-core spatial receiver bridge

Date: 2026-11-04. Auditor: `/root/defect`.
Verdict: **NO_GAP_FOUND** in the stated conditional classical scope.

Exact candidate audited:
`counter_finite_core_spatial_receiver_bridge.md`,
Git blob `64fa3897c768e0f3b510e820bf6ec303ba5f4a6a`.

The complete candidate was read. I independently reconstructed its
receiver inequality, true receiving-tail estimate, velocity-restricted
common component, time integration and exponents. Its FCS, OJC and
UCT inputs are my own separately frozen arguments; this audit concerns
the new combination and does not replace their other independent
receipts. Communication2 is also auditing the candidate independently.

## 1. Actual population and coarse transfer

FCS provides the literal finite-core sign law Q^r and its common-feedback
law P^r. Their uncolored one-time marginals agree, while their colored
marginals need not. The coarse integrand
`int_(|w|>r)|delta_w^2 U(t,z)|nu(dw)` is deterministic, uncolored and
nonnegative. Thus its time integral transfers exactly by truncation,
Tonelli and equality of the one-time marginals. This justifies FSR4
on P^r without any likelihood or tagged occupation transfer.

The tagged fidelity on that same P^r is supplied separately by FCS's
raw source/Jensen argument. The candidate does not derive it by
equating tagged marginals. This separation is correct.

## 2. Exact paired receiving identity and finite core hole

For binary i, let `F=clip U`, `d=|F-i|=i+(1-2i)F`, and
`o=|U-F|`. At a receiver,
`|F'-i|<=i+(1-2i)U'+o'`. Even integration against J_R gives

\[
 \int J_R|F'-i|
 \le q_R(d+o)+\frac12\int J_R|\delta_w^2U|
                          +\int J_R o'.
\]

This is exactly FSR7 with the correct factor 1/2. In particular the
last term is a receiving overshoot, not an old source overshoot.

The ball receiver lower bound is also correct: for |y|<=R,
`J_R(y-v)>=c R^(-d-sigma)(1+|v|/R)^(-d-sigma)`.
Because binary absolute loss is linear in F, integrating over the
ball gives FSR6 for the common spatial average m_(alpha,R).

On the coarse marks J_R<=C nu. On the uncharged core, the clipped
range bounds the paired difference by a fixed constant plus the
three true overshoot terms. The phase moment pays those overshoots
uniformly for |w|<=1. Integrating the bounded density
`J_R<=C R^(-d-sigma)` over |w|<=r gives the finite hole
`C R^(-d-sigma)r^d`. Multiplying the receiver lower inequality by
R^sigma therefore produces exactly `(r/R)^d`. No divergent singular
core mass was inserted.

## 3. Growing receiving tail

After w=Ry, the finite receiver density is
`C R^(-sigma)(1+|y|)^(-d-sigma)`. The elementary inequality

\[
 2+|z+(0,Ry)|\le(2+|z|)R(1+|y|)
\]

splits the deterministic sharp range envelope into the source moment,
the factor `R^alpha`, and a y moment. The source beta moment pays its
logarithm uniformly. The y density has a uniformly finite alpha
moment with one logarithm for `alpha<=sigma/4`. Consequently the
candidate's full tail estimate

\[
 C\alpha R^{\alpha-\sigma}[1+\log(2+R)]
\]

is correct before normalizing the receiver. After multiplication by
R^sigma, it is at most `C alpha R^sigma`, uniformly in R>=1, since
`R^alpha(1+log(2+R))<=C_sigma R^sigma`. Thus FSR10 retains all
receiving tails and is uniform in r, R and small alpha as stated.

## 4. The one-jump component retains the necessary speed weight

OJC's spatial proof may retain the stronger independent remainder
event `sup|R_v|<=1/s`. Its probability is at least 1/2 at the same
small-time scale. It gives the old position remainder bound and also
bounds the terminal remainder velocity. The selected jump has size
at most C/s and the incoming velocity is in one fixed compact set.
Thus the actual component has terminal speed at most C_v/s.

The last-interval event is absence of POTENTIAL proposals, not merely
absence of accepted state-dependent jumps. Its conditional probability
is the fixed exponential `exp(-M_r s)`, independent of the prefix and
the additive channel. Therefore the common spatial component with
the stated velocity restriction is valid for each tag.

Choosing R=K/s makes the natural weight a_R bounded below on that
component. Although the velocity conditionals of the two colors may
differ, their spatial projections dominate the SAME submeasure.
This suffices for the binary spatial test lower bound in FSR13.
No full-phase overlap is needed.

## 5. Time integration and optimized displayed exponent

The candidate applies the component at every deterministic terminal
time in one fixed positive interval, then integrates in time. This
is essential and correct: FSR4 was an integrated curvature budget,
not an endpoint estimate.

With `s comparable to r^sigma` and `R comparable to r^(-sigma)`,
the exact comparison is

\[
 r^{-\sigma^2}\Delta_r+C r^{d(1+\sigma)}
                       \ge c r^{\sigma(1+\sigma)}.
\]

If d>sigma, the finite core hole can be absorbed at small r, giving
`Delta_r>=c r^(sigma+2sigma^2)`. This condition covers every d>=2
for 0<sigma<2. In d=1 OJC's full-phase gate is stronger, as the
candidate explicitly acknowledges.

## Scope of the verdict

This is a genuine stronger conditional gate on the SAME common law.
It retains FCS's classical/extended-generator interface, all true
sources and exits, the positive core response on Q^r itself, and
the normalized initial data. It neither pays that positive core
response nor licenses the argument directly on an unverified
continuous MRP limit. The unrestricted target remains unresolved.
