# Independent audit: future-path decoding and actual endpoint moments

Date: 16 November 2026 UTC. Reviewer: /root.

Frozen target: `../notes/challenge_future_increment_receiver_decoding_and_actual_endpoint_moments.md`,
FIM v1, Git blob **7c351400ecccdc8cf876565912d9fb026254db9b**.

Verdict: **NO_GAP_FOUND in FIM1--14 and the stated sufficient FIM15
interface.** I read the complete frozen candidate and checked its
construction, observation order, selected-mark event, and matrix estimate.
This is a written mathematical review, not formal verification. The
separately cited CAO adjoint theorem is not re-audited here.

## Full-tail law and receiver decoding

The inverse clock C(u)=integral_0^u 1/a(v_*+L_z) dz is globally continuous
and increasing, with deterministic two-sided linear bounds. Standard
time change of the displayed stable martingales gives exactly the
physical compensator a(V_-)nu(dw)dt. Symmetric annulus compensation
remains zero. This explicit law retains every original large mark and
the integrated position X. A separately sampled product receiver is
legitimate; no arbitrary measurable-row existence theorem is assumed.

For the dyadic annulus count, conditional second moments of its
compensated martingale are bounded by c_n Lambda T. Doob's inequality
therefore gives FIM5. The reciprocals of c_n are summable; independence
between annular counts is unnecessary for the Borel--Cantelli argument.
The resulting uniform limit A(t) is measurable from the increment path,
which observes jumps but not the original receiver. Right continuity of
V and continuity and injectivity of a identify A'_+(0)=a(V_*). Taking
the annular limit first at each fixed h, and only then h down to zero,
gives a single Borel decoder on every stated fixed positive-age strip.

Consequently the receiver conditional on that whole future increment
path is Dirac. This rules out a uniform diffuse receiver minorization
after such conditioning. It does not identify the receiver from the
endpoint X, nor does it give degeneracy of the endpoint moment matrix.
The inherited GFE activity-count mechanism is explicitly credited; the
new statement is its full-tail, genuine-random-receiver consequence.

## The finite-channel event uses incoming compensation

The retained initial compact has positive mass. The full maximal bound
gives a compact prefix with probability at least 7/8. On the last short
interval, the selected density can be chosen strictly positive and
constant over each fixed receiving-mark ball: departures are gated in
a compact set, so the original full stable lower bound has a positive
minimum there. This gives a finite constant selected rate while live.

Before the first selected mark the gate-exit probability is at most
1/8. The probability of an earlier selected mark is at most its bounded
rate times elapsed time, also at most 1/8 after the chosen reduction.
Thus first-event compensation gives the stated positive lower bound
on the selected event. It includes a selected jump that leaves the
departure gate, since its label uses the pre-jump state. Only after the
actual receiving history is reached is the full conditional maximal
estimate applied to the remaining time. Its success probability is
uniformly at least 7/8. This order avoids subtracting an unconditional
error from a possibly very small selected-event probability.

The receiving error 1/16 plus the subsequent 1/8 is smaller than the
endpoint interval radius 1/4. The whole event stays in one fixed compact.
The same constants work throughout the fixed old-age interval. Neither
future survival nor a changed future law has entered the compensator.

## Actual endpoint moment inequality

For the particular position-independent row, the whole velocity path is
independent of the original spatial birth variable. Conditioning on that
path therefore translates the genuine birth density f by the actual
integrated displacement. It does not preserve the receiver distribution
while changing a path. This proves the density formulas FIM11 and the
global upper bound p<=F_*.

The assumed spatial plateau covers every displacement on the two
selected events. Each event has the stated positive probability and
places V_T in its own compact interval. The Gaussian weight is bounded
below there. For any vector z, the infima of (z_0+z_1 v)^2 over those
two intervals are attained; their minimizing velocities are separated
by at least 3/2. The Gram determinant/trace bound in FIM13 then gives
a uniform positive multiple of |z|^2. Dividing the resulting matrix
lower bound by the actual upper spatial density F_* is valid. The
same argument covers the explicit mixture-of-births and bounded
positive endpoint-ground variants, with their stated constants.

This is a sufficient source class, not the native arbitrary-source
theorem. A singular spatial birth measure has no assumed plateau or
bounded density, and a position-dependent row need not leave its future
velocity path independent of that birth position. FIM15 accurately
states a sufficient comparison on *every Borel subset* of an open
old-source region. Unconditional endpoint cone mass alone does not
give that domination. No counterexample to FIM15 or to Target v1 is
proved by the future-path observation obstruction.

