# Low-order raw annular reciprocal kernels retain local classical Holder regularity

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: complete corollary of the audited RSH chain and RMT's uniform
subcritical entropy bound; independent audit requested.
The unrestricted classical target remains unresolved.

Exact sources:

* RSH, `root_reciprocal_sparse_local_holder.md`,
  `0068a879fb27a210bcb8cea35635da2ae98b4b0f`;
* RMT, `trace_raw_mark_reciprocal_entropy_threshold.md`,
  `1b87ba6ae74a1c561ddf2237eab22ac663c9e264`;
* REO, `trace_reciprocal_equivalence_occupation.md`,
  `e14dfb936ab8fd0987671d4e1adad8a5cf880479`;
* BCS, `trace_bounded_copy_spectrum_uniform_occupation.md`,
  `9787c61555d466c8384379df896b0bb8ee569412`.

## RRH1. Exact statement

Take the dimension-one RSH1 class, with all its supplied GLOBAL
extension, positive live cone, compact inner cone, countable ambient
clock-discontinuity, fixed ellipticity and original classical-PDE
hypotheses. Restrict the fixed order to

    0<sigma<1.

Replace its one fixed smooth annular profile by the raw indicator

    rho(z)=1_(1<|z|<2),

and take its fixed odd B large enough that, in addition to BCS's
condition, `Q=B^(1/(1+sigma))>4`. Explicitly the supplied original
multiplier is

    k(t,x,v,w)=g(v){a0+epsilon chi(v) sum_j
      cos(n_j t+m_j(x)/v+theta_j) 1_(1<M_j|w|/v^2<2)},
    n_j=kappa B^j,       M_j=n_j^(1/(1+sigma)).

Here `theta_j` are arbitrary constant phases. The perturbation is
defined to be zero where chi vanishes before division by v. The
time-reversed/reflected sign variants allowed in RSH are included.
Then RSH's same local Euclidean Holder estimate holds on
`(1/2,1) x B_(1/2) x J1`, with some exponent in `(0,1)` and finite
constant depending only on the fixed data and the cone margins.
Neither constant depends on kappa, the clock values, the number or
locations of clock resets, or their local derivatives. All source
and receiving-tail norms are exactly those in RSH1.2 and the complete
authoritative problem.

This is still a proper class on a positive velocity subinterval.
No assertion for `sigma>=1` follows from this corollary.

## RRH2. Uniform entropy survives arbitrary spatial dilation

RMT2--4 prove both reciprocal entropy rates finite for `sigma<1`.
The required bound is uniform also as kappa varies. To see this
without retaining a false bound from the first shell, choose a fixed
small reciprocal mark radius delta depending only on the cone.
Shells contributing inside it have `M_j>=c/delta`; their cost is
bounded by

    C sum_(M_j>=c/delta) M_j^(sigma-1)<=C_(delta,Q,sigma),

because sigma-1 is negative and consecutive scales have ratio Q.
A shell intersecting the edge of this small-mark region changes
the estimate only by a fixed constant. All larger marks use REO2's
pointwise row bounds, integrable reciprocal pole and Cauchy tail;
these estimates do not count the number of shells and do not depend
on kappa.

The near-zero ratio is uniformly bounded above and away from zero,
although it need not converge pointwise uniformly to one. Its log
square is bounded by a constant times the squared ratio difference.
RMT4 therefore supplies the entropy-clamped true positive likelihood,
the exact drift cancellation, and the two-sided entropy bound on a
clock interval of length h,

    H(Q_rec | P_target)<=C h.

The target multiplier has unchanged per-mark Fourier total variation
epsilon<a0 and the same bounded-digit spatial spectrum. BCS applies
without any mark smoothness assumption.

## RRH3. Exact original laws and a.e. PDE bases remain paid

For a finite head of the raw original coefficient, its generator on
a compact C2 phase test is continuous at each base outside the
specified countable spatial clock-discontinuity levels. Under a
convergent sequence of such bases, the phases and smooth prefactors
converge. The moving mark endpoints converge, and their indicator
functions converge for almost every mark; the exceptional endpoints
have mark-Lebesgue measure zero. In a neighborhood of a fixed base
where the cutoff is active, the finite head stays in an annulus away
from zero. Dominated convergence applies. At a cutoff boundary the
perturbation tends uniformly to zero with chi, so there is no new
discontinuity.

The omitted original shells retain the uniform centered-test bound

    C_test sum_(j>J0) M_j^(sigma-2) ->0.

Thus the full generator has the same continuity off the countable
levels as RSH2. Its finite-small-mark constructions, actual-law
compactness, PTC exclusion of velocity atoms and zero occupation of
the exceptional spatial levels all pass without modification.
After kinetic/Galilean normalization these are the same affine
space-time planes, whose transverse derivatives are V plus a fixed
constant. No phase mollification or state averaging is used.

For the compact test cut from an original classical solution, the
transport derivative and collision generator are consequently
continuous off those planes. Its a.e. bounded equation defect then
obeys the same bound at every nonexceptional point. The original
source debit and the receiving-tail cutoff error are exactly the
RSH2/OCM ones. This pays the classical realization interface, rather
than merely producing unrelated approximate laws.

## RRH4. The exact two-limit communication argument

At physical kinetic scale ell, RSH3's exact reciprocal coordinate
map still has unit planar Jacobian. The actual prefix clock has
length O(ell^sigma), so RRH2 gives entropy at most C ell^sigma.
The normalized target remains BCS, including its arbitrary velocity
frequencies and time phases. Pinsker and its conditional local L2
occupation give RSH3.4 with error

    C(ell^(sigma/2)+ell^sigma).

All constants are uniform under conditioning on an arbitrarily rare
positive past event supported in the fixed entry box.

For each fixed sharp exponent alpha, apply this to the actual
original classical sequence with physical blowup scales tending to
zero. RRH3 pays that sequence's exact martingale realization. The
error vanishes in this INNER limit; local conditional L2 occupation
passes by RSH4's dual characterization and past-cylinder argument.
The subsequent OUTER alpha-to-zero limit preserves that property
and the immutable spatial tag exactly as in RSH5. Tagged full
support, a spatial density point, and the local conditional L2
small-volume estimate yield the same contradiction.

This completes the corollary. Raw boundaries do not evade the
audited reciprocal proper-class theorem below order one. Above or
at order one, RMT identifies a missing uniform entropy premise;
neither failure nor validity of a corresponding Holder estimate
is inferred from that missing premise.
