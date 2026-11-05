# Independent auxiliary audit: fixed-age scalar crossing

Date: 2026-10-26. Reviewer: `/root/clock_variance/receiving_energy`.

```text
CANDIDATE_VERSION:
  crossing_geometry_20261026.md
  Git blob 2e834bee3e38b349695704c1b90e74898248dcb0
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate agent review requested by /root; complete frozen candidate,
  complete SRE and BCE sources, and exact checkpoint target inspected.
  This reviewer authored the unrelated receiving-energy snapshot diagnostic.
  This is not a fresh-context full-target audit or formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked CG1--CG7 as a d=1 actual-law auxiliary lemma: three preliminary
  finite-rate stages; all original jumps retained; fixed positive gate;
  uniform final-strip success; entropy and common-U energy compatibility;
  symmetric microscopic cutoff exclusions.
  Not checked or asserted: existence/uniqueness of the full measurable-kernel
  martingale problem; PDE approximation/source consistency; record translation
  regularity; all-dimensional position matching; target Holder resolution.
VERDICT: NO_GAP_FOUND
ISSUES:
  No material gap found within the stated scope. The actual-law construction
  and PDE source consistency are explicit hypotheses/interfaces, not supplied
  conclusions. See the construction clarification below.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  The positive crossing event is measured under the preliminary law R;
  the final first-tag success is then exactly a Cox killing integral against
  R. Entropy is compared under a compatible auxiliary marking, with only
  finitely many sequential tag stages. The two constructions can represent
  the same controlled Q law without a uniqueness assumption.
SOURCE_AND_HYPOTHESIS_CHECKS:
  single_reset_entropy_transfer_20261025c.md
    f2782d2082174433c74d4e4fdb1929b94e0d34d4
  bounded_count_reset_entropy_20261025c.md
    00871b98ef8ed86fbf0901ec992a04019fa47051
  Exact target read in checkpoint.md; its requirement is all d>=1,
  all admissible kernels, bounded classical solutions and bounded source.
  CG is explicitly only a scalar controlled-law auxiliary result.
```

## 1. Noise event and domain stopping

For each coordinate, the original |w|>e jump rate is at most
2 Lambda e^(-sigma)/sigma, and the compensated |w|<=e bracket rate is
at most 2 Lambda e^(2-sigma)/(2-sigma). Summing the big-jump probabilities
over two coordinates costs 4 Lambda T e^(-sigma)/sigma. Doob's L2
maximal inequality costs at most 8 Lambda T e^(-sigma)/(2-sigma) per
coordinate. Their sum is exactly the displayed C_noise T.

The symmetric compensation drift vanishes on every retained annulus. Thus,
on the no-big-jump event, a coordinate after its latest reset at theta is
u+M(r)-M(theta). The bound sup|M|<=e gives an increment of size at most
2e; together with reset supports this yields |V|<=a+3e=35/64. Before its
first reset, the sharper bound is 1/2+e. Including a stopping jump in the
stopped martingale makes a hypothetical first velocity exit incompatible
with these strict bounds. Integrating the velocity bound keeps position
strictly inside B_(3/4); physical time stays at least 3/8. There is no
conditioning on an infinite-activity no-jump event.

Independent proposal clocks may be carried on the complete deterministic
stage intervals, even if an actual path would already be stopped. Each
fails with probability exp(-qh)=1/24. On E_noise no stopping occurs, so
every first proposal is effective. No independence between E_noise and
the proposal-event successes is required: the two union bounds give
R(E_good)>=1-1/8-1/8=3/4.

## 2. Deterministic geometry, including numerical margins

After stages 1 and 2, coordinate 1 has |V_1|<=3/64, and coordinate 0
lies within 3/64 of -1/2. Thus W lies in [-19/32,-13/32]. After stage 3
it lies in [13/32,19/32]. During the switch interval its absolute value
is at most 19/32, and during the initial interval the global bound is
35/32. These values reconstruct all the displayed displacement margins:

    lower Y(13h)/h = -1/8-70/32+130/32-19/32 =37/32,
    upper Y(13h)/h = 1/8+70/32+209/32 =283/32,
    upper Y(40h)/h =283/32-351/32 =-17/8.

