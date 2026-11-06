# Parent reconstruction of the full-kernel posterior energy proof

Date: 2026-10-26. Reviewer: `/root`.
Reviewed source: `original_markov_posterior_energy_20261026b.md`,
Initial reviewed Git blob `475b06729972af3567f2470dfc522768e2835fa1`
(its raw-file SHA1 was `50848d98d271761c0fe8a88b89bcbdb1f16c0964`).
Revision checked: Git blob `310aad6a29a8bbc1419fa1e9404291ff31287a80`.
That revision spells out L1 tightness in OPE5 and starts nonempty annuli
at n=2. Both clarifications preserve the proof and verdict below.
Verdict: NO_GAP_FOUND for the integrated inequality on each fixed SCI law.
This is a complete inherited-context written reconstruction, not formal
verification. The reviewer did not author OPE's annular proof.

## Construction and versions

The full additive stable baseline gives a strictly positive kinetic
density by conditioning on its positive definite Gaussian clock
covariance. The finite-proposal construction supplies both an everywhere
positive lower component (no proposals) and absolute continuity of every
component (the additive interval after the last proposed event).
Conditioning must use proposed events, including rejected ones, exactly
as OPE does. The same construction gives the time-inhomogeneous phase
Markov property independently of the initial label.

The bounded residual proposal operator has L1 norm at most twice its
rate. Additive strong continuity and this bounded perturbation give the
claimed L1 continuity for each fixed consistency cutoff. No uniform
density lower bound or uniform proposal rate as that cutoff vanishes is
used in the final inequality. Positivity and Fubini make the posterior's
Lebesgue-null modifications irrelevant to the full outgoing energy.

## Finite channel and mixture

The exact directional clock representation permits a finite q-annulus
with deterministic total intensity. Suppressing that channel by its
normalized no-event likelihood defines a probability Markov background.
Its transition is L1-preserving by domination by the original transition,
and its difference from that transition is O(rate times elapsed time).

The zero/one-event expansion keeps the finite event UNDISCLOSED. The
density of the unique time is uniform after its total Poisson weight is
factored out. The before/after no-event transitions and the endpoint
channel are exactly those in OPE4.1. Strong continuity and a countable
dense-set Bochner Lebesgue-point argument justify its first-order limit
for the actual, potentially very irregular input densities.

## Moving-base perspective derivative

For beta small and m0=q0/p0, the exact remainder after linearization at
(p0,q0), divided by beta, is

    beta (q1-m0 p1)^2 / [(1-beta)p0+beta p1].

It is bounded by p1 because both color ratios lie in [0,1].
Along an almost-everywhere convergent subsequence the limiting p is
positive, so that remainder tends to zero. L1 convergence of p1 supplies
uniform integrability; bounded ratios and L1 convergence similarly pass
the linear term. The subsequence argument proves the full limit. Thus
there is no hidden uniform lower-density assumption and no requirement
that the background variation be o(beta).

## Sign, coefficient, and exhaustion

Adjoint pairing changes the finite-channel first variation into

    integral p(z) K_A(z,w)
       [2 eta(z) eta(z+w)-eta(z+w)^2-eta(z)^2]
    = - integral p(z) K_A(z,w)|eta(z+w)-eta(z)|^2.

The constant is exactly one. No pair symmetry is used.
Background data processing gives the correct upper inequality.
The discarded multiple-event mass has entropy effect O(d^2), by the
bounded-gradient perspective estimate on 0<=q<=p.

The information R is continuous and nonincreasing on positive times.
Its absolutely continuous derivative is bounded above by minus the
annular energy, and its remaining BV singular part is nonpositive.
Integrating gives the stated dissipation inequality without claiming
absolute continuity or equality. Finally nested annuli increase their
kernels to the full original SCI kernel while p,q,eta and R are unchanged.
Monotone convergence is therefore on ONE law, not on ratios from a
sequence of different approximations. Sending the initial time down to
zero uses R(s)<=R(0) and handles singular point starts.

## Consequence and limits

This closes the previously conditional full-activity energy interface
in RV2 at the inequality level for these constructed approximating laws.
RV3, RV6 and RV8 can consequently use the same canonical posterior.
The near-extremal upper budget includes the separate actual exit
probability; it is not bounded by the solution deficit alone.

Nothing here supplies a lower spatial overlap, a sign for Gaussian-coarse
information, a cutoff-uniform phase density, or the target regularity
estimate. Those limitations are correctly stated in the reviewed proof.
