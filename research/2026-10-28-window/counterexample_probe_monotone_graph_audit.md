# Independent audit: actual-law monotone velocity graph exclusion

Date: 2026-10-28. Auditor: /root/counterexample_probe.
Disposition: **NO_GAP_FOUND** in the precise auxiliary theorem below.
This is a fresh reconstruction of the frozen proof, not an assertion that
the unrestricted kinetic regularity target has been resolved.

## MGA1. Frozen scope and inputs

Audited in full:

* `label_rigidity_monotone_graph_exclusion.md`, MGE1--6,
  blob `b8b87770c5d1ccde1ad1ff92bb16cfe136e196d6`.
* Its load-bearing original-channel enlargement argument in
  `entropy_approximation_original_jump_skeleton.md`,
  blob `35fb61390dc56057e8aaf2f48556d44e4186c103`.
* The residual-only suppression and conditional-noise argument in
  `tagged_full_support_dense_covariance_degeneracy.md`, TFS1--3,
  blob `4485189182ba4780faeb435e6d169f94bf32ab90`.

The theorem concerns an EXISTING conservative kinetic law with X'=V,
cadlag V, no continuous velocity martingale, zero symmetric-truncation
drift, and predictable even jump density between the prescribed stable
bounds. It does not assume a Markov property, uniqueness, or initial
moments. At every deterministic positive time it excludes a full-domain
finite Borel velocity graph satisfying either one-sided Lipschitz bound.
It also excludes such graphs on open patches, and MGE6 excludes arbitrary
Borel-domain scalar graph pieces. Arbitrary Borel time dependence is
allowed through frozen-time application and integration of the original
measurable event. The later all-dimensional arbitrary-domain extension
is separate, in `counterexample_probe_monotone_extension.md`.

## MGA2. Reconstructed probability bound

At s=t-delta freeze any F_s-measurable unit vector e and set
A=M delta^(1/sigma). The four mark balls centered at +/-2Ae and +/-3Ae
are disjoint for small fixed radius eta A. Their union is even, so the
selected lower channel J=lambda |w|^(-d-sigma) on that union is even.
Conditional on F_s it is deterministic; its total rate is a fixed
constant times A^(-sigma), uniformly over e.

Marking the ACTUAL jump measure selects J and leaves K-J. Suppressing
only residual marks of size greater than epsilon A has likelihood

    D=exp(integral ell_r dr) 1_{no suppressed mark},
    0<=D<=exp(C Lambda epsilon^(-sigma) M^(-sigma)).

The predictable intensity ell_r is bounded on the deterministic block.
The stochastic exponential is therefore a true martingale, including
conditionally on F_s. Its jumps occur only at residual large marks.
Selected and small-residual compensated martingales have no common
jumps with it, so the product/Girsanov identity preserves their
compensators under Q=D P. Both removed and retained densities are even;
changing the size cutoff introduces no annular drift. The selected
channel remains a deterministic-compensator Poisson measure under Q.

OJS then permits revealing its ENTIRE future skeleton while preserving
the small-residual martingale and quadratic compensator. This step is
not an independence assertion for the residual process. Its proof uses
the Poisson representation of conditional expectations of skeleton
functionals and zero cross-jumps with the residual martingale. Under
this enlarged filtration, conditional Doob gives

    Q(sup |M_small|>eta A | F_s, selected skeleton)
       <= C Lambda eta^(-2) epsilon^(2-sigma) M^(-sigma).

For fixed eta choose epsilon much smaller so the right side is at most
1/2. This works for every 0<sigma<2. The event of exactly the desired
early mark near -2Ae and late mark near +3Ae has conditional probability
q_E>=c M^(-2sigma) exp(-C M^(-sigma)). Therefore the joint good event
has Q-probability at least q_E/2, and original conditional probability
at least q_E/(2 sup D)>0. All constants are independent of delta,
the state, the direction, and predictable coefficient adaptation.

The crucial order of conditioning is correct: the small-noise failure
is controlled after the whole rare selected skeleton is revealed, rather
than subtracted as an unconditional error from its rare probability.
No initial velocity moment is needed because only the martingale
increment, whose quadratic characteristic is deterministically bounded,
enters this estimate.

## MGA3. Geometry and terminal measurability

Exact nominal jumps at relative times 1/4 and 3/4 yield

    Delta V=Ae,
    Delta X=-(3/4)delta A e.

Mark and time errors are O(eta A) and O(eta delta A), while the small
martingale contributes at most eta A and eta delta A. Thus fixed eta
gives the claimed errors kappa=1/16. Freeze
x0=X_s+delta V_s, b0=b(x0), q=V_s-b0, and align e with q (use any
fixed direction if q=0). Then

    q.Delta X <= -(3/4-kappa)|q| delta A,
    Delta V.Delta X
       <=[-3/4+kappa+(3/4)kappa+kappa^2]delta A^2
       <- (1/2)delta A^2.

Also |Delta X|<=(13/16)delta A. A lower one-sided bound would force
the same pairing to be at least -L(13/16)^2 delta^2 A^2, giving the
claimed contradiction for every sufficiently small delta. There is
no bound or continuity requirement on q or b0. The upper-sign skeleton
(early +2Ae, late -Ae) instead has Delta X=(5/4)delta A e; the same
error estimates give a strictly positive pairing of order
delta A(|q|+A), contradicting the upper one-sided bound.

An absolutely continuous-in-time jump compensator gives no jump at a
fixed deterministic t: first count jumps greater than 1/n, then take
the countable union. Hence the original terminal graph event is
F_(t-) measurable. Along any delta_n decreasing to zero, its conditional
probabilities given F_(t-delta_n) converge to its indicator. The uniform
escape gap forces its probability to vanish. The independently marked
construction does not alter this original-filtration conclusion.

Open-patch localization is valid: on the terminal graph event the past
ballistic center tends to X_t and eventually lies in the open patch.
For every such center, either the escape endpoint leaves the patch or
the graph comparison contradicts the one-sided bound there. Conditional
convergence gives the same contradiction. No assertion about arbitrary
vector-valued Borel carriers occurs in the frozen MGE statement.

## MGA4. Scalar extension and exact unresolved interface

MGE6 truncates |x| and |b(x)|, adds Lx (or subtracts b and adds Lx),
and extends the resulting bounded scalar nondecreasing function by
the supremum over earlier domain points, together with its fixed lower
bound. This extension is finite, nondecreasing, Borel, and agrees on
the truncated Borel domain. Countable truncation proves the scalar
arbitrary-carrier assertion. For time-dependent data the construction
is done only after freezing time; the argument correctly avoids an
unjustified joint-measurability claim about the variable-fiber supremum.

This theorem is not a proof that singular kinetic occupation vanishes.
The inherited `convex_osl_geometry_obstruction.md` and its audit exhibit
a singular free-transport system satisfying the moment equations and
convex positive-semidefinite Hessian structure, with monokinetic fibers,
but charging no countable family of either-sign one-sided graph pieces.
The primary projection input was checked directly in Tao,
arXiv:0706.2646v2, Theorem 1.6 and Example 1.8. Positive stable collisions
are absent in that example. Thus a collision-assisted geometric or
current argument would still be required; the convex moment structure
alone cannot supply the graph premise.

In higher dimension, rank-deficient conditional velocity covariance
also gives only affine-subspace constraints, not a full velocity graph.
MGE must not be applied to those constraints without an additional
projected or geometric argument. This limitation is substantive and is
unchanged by the present audit.