For every l<=h the whole strip [-l,l] is consequently crossed after
the deterministic gate 13h. Although W has jumps, it stays between two
strictly positive constants after the gate. The integral Y is therefore
absolutely continuous and bi-Lipschitz there; the one-dimensional inverse
change of variables used in CG4 is valid.

## 3. Cox success is a direct event estimate

The integrated hazard A_l is defined on the unmodified preliminary path
R after the gate, not on a path stopped at an auxiliary reference tag.
On E_good, coarea gives A_l>=kappa c_p. This lower bound requires neither
the first moment nor the second moment of A_l to be bounded uniformly.
Adding the final intensity until its first tag yields

    Q_l(success)=E_R[1-exp(-A_l)]
       >=(3/4)[1-exp(-kappa c_p)].

The full original residual generator remains active before that first tag.
For p<0, a predictable bounded extension of |W|^p agreeing with it on
[13/32,19/32] suffices; it need not refer to the future event E_good.
For the intended p>=0 application the stopped velocity bound already
makes the final rate at most C/l.

## 4. Compatible marking, entropy, and the actual energy budget

The preliminary source/receiving ranges give |u-v|<3/2 and density at
most (2e)^(-1), so the displayed M_pre is a valid pointwise j/K bound.
All stages are sequential and each has at most one tag. The final rate
bound j_l/K<=C/l then yields the sum of four logarithmic entropy costs
from BCE2.

Construction clarification: equality of compensators alone would not
establish equality of arbitrary nonunique martingale-problem laws. Here
one may start with the chosen controlled law having independent original
and added proposal mechanisms. At each combined jump, attach a uniform
mark in the lower interval of length j/(K+j) when that jump is added,
and in the upper interval otherwise. The combined mark is conditionally
uniform; the prescribed tag is then exactly the compatible-mark tag.
This augmentation preserves the chosen Q state law. Its likelihood
comparison yields an original-kernel P law on the same marked space.
The near-extremal PDE martingale estimate depends on its generator, not
on uniqueness of that P law. Thus the two uses of the construction do
not require an unstated uniqueness theorem. Alternatively, the finite
microscopic-cutoff construction suffices for the explicitly stated
uniform approximation interface.

Reading SRE5 and BCE3--4 in full, the nonnegative-supermartingale maximum
bound and entropy inequality indeed give the displayed b. For coordinate
1 only its one preliminary tag appears in its square identity, yielding
2b+2eta T as a valid original-K energy bound. The final mark does not
change that coordinate. Its conditional density is bounded, and all
receiving/source velocities are bounded, so the final marked compensator
is bounded by C/l times that same coordinate's original energy. This
reconstructs CG5.2. With L=log(1/delta), l=L^(-a0), 0<a0<1,
b/l=O(log L/L^(1-a0)) tends to zero. Since eta T<=delta, its corresponding
eta T/l term also tends to zero. Thus the error conclusion is consistent.

## 5. Microscopic exclusions and precise limits of the conclusion

The original symmetric cutoff only reduces the small-jump bracket. Removing
one interval |u-v|<=epsilon_cut costs at most 2epsilon_cut||H||_infinity
in receiving mass; removing both coordinate intervals costs at most
4epsilon_cut||H||_infinity. Under the stated half-mass bound normalization
is at most two. The landing supports, deterministic stage rates, and
geometric margins therefore persist. The final receiving density is allowed
to depend on the prehistory; only its bound and its exclusion from both
cutoff diagonals enter the common-U energy comparison.

All successful full-kernel records use a common physical clock and common
receiving U, and the scalar positions differ by at most l. This is a useful
new success mechanism. It supplies neither their translation modulus nor
the corresponding full-position condition in d>1. The candidate expressly
retains these obligations, and this review retains them too.
