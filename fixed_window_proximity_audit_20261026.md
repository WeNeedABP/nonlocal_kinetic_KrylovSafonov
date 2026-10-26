# Independent auxiliary audit: maintained proximity over a fixed window

Date: 2026-10-26. Reviewer: `/root/clock_variance/receiving_energy`.

```text
CANDIDATE_VERSION:
  fixed_window_proximity_20261026.md
  Git blob 93b273ec4bf598c9ff8e1c2d9c026871eccfac9e
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate agent review requested by the author and /root's prioritization
  of the fixed-window positive construction. Complete FWP1--FWP8 read.
  The complete OCG dependency had just been independently reconstructed
  by this reviewer. This is an auxiliary review, not a fresh-context
  full-target audit or formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked fixed positive-age, fixed positive-length full-position proximity;
  one controlled coordinate; uniform actual-noise success event; bounded
  final observation hazard; overlapping additions and entropy; unchanged
  coordinate energy and common-U comparison; microscopic exclusions.
  Not proved: the signed spatial upper comparison for these records;
  arbitrary measurable-kernel process existence/uniqueness; the complete
  PDE approximation interface; the unrestricted target Holder conclusion.
VERDICT: NO_GAP_FOUND
ISSUES:
  No material gap found within the stated auxiliary scope.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  The maintenance invariant |Y|<=Delta/16, |W|<=1/8 survives each delayed
  reset and all original small jumps on its stage event. During overlap,
  entropy is charged to j_maint+j_obs and their total tag count, rather
  than incorrectly using a nonoverlapping-stage formula. The final
  bounded observation hazard pays the same-U comparison with Cdelta,
  with no width-dependent energy loss.
SOURCE_AND_HYPOTHESIS_CHECKS:
  one_coordinate_geometric_steering_20261026.md
    0d7cdbfeb77664d6d9e3ed111b870007e93ef84b
  one_coordinate_geometric_steering_audit_20261026.md
    2f66f3ea0169456c64a47dbd00616315e726f0dd
  single_reset_entropy_transfer_20261025c.md
    f2782d2082174433c74d4e4fdb1929b94e0d34d4
  bounded_count_reset_entropy_20261025c.md
    00871b98ef8ed86fbf0901ec992a04019fa47051
  Exact target read in checkpoint.md; this remains an auxiliary lower
  comparison, not a full-target proof.
```

## 1. Preparation supplies both endpoint bounds

Running OCG at proximity parameter l/8 gives |Y(G)|<=l/32. At the
end of its last stage the relative velocity is b+E, where |b|<=3/31
and |E|<=5e_(n-1)<=5e/2. Their sum is below 1/8, proving the extra
relative-velocity endpoint bound required here. The fixed preparation
endpoint G is unchanged, and G+H_*<T_star follows from H_*=r_0 and
the OCG bound G<64r_0.

For m=ceil(H_*/l), the stage length Delta=H_*/m obeys l/2<=Delta<=l.
Consequently l/32<=Delta/16, which initializes the maintained tube.
All maintenance receiving velocities remain admissible even on bad
paths by the explicit clipping.

## 2. Probability estimates do not grow with the maintenance count

The OCG global original-noise event still has failure at most 1/16 under
the law with maintenance controls: its proof uses only original jump
compensator bounds. Its domain argument also remains valid because a
maintenance landing velocity has norm at most 2/3+e, and the original
martingale increment after a reset is at most 2e.

The original preparation's stage-noise and stage-clock failure families
retain their respective 1/16 bounds. For maintenance, summing the
stage-local noise costs C_base Delta e^(-sigma) over exactly m stages
gives C_base H_* e^(-sigma)<=1/(16*65). The complete fixed window, not
the number of its pieces, determines this cost. No independence between
stage events is required. Each maintenance proposal clock fails on its
Delta/16 window with probability 1/(16m), so that family costs at most
1/16. Supplying all proposal clocks on deterministic intervals is
legitimate; on the global event they are effective because no domain
exit occurs. The five failure families therefore leave probability at
least 11/16, as stated.

## 3. The vector tube invariant

Assume the stage starts with |Y|<=Delta/16 and |W|<=1/8. Prior to the
tag, each original velocity increment has norm at most e on the local
stage event. Thus |W|<=1/8+2e and the maximum tag delay Delta/16 gives

    |Y(theta)|<=Delta(9/128+e/8).

