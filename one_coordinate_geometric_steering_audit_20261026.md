# Independent auxiliary audit: one-coordinate supergeometric steering

Date: 2026-10-26. Reviewer: `/root/clock_variance/receiving_energy`.

```text
CANDIDATE_VERSION:
  one_coordinate_geometric_steering_20261026.md
  Git blob 0d7cdbfeb77664d6d9e3ed111b870007e93ef84b
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate agent review requested by /root and the source author.
  Complete OCG1--OCG8 read and all load-bearing estimates reconstructed.
  Complete SRE/BCE sources had been read for the preceding auxiliary audits.
  Reviewer did not author this construction. This is not a fresh-context
  full-target audit or formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked all-dimensional full-noise actual-law near-meeting, fixed positive
  observation age, one controlled coordinate, logarithmic entropy, actual
  unchanged-coordinate energy, common-U value separation, and cutoff rules.
  Not supplied: existence/uniqueness of arbitrary measurable-kernel laws;
  completion of PDE approximation/source consistency; a vanishing spatial
  upper comparison on these records; the full target Holder estimate.
VERDICT: NO_GAP_FOUND
ISSUES:
  No material gap found within the stated actual-law scope. Formula OCG7.1
  is read for 0<delta<1; the delta=0 endpoint follows separately from zero
  nonnegative reference expectation and absolute continuity, or by a limit.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  Stage-local original small-jump martingales use thresholds e_k adapted
  to r_k. On their good events, matching the ACTUAL V_1 at the reset leaves
  relative velocity error at most 5e_k. The error displacement is then
  (5/16)r_(k+1), while stage failure probabilities sum uniformly. The
  supergeometric logarithms sum to O(log(1/l)), and coordinate 1 retains
  direct original-generator optional-stopping and square identities under Q.
SOURCE_AND_HYPOTHESIS_CHECKS:
  single_reset_entropy_transfer_20261025c.md
    f2782d2082174433c74d4e4fdb1929b94e0d34d4
  bounded_count_reset_entropy_20261025c.md
    00871b98ef8ed86fbf0901ec992a04019fa47051
  The exact target was read in checkpoint.md. OCG preserves its kernel
  class but is an auxiliary controlled-law result, not its resolution.
```

## 1. Structural choices and the deterministic age

All four inequalities defining r_0 admit a positive structural choice.
The condition r_0^beta<=1/4 implies r_(k+1)<=r_k/4 and e_k<=e/2.
Therefore the infinite deterministic sum defining G converges, with
32r_0<=G<=128r_0/3. The finite steering schedule plus its initial tail
wait sums to exactly that same G for every l. The least-index choice
gives r_n<=l/4<r_(n-1), and

    t_0<=128r_n/3<=32l/3<=r_0/24.

Also T_star=65r_0<=1/8, and G+l/4<T_star. This verifies that the
observation age is fixed and positive and the physical clock stays in
the equation's interior comparison interval.

## 2. Global and stage-local noise are different, compatible estimates

For a deterministic interval and threshold a, the two-coordinate original
jump-tail cost is 2Lambda c_d D a^(-sigma)/sigma. Each vector small-jump
martingale has bracket trace at most Lambda c_d D a^(2-sigma)/(2-sigma).
Applying the L2 maximal inequality to its norm, then summing both
coordinates, produces exactly the 8/(2-sigma) term in C_base. These
inequalities hold for predictable controlled coefficients and for stopped
martingales; no new independence assumption is used.

At the global threshold e the failure cost is at most 1/16. On this
event the unchanged coordinate has |V_1|<=1/2+e, and the reset coordinate
has |V_0|<=2/3+3e. Including a hypothetical stopping jump in the same
decomposition contradicts a first velocity exit; integrating these
bounds likewise precludes a spatial exit. Thus complete stage windows
remain available on the global good event.

At threshold e_k=c r_k^beta on the whole kth stage, its failure cost is

    32 C_base r_k e_k^(-sigma)
       =32 C_base c^(-sigma) sqrt(r_k).

Since the square roots decrease at least geometrically by 1/2, the sum
over all stages is at most 64 C_base c^(-sigma)sqrt(r_0)<=1/16.
These are estimates for martingale increments relative to each stage's
deterministic start, not an incorrectly accumulated global small-noise
bound at an ever smaller threshold. Reset jumps are excluded throughout
from the original martingales.

Clock failures sum to at most sum 2^(-k-5)<=1/16. Independent proposal
clocks can exist on the full deterministic windows; on the global good
event they are effective. A union bound of these three failure families
gives probability at least 13/16, uniformly in the finite stage count.

