# Independent audit of killed velocity and actual phase-test time compactness

Date: 20 November 2026. Auditor: `/root/duality_bridge`.

Candidate read completely: KVC34,
`notes/challenge_killed_velocity_phase_test_time_compactness.md`,
exact Git blob **0d6ed1f763eed074e3edb7b51440e6dca69327f8**.
Relevant complete inputs already read: corrected FHC34
**4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82**, OHC34
**e38bb658a7c8500fd45cbc5ada16245785c23a00**, DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**, SPT34
**7c8ee5e27f5de05fdfca4a1d5bf7dc3017af0320**, and DMC34
**cfc4389ba53194cf308f75f9b524cd23f92099f4**. The positive-age
compact-shift kernel estimates are used in their stated TDP scope.

## Verdict

**NO_GAP_FOUND** in the declared finite-box, positive-observer-age
scope. The estimate is uniform in the finite auxiliary upper row.
It proves an averaged deterministic-time window modulus for the
actual changing phase posterior. It does not give an arbitrary
stopping-time modulus, an uncontrolled-rate initiation estimate,
or a uniform bound as the native source box expands.

## Reconstructed killed semimartingale

At a live source with velocity v, the actual killed velocity jump
is w for a surviving receiver and -v for a killed receiver. For
|w|>2V_* every receiver is killed. On the centered ball of radius
2V_*, the complete odd integral of w vanishes by increment
evenness. Subtracting the exiting part therefore gives exactly
K1, without integrating an unbounded receiving velocity against
the stable tail. Its magnitude is bounded by 3V_* times the
actual exit rate. The first-exit compensator integrates to the
probability of a jump exit. Continuous killing contributes one
additional bounded cemetery jump. This proves K3 and does not
modify any true receiver in a height or source identity.

The square identity for the bounded killed velocity has the
martingale bracket plus the nonnegative square of the continuous
killing jump. The cross variation is zero because that killing
has no simultaneous physical velocity jump. Consequently

    E[M]_T <= V_*^2+2V_* E TV(A) <=9V_*^2.

Localization and Fatou give this inequality before square
integrability is asserted. The resulting bracket bound then
justifies the ordinary L2 martingale and Doob estimates. No
first moment of an un-stopped stable velocity is needed.

For deterministic windows [t,t+h], Doob and Cauchy--Schwarz
give the coefficient 2 sqrt(T int E delta[M]); Fubini bounds the
last integral by h E[M]_T. Thus the displayed 6V_*sqrt(Th) is
correct. Drift-window variation and the single exit count cost
O(h). Killed position has bounded live speed and one bounded
cemetery jump, proving K7 with its stated factors.

## Actual posterior transfer

The compact-shift lower bound times the positive live mass gives
a common reference density below each actual output. The relative
kernel derivative bounds the difference of the two coupled live
outputs by their path displacement plus the true exit event.
Integrating the derivative of the quadratic posterior along the
segment between the two positive output pairs proves K10; the
lower bound remains valid on that entire segment. This also
pays any finite exit atom, without an infinitesimal replacement.

Backprojection is a contraction in the uniform norm. Taking
the time-window supremum before the deterministic-time integral
is justified by the pathwise window bounds in K6--7. Uniformity
over positive ages a in [e,H] permits the age integral for Phi;
the changing upper endpoint has width at most zeta h and the
test is bounded by one. These facts establish K11 for the full
wedge test, not merely for a frozen-density approximation.

Finally the actual marginal flow makes the window modulus a
deterministic time function. The compensator of a predictable
initiating channel of intensity at most rho_0 therefore bounds
its sum by rho_0 times K11. This is exactly K12. The initiating
rate restriction remains essential; replacing it by an arbitrary
U-rate clock would not follow from this proof.

## Remaining mathematical interface

KVC supplies a real repair of the phase-test temporal-freezing
obligation at bounded-rate initiations. Spatial excursions,
intermediate and balancing tree receivers, literal exits, and
the full source cost remain separate. Global dynamic optimality
or a valid receiving-node comparison is still required to turn
this estimate into a contact or communication theorem.
