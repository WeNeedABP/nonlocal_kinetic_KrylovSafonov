# Review of COV30: actual initial coarse face for growing shifted powers

**18 November 2026. Reviewer: `/root/forecast_energy`.**

## Frozen source and result

Reviewed COV30 v1, `communication_initial_coarse_face_for_growing_three_slot_powers.md`, blob `38ceb7b2788b0348e88bba839ddf20e18cf11c2b`, against the complete LHC28 source `0b8fd498fd8458e503a34f96b17d8a9e6a24310c` and the three-slot formulas already independently checked in SGH30 and VHP30.

**NO_GAP_FOUND in the stated coarse-initialization result.** This is a lower bound at physical time zero, for the original compact initial populations and a sufficiently large fixed observation horizon. It is not a lower bound for arbitrary evolved conditional populations.

## Reconstruction

Write the slot weights as `a=1-2p`, `p`, `p`, with `0<p<=1/3`, and let the star profile be the sum of the two colored profiles. The following steps are valid.

1. The exact kinetic Gramian scales the initial free-chart signal `(x+Tv,v)` by `O(T^(-1/sigma))` on a fixed compact initial phase set. Thus a fixed sufficiently large horizon flattens the input likelihoods on each fixed standardized output ball even when the Gaussian amplitude is the small structural amplitude needed by DFG.
2. The rare independent seed preserves this core estimate uniformly as its intensity tends to zero. Its first moment tends to zero, while convolution with the fixed Gaussian has uniformly bounded gradient and a uniform positive lower bound on every fixed compact ball. A fixed large ball contains probability at least `1-delta`, uniformly for sufficiently small seed intensity. These facts justify the order: fix the ball and tolerance, then fix the horizon, then send alpha to zero.
3. On that output core, each color has positive conditional mass bounded below. The unnormalized original positive-height moment `O(alpha)` becomes a conditional `O(alpha)` moment by the same bounded-likelihood estimate. This argument uses no later survival conditioning or evolved density estimate.
4. Replacing each actual initial height by its positive part decreases every shifted loss. Jensen then gives a lower bound by a common positive shift `epsilon_A=C/A`, with no positive-height moment beyond the first.
5. For every feasible positive root vector, weighted Minkowski gives

   `L_shift^(1/m) >= L_raw^(1/m) - epsilon_A W^(1/m)`,

   where `W=(1-p)P`. The raw constrained infimum is exactly `R=P^(1-2p)P0^pP1^p`. The core lower bound on both posterior colors implies `R/P >= r_*>0`, uniformly for `0<p<=1/3`; consequently `(W/R)^(1/m)` is uniformly bounded for `m>=3`. Taking the infimum and then the positive part yields

   `F_shift >= R (1-C/A)_+^m >= R(1-Cm/A)`.

   The last inequality is only used where its right side is positive, as the source states. The fixed-star variant has the same lower bound because an unshifted star term dominates the common positively shifted star term.
6. Coordinatewise monotonicity and degree-one homogeneity of raw `R` transfer the lower likelihood bound to the two color masses. Integration on the core gives exactly the two fixed factors `(1-delta)^2` and the factor `1-Cm/A` displayed in COV30. No bounded-decision hypothesis from LHC is imported.

Thus choosing a fixed small `c>0` and `m/A -> c` gives a positive uniform coarse supply. The power `p` can subsequently be chosen smaller without creating the `c^p` loss found for unrelated arbitrary conditional populations in VHP30.

## Scope retained

The input assumptions on the original compact initial ensembles, their positive limiting color masses, and their actual positive-height first moment must be checked by the chosen CPB initialization. A birth filter is already part of that input; an initial finite removal secant remains part of the separate exact current ledger. The fixed large horizon changes fixed-strip constants but does not depend on alpha.

This review does not certify a current inequality, a fine face, a gate-receiver payment, or an evolved-time likelihood lower bound. Those remain separate obligations exactly as COV30 records.
