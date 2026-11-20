# Audit of bounded native energy under a finite jump change

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: SJE34, `notes/duality_squared_source_energy_finite_jump_comparison_limit.md`,
exact Git blob **d1ae0f4927cec0a9d0aa8304b9955d8ab4855141**.

Verdict: **NO_GAP_FOUND in the stated finite-change/source-energy scope**.
The last output-to-reference comparison is correctly left unresolved.
This is not an audit of a complete proof of the target.

The complete candidate was read. Its NMP75902 and NSW6bc2 inputs were
independently read and audited earlier in this run; the complete FJR and
literal ZBU construction were also read. This audit uses their declared
original source, true receiving, and finite-likelihood scope, and does
not substitute a generic adjoint density statement.

## 1. Exact bounded-feature source calculation

For x=r'-r, the difference between the concave birth in J2 and the
claimed squared exponential increment is

    exp(-r)[x-2+2 exp(-x/2)] >=0.

Thus the comparison is valid for positive and negative height jumps,
including the full original receiving values. Nonnegativity of the
terminal eta(R) and its source derivative bounded by one give J3 with
the actual stopped initial R budget. The convex exponential chain gives
J4 because the terminal G is at most one. Neither calculation requires
an unbounded W-square moment or vanishing normalized absolute W curvature.

## 2. Change of actual jump law

The bounded even likelihood ratio in J5 preserves the truncation drift.
Its L2 likelihood bound applies to every event in the full stopped path
filtration. Cauchy--Schwarz in the original mark measure gives exactly
J6; it is not a comparison between different posterior source laws.
The accumulated original Gamma+B_G is continuous as an integrated
predictable compensator, so the energy stopping argument does not lose
a jump overshoot. Under the changed law its bracket is bounded by Theta
times that same accumulated Gamma. The three errors in J8 are respectively
the stopped bracket and squared drift, the likelihood-priced bad-energy
event, and the common initial feature deficit. The true box exit remains
stopped, with its actual receiving feature retained.

At fixed epsilon, first choose the energy threshold small and then
remove the finite-stage error and alpha. This proves the stated changed
actual-path feature constancy. It does not supply a uniform estimate
when epsilon depends exponentially on 1/alpha.

## 3. The remaining phase substitution

The common compound-Poisson channel can be coupled with the changed
actual path by using identical added jumps. The retained bounded-row
small-jump martingale has bracket C h epsilon^(2-sigma), giving J9.
On a fixed phase compact, the native kinetic alpha modulus converts the
Euclidean L2 error into exponent

    c_sigma alpha=(2-sigma)alpha/[2(1+sigma)],

as in J11. The bounded exponential feature and explicit localization
handle the complement; no rough coefficient continuity is needed.
For fixed epsilon this power tends to one. Making this particular
bound small forces an exponential small-jump scale, for which the
available finite-likelihood bound is double exponential in 1/alpha.
The candidate correctly describes an incompatibility of these bounds,
not an impossibility theorem for all comparisons.

In particular the common phase part of the PURE reference cannot be
used as if it were a common phase part of the actual perturbed laws.
The source-sensitive receiving or transport step identified in section
4 is a genuine remaining obligation.
