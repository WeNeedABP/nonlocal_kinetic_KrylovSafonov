# Independent application check: sharp steering likelihood rates

Date: 2026-10-26. Reviewer: /root/independent_route.
CANDIDATE_VERSION: steering_likelihood_rates_20261026.md,
Git blob d263c16848ce7fe5350c42a29ea1678e6433c9bc.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate worker application check. The reviewer authored RLM/RTC and is
not independent of those input proofs. The OCG/FWP constructions were
authored by another worker and have separate retained whole-source reviews.
This check read all of SLR, all FWP, and the OCG setup, ratio, solution,
and cutoff interfaces, then reconstructed the rate implications.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked SLR1--3 as applications of the frozen OCG/FWP/RLM/RTC statements.
Did not repeat the entire OCG geometric contraction or FWP noise-event
audit; those remain dependencies. Did not verify a spatial translation
bound, any target Holder conclusion, or a general martingale-problem
existence theorem.

VERDICT: NO_GAP_FOUND.

## Frozen dependencies checked for the application

- OCG: 0d7cdbfeb77664d6d9e3ed111b870007e93ef84b.
- FWP: 93b273ec4bf598c9ff8e1c2d9c026871eccfac9e.
- RLM: b43f2fa25dced7ab73272ad5b1c5f6265a262265.
- RTC: 27b90f3edf161462e8d37acca550a2c3ff334d16.

The current local bytes of SLR, OCG, and FWP were Git-hash checked.
RLM/RTC are the same frozen sources already inspected and separately
reviewed in this run.

## Most fragile implications reconstructed

1. OCG6 controls the actual deterministic sum of logarithmic ratio
bounds, not only entropy. Exponentiating that sum gives
A_l<=C l^(-p). RLM's sequential moment theorem is therefore applicable,
because OCG's preparation and observation stages do not overlap.
The bounded original terminal gap transfers as sqrt(A_l delta).

2. Coordinate 1 is physically unmodified throughout OCG and FWP.
The common stopping rule may depend on both coordinates and on tags;
this does not change coordinate 1's original generator or its
square identity. Its actual Q energy is at most 3delta. Consequently
the common-U error is Csqrt(delta/l) for OCG and Csqrt(delta) for
FWP, without an extra likelihood factor. The full successful record
is retained, so there is no new path-cap restriction to hide in a
future translation estimate.

3. For OCG, l=delta^a gives the two powers
delta^((1-ap)/2) and delta^((1-a)/2).
They tend to zero exactly under the displayed sufficient restrictions
a<1/p and a<1. Multiplying the first-coordinate energy by
1+n=O(log log(1/l)) does not change that conclusion.

4. FWP's preparation has smallest active radius greater than l/32.
Its ratios therefore obey a polynomial l-bound, after absorbing
k+5=O(log log(1/l)) into an arbitrarily small additional negative power.
The maintenance aggregate ratio is O(l^(-1)log(1/l)); observation has
a fixed bounded rate. A single polynomial bound M_l<=C l^(-p0)
thus controls their actual SUM, including overlap.
The deterministic total tag count is N_l<=C/l.
RTC, rather than the disjoint-stage RLM theorem, is the correct input.

5. With L=log(1/delta), l=L^(-a), 0<a<1,

       log A_l<=C L^a(1+log L)=o(L).

Thus sqrt(A_l delta)=exp[-L/2+o(L)]. The factor N_l, any fixed
power of 1/l, and the fourth-moment constant in RTC only add O(log L)
to the exponent. The source term obeys eta T_star<=delta, so
SLR2.3's stated O(delta) term is valid.

## Limit-order clarification

For applying these rates to microscopic approximants, delta can be taken
as a prescribed upper bound for the initial gap plus source cost including
a consistency allowance. Choose l from that bound first, then choose the
microscopic cutoff small enough to fit the allowance. Equivalently choose
l from twice the unapproximated gap/source cost and require the consistency
cost not to exceed the other half. The asymptotic powers are unchanged.
One must not choose a cutoff-independent exact consistency error in
advance without this allowance. SLR explicitly retains the source and
cutoff interfaces of OCG/FWP and does not assert such an invalid order.

## Remaining obligation

The result is a positive lower bound for the mean same-clock, same-U
spatial increment at nearby actual positions. It is not an upper bound
and does not identify those positions by continuity. A comparison for
the same successful fixed-window record remains open.

