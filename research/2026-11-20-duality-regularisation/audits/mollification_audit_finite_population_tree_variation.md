# Independent audit of the finite population tree variation

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/challenge_finite_population_tree_variation_and_source.md`,
exact Git blob **bed8ef805cbb79403469507174f723a8c27fb999**.
Verdict: **NO_GAP_FOUND in its actual-mixture, exact-source and conditional
tree-optimality scope**. No global optimality of the prior selector is
proved or needed for its unconditional statements.

I read the complete candidate and its DCC/OHC source dependencies.
DCC813ea was independently audited here at
**0f04011e0d16e2b81cfe08b01e4637bfd9488631**. I authored the
underlying DMC finite-tree calculation and SPT estimate; this audit
is independent of FPV's new mixture/remainder and source integration,
not of those earlier inputs.

## 1. Actual populations and nonlinear first variation

Private initial mixing gives exactly the convex combination of
live marginals and literal exit measures. DCC's separate-cohort
finite-annulus Markovization preserves the full linear source
occupation. Therefore the source is affine in the mixing fraction,
including the outside-annulus and actual receiving terms. The
candidate correctly requires both endpoints to be feasible if
feasibility of their mixture is asserted.

For quadratic overlap, direct expansion gives

    M(b)-M(a)-sum_i T_i(a)(b_i-a_i)
                                      =-int b(pi_b-pi_a)^2.

With b=(1-epsilon)a+epsilon atilde, the posterior difference is
epsilon atilde(pitilde-pi)/b. This proves V3 with its exact square,
denominator and sign. The remainder divided by epsilon is bounded
by the alternative total density and tends pointwise to zero
where the reference total density is positive. V4 thus needs only
finite alternative mass and positivity, not square-density
integrability. The same dominated argument works over any finite
time/age measure with integrable alternative masses. The stronger
compact-channel comparison V5 is also algebraically valid.

## 2. Full weighted source telescope

For the literal stopped height Y, the product rule for chi Y has
the term -Y dt, including after a true exit when Y is frozen.
Consequently V6 contains the POSITIVE integral of the stopped
height over the entire short interval, and subtracts the original
source only while live. This is exactly the displayed identity;
neither the true receiving exit value nor a post-exit time term
is missing.

At a fixed classical stage and fixed finite tree, DMC's duration,
excursion and subcritical tail conditions justify the limit V7.
The future continuation source is not part of that short telescope.
FPV explicitly retains it in the full-law source difference V2.
This distinction is necessary for an actual kinetic variation.

## 3. Conditional contact implication

Under the stated stronger global/localized tree-optimality premise,
the exact directional derivative gives V8 with the correct sign
for Psi=gamma F-Phi. Localizing a private operation in arbitrary
source subsets gives its almost-everywhere source version. A
countable dense collection of finite trees and continuity gives
the full static family at such a source.

The DMC dyadic terminal law puts mass 1-2^-N at v+a and mass 2^-N
at v-(2^N-1)a. Bounded Phi and sublinear F make the latter weighted
value tend to zero. Thus V8 implies the global velocity minimum
inequality V9. No intermediate receiving contact is silently
substituted for this genuine whole-tree variational premise.

The candidate correctly distinguishes this conditional conclusion
from one-centre infinitesimal contact and from GST's frozen linear
maximization. It also correctly identifies a backward dynamic
costate, rather than the instantaneous old posterior test, as the
object needed for a full-horizon kinetic objective. Fixed-stage
test continuity is not claimed to be uniform over backgrounds
whose upper activity grows with the tree rate. The remaining
dynamic comparison and limiting interface are therefore explicit.