Dividing by the remaining time, at least 15Delta/16, gives the correction
bound B=3/40+2e/15. This is below 1/8, and adding the bound 1/2+e for
V_1 also leaves the outer center below 2/3. Both clippings are inactive
on the good event.

After the reset, its receiving offset contributes at most e and each
original martingale increment relative to the random reset time at most
2e. Hence W=b+E with |E|<=5e. At stage end, exact cancellation of the
actual Y(theta) gives |Y|<=5e Delta<Delta/16, while |W|<=B+5e<1/8.
At intermediate times, the deterministic part is

    Y(theta)[1-(r-theta)/(a+Delta-theta)],

whose scalar multiplier belongs to [0,1]; its norm cannot exceed
|Y(theta)| in any dimension. Adding the integrated error gives the
displayed bound Delta(9/128+e/8+5e)<Delta/8. The same bound before the
tag follows from the delay estimate. Thus the invariant and full Euclidean
proximity propagate across the entire fixed observation interval.

## 4. Bounded-rate observation and the overlap bookkeeping

The law before the first observation tag is represented by the R_l path
with Cox killing at the observation hazard. On the good R_l event, that
hazard integrates to kappa over the fixed window, giving probability at
least (1/2)(1-exp(-kappa)) of an admitted final tag. This does not remove
the maintenance mechanism or any original noise.

During maintenance the two additions may indeed overlap. On this portion
of the path the likelihood changes the original kernel K to
K+j_maint+j_obs. Partitioning the current auxiliary mark into original,
maintenance and observation portions implements the same tagged Q law.
The entropy integrand for r=(j_maint+j_obs)/K is at most
(j_maint+j_obs)log(1+M_maint). Its compensator counts at most m maintenance
tags and one observation tag. Thus the total-ratio/total-count bound in
FWP6 is valid, even though BCE2's nonoverlapping-stage statement alone
would not apply during this overlap.

Since q=(16/Delta)log(16m), Delta>=l/2 and m=O(1/l), the ratio is at
most C l^(-1)(1+log(1/l)). Multiplication of its logarithm by m+1 gives
C l^(-1)log(1/l) on the stated small-l range. The OCG preparation cost
is smaller. Every law still has finitely many bounded-rate controls.

## 5. Actual solution estimates and rates

Bounded entropy transfer gives the stated first-coordinate terminal
gap b_l. Coordinate 1 is never reset, so under Q_l its original optional
stopping and square identities give terminal gap at most delta and
original energy at most 3delta. The final receiving density is bounded
by a structural multiple of its original kernel, while the observation
hazard is bounded by the fixed number kappa/H_*. Its marked compensator
therefore gives squared common-U error at most Cdelta. The factor 1/l
present in shrinking-window observations does not enter this bound.

Adding the two actual terminal gaps and applying Cauchy--Schwarz yields
FWP7.2. At l=L^(-a), 0<a<1, entropy transfer costs
O(L^(a-1)log L), which tends to zero. If the first-coordinate original
energy is separately needed, its square identity sees at most O(1/l)
tags. The maximal-gap entropy transfer uses denominator
L-log(1+L), comparable to L, and gives the additional factor claimed:
O(l^(-2)log(1/l)/L)+O(delta). It tends to zero for 0<a<1/2.

## 6. Admissibility and remaining obligation

Excluding the microscopic source ball from each uniform receiving ball
and choosing the cutoff below a quarter of the smallest such radius
keeps a structural normalization factor, unchanged supports and unchanged
total rates. Excluding both source balls for the observation mark makes
the same U admissible for the second coordinate's cutoff energy; its
density remains bounded by twice the original H_U. These exclusions
preserve all geometry and the overlapping-entropy estimate. Choosing
the microscopic cutoff after fixed l and charging the actual generator
residual to eta retains the stated approximation interface.

The result genuinely improves the observation geometry to a fixed
positive-length time interval and a bounded final hazard. It still only
provides a positive lower bound on the actual signed spatial increment.
A vanishing upper bound for that same record remains unproved. The
shrinking-focus PAT counterexample is not, by itself, a counterexample
to this fixed-window protocol, as the source correctly states.
