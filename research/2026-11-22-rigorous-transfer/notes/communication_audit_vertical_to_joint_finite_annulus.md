# Independent audit of the finite-annulus vertical-to-joint reconstruction

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Source: `challenge_vertical_to_joint_finite_annulus_reconstruction.md`,
exact **f3cc11e7cdbff67366bd26da8b29af7d175b3178** (VFI35).
Outcome: **NO_GAP_FOUND in the stated conditional implication**.

The complete current source and the authoritative `docs/research/TARGET.md`
were read. This review reconstructs the self-contained proof in VFI35;
it is not a new audit of the historical VM25/VSI byte versions cited there.
The extra uniform vertical estimate remains an assumption throughout.

1. **Original tails and the pointwise source.** In the backward calendar
   convention the generator acting on f is `-Y+L_a`. Bounding the complete
   outer contribution before removing it gives the two signs in V3.
   The inner quadratic error tends to zero on the fixed classical compact.
   Both remaining annular extremals are continuous, so their a.e.
   inequalities extend pointwise. The Borel even bang-bang row can be
   constructed by finite-rate thinning; no rough infinite-activity
   martingale problem or density theorem is needed.

2. **Stable moments.** On every radial mark set source evenness gives
   zero compensator drift. Separating marks larger than u/2 and using the
   second moment of the remaining bounded-jump martingale proves V4,
   uniformly in both cutoffs. Integrating the tail gives every moment
   p<sigma. The integrated-velocity displacement is bounded by h times
   the velocity supremum, giving V5 with the stated exponent.

3. **Stopped characteristic comparison.** The source and both actual
   endpoints on survival stay in the enlarged classical patch. A true
   velocity exit costs at most 2M times its probability. The two one-sided
   Dynkin comparisons use different extremal laws, which is harmless
   because the subsequent estimates are uniform in that choice. The
   vertical endpoint error is `A h^(beta/sigma)` and the spatial one is
   `S_theta(R) h^(theta(1+1/sigma))`. These exponents agree exactly for
   theta=beta/(1+sigma). Sending the numerical inner error to zero does
   not require convergence of the controlled processes.

4. **Rectangle and absorption.** The velocity shift `(x_1-x_0)/h`
   makes the two earlier free positions identical. Two vertical costs
   and two characteristic costs give V8. The source exponent after
   division is `(sigma-beta)/(1+sigma)>0`. The two margin restrictions
   are satisfied by the declared power
   `(1+sigma)max(1,1/sigma)`. Its contribution to the large-distance
   seminorm is only `beta max(1,1/sigma)<1`; thus the loose exponent
   L=2+sigma dominates every margin loss. Choosing the interpolation
   coefficient below 2^(-L-1) makes the nested geometric series converge.
   The final classical seminorm is finite at each b<1 and disappears
   multiplied by the iteration coefficient; it is not a structural
   assumption or a final constant.

5. **Time increments and scope.** A spatial buffer and the now bounded
   spatial seminorm turn V6 into V10. The ballistic spatial displacement
   costs h^theta, and beta/sigma>theta, giving the asserted Euclidean
   exponent. All constants survive b increasing to one. The argument
   uses only an upper row bound for the moment step and retains the
   original global-in-velocity norm for the tail step.

The normalization warning in section 7 is correct: a uniform vertical
Holder estimate for all solutions would prove the target, whereas the
exclusion of same-x anchors only within an already joint-sharp family
does not provide that uniform estimate. The fixed interpolation constant
cannot be replaced by `1+O(beta)` without a separate argument. This audit
does not remove that gate or establish the missing vertical estimate.
