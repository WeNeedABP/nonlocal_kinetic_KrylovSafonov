# Root audit of fixed-gap spatial rewards and fresh-source pressure sharpness

Date: 2026-11-17 UTC. Reviewer: /root.
RFP26 v2 candidate:
notes/challenge_fixed_gap_spatial_reward_and_source_pressure_sharpness.md,
blob f67e67480d9e9815382e05c13ab6a86faa0cd997.
Preserved v1: 5624e72c0f8a2696339923381add1ea96ef8536c.
Verdict: NO_GAP_FOUND in the literal-source, remote-spatial-payoff,
one-color calibration. No target or two-color counterexample is certified.

Root read the complete v1, all v2 additions and the stable-reference
clarification. NLA, NML and PWW were already read in full.
The same q=1 natural row, true product source and fixed source/reward
time separation are retained.

## Actual lower and upper probabilities

For t in [1/2,1] and the fixed terminal time 2, velocities in a ball
of radius cD around 2D e_1/(2-t) have eta mass comparable to
D^(-d-2sigma). Its kth-weighted mass is comparable to D^(k-d-2sigma).
On a fixed compact parent-X event, their ballistic endpoints lie
inside the remote reward plateau.

The original additive stable path stays within a small c_1 D
velocity tube with probability at least one half for large D.
On that tube, the actual ground-transform density has a fixed
positive lower bound: starting and ending velocities both have
size comparable to D, and the ground potential is uniformly bounded.
Thus the true natural harmonic field is bounded below by a positive
constant on the specified product region.

Conversely the remote reward requires either a remote old parent X
or a large supremum of the fresh actual velocity path. The inherited
sharp NML tail pays both at D^(-P_*), P_*=d+2sigma.
At the literal source, parent X and the fresh eta velocity are
independent. This pays the weighted old-parent event by its finite
eta kth moment; the fresh-path event is paid by tail integration of
the SAME actual supremum. The restriction 0<k<P_* is retained.

## Exact observation and pressure

A fixed-width positive Student observation has output mass bounded
below on a fixed output ball, using the same compact parent mass.
Its bounded kernel bounds the source posterior mean there by
C D^(-P_*). On the compact-parent/large-velocity/output-ball region,
the harmonic field therefore differs from that mean by a fixed
positive amount. This proves the risk and pressure lower bounds.

The risk upper bound uses U^2<=U. The weighted pressure upper bound
splits into the U^2 term, paid by the preceding weighted reward bound,
and the posterior-mean square term. Only at this true product source
may V be separated from Y; its finite eta moment then pays that term.
The source velocity mean is zero by symmetry of eta, so the k=2
centered-pressure interpretation is valid when P_*>2.

Accordingly delta and raw source risk are both comparable to D^(-P_*),
whereas kth weighted pressure is comparable to D^(k-P_*).
Their ratio grows like D^k. This is an actual source estimate with
a fixed future time gap, not an ordinary positive-age posterior
estimate or a change of incoming law.

## Time-averaged reward and work

For the added reward 10 int_2^(2.1) Phi(X_s/D)ds, the central velocity
2D e_1/(2.05-t) puts every normalized ballistic endpoint within
2(0.05/1.05)<0.096 of 2e_1. The fixed plateau radius 1/4 leaves room
for the small velocity ball, the stable tube and compact X/D.
The same ground likelihood is taken up to 2.1. The upper bound
uses the same fixed-horizon actual supremum. Thus every displayed
pressure/fidelity comparison survives.

Before the reward begins, its conditional expectation is a bounded
martingale. Across the reward interval, the accumulated reward plus
remaining conditional reward is the correct bounded martingale.
The note states this distinction explicitly. Its expected jump
work is at most the small terminal/total reward expectation.
Fixed polynomial count weights still give vanishing work through
the separately proved bounded-martingale bracket and count estimates;
no linear counted rate or instantaneous fresh Gamma trace is claimed.

## Exact limit of the calibration

The spatial payoff moves to distance and scale D. The only color is
I=0, and there is no positive two-color coarse face. Both facts are
explicit. Thus the example defeats a generic linear fresh-source
pressure bound based only on these one-color fixed-gap assumptions.
It says nothing against an estimate requiring the missing native
two-color structure, another fixed spatial reward geometry, or the
unchanged ordinary signed-current gate.

Internal written mathematical audit, not formal verification or
external expert certification.