## 3. Actual-state feedback gives full-vector contraction

The initial wait changes the relative position by at most 2t_0, giving
|Y(t_0)|<=7r_0/12. Assuming |Y(t_k)|<=r_k, the reset occurs within r_k,
so |Y(theta)|<=3r_k. There remain at least 31r_k. Hence the inner
feedback has norm at most 3/31<1/8, and the outer center has norm
less than 1/2+e+1/8<2/3. Both clippings are inactive on the good event.
They still guarantee admissible marks on bad paths. The receiving center
is predictable by using continuous positions and V_1(theta-).

Added proposal jumps can be realized without simultaneous original jumps.
The actual reset therefore sets W(theta)=b+zeta. Each stage-local
martingale stays within e_k of its stage-start value; its increment from
the random reset time to any later time in that stage is at most 2e_k.
The two original increments and receiving offset yield |W-b|<=5e_k.
The backward transport sign is correct: Y'=-W, and b equals Y(theta)
divided by the remaining time. Its deterministic displacement cancels
that actual Y exactly. The residual displacement is at most

    5e_k(32r_k)=160c r_k^(1+beta)=(5/16)r_(k+1).

This proves full Euclidean contraction in every dimension. At G the
distance is at most l/4; the global bound |W|<2 keeps it below l over
the final interval of length l/4. The first-tag Cox identity relative
to R_l then gives the stated success probability. It uses no crossing
moment or local-time argument.

## 4. Entropy is logarithmic despite the growing number of resets

Bounded source and receiving velocities and the original lower kernel
bound imply M_k<=C(k+5)r_k^(-1-beta d). With A=log(1/r_0),
log(1/r_k)=A(1+beta)^k, and the finite geometric sum is at most
((1+beta)/beta)log(1/r_(n-1))<((1+beta)/beta)log(4/l).
The sums of constants and log(k+5) are bounded by a structural multiple
of that exponential sum. Adding the final log(1+C/l) proves OCG6.1.

Each l defines a finite number of finite-rate, sequential one-tag stages,
so SRE/BCE is applied only finitely. The source expressly avoids claiming
a limiting infinite-reset law. Its interval-rescaling mark construction
preserves the controlled state law and the compatible reference path
space, rather than inferring uniqueness from compensators.

## 5. The unchanged coordinate removes every count loss from its energy

The bounded endpoint gap under the original reference has expectation
at most delta for any legitimate pair/mark stopping time. The entropy
variational inequality gives OCG7.1 directly, without a maximal-gap
factor. Under Q_l, coordinate 1 has exactly its original generator in
the enlarged filtration. First-coordinate predictable controls reveal no
future noise. Optional stopping gives its terminal high-gap expectation
at most delta. Its original square identity yields

    E_Q integral Gamma_(K_1)(f)
       <=E_Q g_1(tau)^2+2eta T_star
       <=epsilon+3eta T_star<=3delta.

No tagged square differences occur for this coordinate. The final
receiving density is bounded by C K_1 on the bounded ranges, and its
hazard is at most kappa/l. The exact marked compensator therefore pays
the same actual U at X_1 with squared error Cdelta/l. The first-coordinate
incoming gap and second-coordinate actual gap cost b_l and delta;
Cauchy--Schwarz then gives precisely OCG7.4.

If log(1/l)=o(log(1/delta)), the entropy error vanishes and delta/l also
tends to zero. The proposed exp(-sqrt(log(1/delta))) width satisfies
both requirements. This is an actual-value comparison with the stated
positive lower bound; it does not identify the two positions.

## 6. Microscopic exclusions and remaining scope

The smallest preliminary receiving radius is e_(n-1). Choosing the
microscopic cutoff at most one quarter of it removes at most 4^(-d)
of every translated uniform receiving density. Renormalization has a
uniform factor and changes neither landing support nor total stage rate.
The same contraction and clock estimates follow. Excluding both final
source balls makes the final common mark admissible for both cutoff
energy kernels; sufficiently small cutoff gives density at most twice H.
Original quadratic-variation and jump-tail upper estimates only improve.

The order of choosing l before the microscopic cutoff is explicit, and
the actual generator error is retained in eta. Those statements do not
silently prove a convergence or martingale-problem theorem. The final
load-bearing open step is still a vanishing upper bound on the same
successful record's signed spatial action. This audit supplies no such
bound and makes no full-target claim.
