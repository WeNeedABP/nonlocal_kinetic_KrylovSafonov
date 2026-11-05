# Audit of noise-interval to physical spatial occupation transfer

Date: 2026-10-26. Reviewer: `/root`.
Frozen source read completely: `noise_interval_spatial_occupation_20261026.md`,
blob `0463684605013f478169c7e77ce8ca2997d985d6`.
Verdict: **NO_GAP_FOUND in NIO1--4 as conditional interfaces**.

The reviewer proposed the unlocalized occupation identity and separately
checked the author's localization, norm and Palm arguments. This is not
blind review, formal verification or expert certification. GCL and its
complete actual-law and filtration inputs were read before this review.

1. Position does not jump. The indicator `1_(r<=tau)` is predictable,
   since it retains the triggering jump and is the left-continuous stopped
   survival process. Thus `g(r,X_r)1_(r<=tau)` is an admissible predictable
   integrand. The deterministic q-clock compensator proves NIO1 exactly.
   Replacing it by a post-jump survival condition would be a different,
   generally invalid calculation.

2. Conditional on prehistory and q, the interpolating martingale starts
   at zero and has bracket bounded by L squared times q. Doob and the
   stated choice of Q give probability at least one half that its whole
   segment stays within the velocity margin. Integrating only its first
   half gives q/4, so the constants `c_A/2` and `c_A` in NIO2 are correct.
   The argument averages the mark before compensating and does not
   condition on any later favorable survival event.

3. Measure domination gives absolute continuity and uniform integrability
   before any density formula is used. Integrating a joint density over
   `[-R,R]` gives the factor `(2R)^(1-1/p)` by Holder. NIO3 has the correct
   factor `2/c_A` and requires its unproved uniform bound explicitly.

4. At a fixed physical age the Palm mixture over q and interpolation s
   has total mass c_A. Jensen therefore contributes `c_A^(p-1)` to the
   pth-power bound, as written. Integrating the conditional densities
   with the finite-annulus Campbell measure is well-defined up to its
   natural null sets. Given the clock, the physical-age observation is
   atomic; the source correctly uses unconditional Palm averaging,
   rather than falsely identifying operational noise time with dr.

This interface asks for joint density only on selected inserted-noise
observations. It proves neither that density nor its uniform integrability.
All preceding microscopic intervals still belong to a prospective entropy
evolution and cannot be removed merely because the final observation has
positive residual clock length. The target remains unresolved.
