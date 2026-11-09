# Root audit of the exact first-source time interface

Date: 2026-11-09 UTC. Reviewer: `/root`.
Frozen source: STI,
`notes/exact_first_source_time_interface_before_propagation.md`,
blob `8cd4c6f32ddcb55411f24ea2b9b097aae60bff63`.

Verdict: **CHECKED for the bounded finite-time identity, the conditional
differential representation, and the displayed full commutator.**
No estimate for a propagated posterior test is established by this
audit. The reviewer and author independently identified the formal
commutator; the author supplied the unconditional finite-time form,
whose algebra and scope were independently reconstructed here.

The genuine finite source has gain operator J and removal intensity
kappa. Removing its gain from the full conservative generator gives
G-J: this is the sub-Markov evolution killed at the marked event.
It is not the conservative generator obtained by removing both the
gain and its loss. This distinction checks the first-event convention
and the later negative J-squared term.

Write zeta_s1=zeta_s0 K_s0,s1. Then the first term in STI3 is
zeta_s0 K_s0,s1 J Q_s1,t. The second is
zeta_s0 J Q_s0,s1 Q_s1,t. Their difference is exactly the claimed
finite intertwiner. Positivity and contraction of K and Q give its
norm bound 2 times the norm of kappa, on bounded measurable tests.
Neither this identity nor that bound supplies a modulus in s1-s0.
The tagged identity follows colorwise without changing the prior.

For the differential statement, differentiate zeta_r J F_r only
under the source's explicit backward-domain and integrability
hypotheses. The forward derivative of zeta is zeta(G-J), while
the backward derivative of F_r is -G F_r. Their sum is precisely
zeta([G,J]-J squared)F_r. The same product rule with the two evolution
operators proves STI6 under its stated common-core hypothesis.
Smoothness of a terminal copied test is not a substitute for these
hypotheses, and the source explicitly avoids that substitution.

For the transport commutator, T_v J differentiates the receiver
average with incoming velocity v, whereas J T_v differentiates it
with receiver velocity v'. Their difference is the first line of
STI7. For L_q J, the receiver average is independent of incoming v,
so the only incoming nonlocal action is L_q kappa. For J L_q, the
row is necessarily evaluated at v' before averaging. Finally J
squared equals kappa(v) times the fixed receiver average of kappa
times the receiver average of F. All four signs and rows agree.

Compact incoming kappa and the finite first moment of the fixed
faster Student pay the transport term on the stated legal core.
Its full stable collision terms use even second differences at
small marks and the bounded-test tail at large marks. No derivative
of q is taken. These are core bounds, not estimates for the rough
starting-state derivatives of the actual future propagator.

The distinction from SCW is material: SCW differentiates B_s C_tau,
whereas STI keeps Q_s,t before C_tau. In particular output score
bounds for C_tau cannot be moved through Q_s,t by either identity.
The suggested next estimate must retain that operator order, the
same actual posterior, its negative collision square, and the
native source energy. STI correctly leaves this estimate open.
