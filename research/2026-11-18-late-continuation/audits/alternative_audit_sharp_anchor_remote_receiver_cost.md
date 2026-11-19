# Independent audit of the sharp-anchor remote receiver countertest

Date: 18 November 2026 UTC. Reviewer: `/root/alternative`.
Candidate: **RAC31 version 1**,
`../notes/communication_sharp_anchor_remote_receiver_cost.md`,
blob `a0e59c1b1bb415c1947586588a2c68fe69664e18`.
Verdict: **NO_GAP_FOUND**, at the explicitly static interface scope.

The complete candidate and complete MAP29 source
`research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, were read. MAP's
smoothed sharp gauge agrees exactly with `exp(alpha L(v))` on these
two opposite unit-spatial receiving fibers, since their gauge radius
is at least one. Its dynamical submartingales are not assigned to the
constructed static data.

## Checked construction

1. If `|v-w|<1` and the two values of the moderate mode differ, at
   least one point lies in the support of one of its fixed annular
   bumps. Both radii then lie strictly between one and seven, where
   the cushion cutoff is one. The cross deficit is bounded by
   `epsilon ||grad b||_infinity |v-w|`. The maximum of this linear
   term minus `|v-w|^8/16` is a constant times `epsilon^(8/7)`.
   For distances at least one the fixed positive lower bound on `L`
   pays the bounded mode. This reconstructs RAC8 with a fixed cushion
   `delta=K epsilon^(8/7)=o(epsilon)`.

2. The nonnegative remote bump has full receiving integral
   `gamma T`, independent of its radius `R`, by exact stable scaling.
   The cross constraint follows from
   `a_R(v)+c_R(w)>=-L(v-w)` and
   `1+alpha L<=exp(alpha L)`. For each fixed radius, a sufficiently
   small `alpha` orders the two fiber ranges, paying the reverse
   orientation. The stated Lipschitz and oscillation restrictions
   prove all same-fiber inequalities. They remain compatible with
   arbitrarily small `alpha` after `R` has been fixed.

3. The eighth-power product is a metric because each coordinate
   distance is a metric and the product satisfies Minkowski; its
   `alpha` power is a metric for `alpha<=1`. The infimum extension
   from the two closed fibers, clipped to their bounded value range,
   therefore has the asserted global modulus. The sharp seminorm
   equals one at the two anchors. This step supplies a bounded
   Hölder extension, not a globally classical PDE profile.

4. On the second moderate annulus the integral of `a_R` is
   `delta N_2-epsilon`, and on the first the integral of `c_R` is
   `delta N_1-epsilon`. The other pieces give
   `C_0=delta E+gamma T`. The fixed row biases in RAC14 therefore
   cancel both full anchor generators exactly. The restrictions in
   RAC13 bound the numerator by `(Lambda-lambda)epsilon/8` and
   the denominators below by `3epsilon/4`; hence each bias is at most
   `(Lambda-lambda)/6`. All rows and structural constants are fixed
   before either `R` or the small native exponent is varied.

5. The anchor instances of the cross constraint give
   `a_R(v),c_R(v)>=-L(v)`. Thus both slacks are nonnegative. The exact
   zero-generator identities cancel the signed moderate and remote
   data in their full receiving work, leaving only
   `integral q_i(exp(alpha L)-1)dnu`. Near zero its integrand is
   `O(alpha |v|^8)`; at infinity it is bounded by
   `C alpha log(2+|v|)(1+|v|)^alpha_0`, with fixed `alpha_0<sigma`.
   Both radial integrals converge uniformly, proving the `O(alpha)`
   work bound with the complete receiving tails retained.

6. On the fixed relative subannulus of the remote bump, the moderate
   functions vanish and both rows equal `lambda`. Each slack is at
   least `gamma alpha R^sigma`, while the annular mass is exactly a
   fixed multiple of `lambda R^(-sigma)`. The conditional average
   therefore cannot be bounded by a universal multiple of
   `alpha(1+log R)`. Choosing the exponent small after each radius is
   exactly the quantifier needed to refute that proposed static bound.

## Scope retained

Both anchor velocity generators vanish. The instantaneous material
jets can be zero at the anchors, whose velocities are zero; no global
source inequality is asserted by that compatibility statement. The
construction supplies neither an ancient classical solution nor an
actual first-record law with this large conditional deficit. Its
conclusion is that sharp same-time geometry, full initial receiving
work, and the two anchor equations alone do not improve the rare-tail
source cost. A genuine dynamical argument may still improve it.
