# Independent review of the two-dimensional one-jump decoder

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Reviewed source: `notes/communication_two_dimensional_single_jump_decoder.md`.
Exact current Git blob: **21d4b5d5544e53241a024fea876662a9eb2d7ad1**.
Predecessor **21fd9952f7f4f1fa4854bcb09d943cbd4da6045d** was also read;
its sole mathematical wording change retains the O(rho) small-mark
error in boundary windows, in addition to O(rho^2) deterministic motion.
Verdict: **NO_GAP_FOUND in the stated auxiliary countertest scope**.

This is an independent reconstruction of the explicit finite laws,
decoder geometry, probability bounds, true-exit treatment and stopped
resource corollary. It is not formal verification. The construction is
not a native PDE solution and has no genuine-contact representation
for the displayed plateau fields. Those exclusions remain essential.

## 1. Literal forecast laws and their perturbation size

Coordinatewise adjacent-lattice rounding of B_j=X_j+Delta V_(j-) has
mean B_j, coordinate error at most L and coordinate variance at most
L^2/4. Dividing by Delta gives the displayed velocity increment bound
and total conditional variance r^2/2. The finite sum of centered reset
increments therefore has expected square at most N r^2/2=Delta/2,
and Doob gives 2Delta for its maximal square. This remains true for
the common phase kernel on EVERY classifier-error branch.

With the same stable path and rounding uniforms, the two externally
labelled laws are exact spatial translates by L a_1 with identical
velocities. The recurrence X_j=Y_(j-1)+I_j is exact. In normalized
coordinates y=V/r, z=X/L-theta y, it gives the stated forecast plane,
clean point, and one-jump formula. In particular after a mark j=w/r
at fractional time tau, the ballistic coordinates are y=n+j and
z=a-tau j, up to the already budgeted small-mark error. They are
constant through the rest of that ballistic segment.

The full small-mark variation estimate is legitimate because sigma<1.
Its single pathwise bound controls ALL mesh cells. The close-pair
Poisson count controls both two marks in one cell and one mark in each
of two neighboring cells, without making a false independence claim
about the adaptive reset states.

## 2. One-jump sheet separation

Matching a point of one sheet with an opposite sheet gives precisely

    |A+(u-tau)j+uD|<=C rho,

where the spatial integer representative A-(a-b) and the velocity
integer difference D have size O(K). There are O(K^4) such pairs.
The much larger absolute position index cancels modulo the torus.

For |u-tau|<h=rho^(1/4), the condition implies
|A+tau D|<=C(rho+Kh). D=0 is excluded by the noninteger offset;
otherwise one integer component of D bounds the allowed tau measure
by C(rho+Kh). Multiplying this part by the TOTAL truncated mark
intensity r^(-sigma)delta^(-sigma), rather than by a density times
an uncounted box, gives the claimed contribution.

For |u-tau|>=h the marks lie in a C rho/h tube around
-(A+uD)/(u-tau). On each side of its pole the written length bound
CK/h^2 is conservative (a sharper bound is unnecessary). The tube
area is at most C[K rho h^(-3)+rho^2h^(-2)]. After the finite pair
sum and the unconditional mark density bound on |j|>=delta/C this
is exactly SJ12. No conditioning on the tiny cutoff eps is used.
The source base integer may be random; every estimate is uniform in
it and can be integrated by the marked Poisson compensator.

## 3. Priority strata and mesh boundaries

A wrong clean encounter forces j into a C delta neighborhood of a
nonzero integer m and restricts tau to total length C delta. The mark
balls have area C delta^2 and the sum of |m|^(-2-sigma) converges in
two dimensions. This gives r^(-sigma)delta^3. For a wrong forecast
plane, k=(1-tau)j changes the intensity by the factor (1-tau)^sigma;
the opposite-offset lattice is separated from zero, so its weighted
rho tubes cost C r^(-sigma)rho^2.

The two boundary planes are both needed. A current one-jump pre-reset
point tests (1-tau)j against P^- and (2-tau)j against P^+. A quiet
cell following a one-jump cell gives the stated plus/minus
(1-tau)j test. These are covered by the literal tube estimates.
Post-reset points lie on their own P^+ exactly. Old-sheet tests are
only needed when neither own boundary plane already has priority.

The revised boundary sentence is correct: deterministic motion over
the omega window is O(K omega/Delta)=O(rho^2), while the same global
small-mark event contributes O(rho). Enlarged inner/outer C rho safety
widths absorb BOTH. Large marks in the windows have their separate
explicit probability debit. There is no unpaid branch at a reset.

## 4. Smoothness and full receiving exits

Distance cutoffs to the finite sheet/plane unions, followed by a
smaller mollification, give smooth bumps with the stated inner/outer
tubes. The score-cover identity preserves [-1,1] and returns exactly
the own sign whenever the own active bump is one and every opposing
higher-priority bump is zero. The explicit priority exclusions above
are precisely what is required for that assertion. Smooth time
partitions are legal because both formulas equal the same exact sign
on good paths through their overlap.

The irrational spatial-offset estimate is valid uniformly in theta.
For m_1!=0, four times the determinant of a_1+k with m is an integer
minus sqrt(2)m_1. The elementary quadratic irrational lower bound is
c/(|m_1|+1), uniformly in that integer, and division by |m| gives
c/K^2. If m_1=0, the half-integer first coordinate already separates
the line families. The m=0 case is immediate.

A first huge exit jump after quiet current/previous cells has a clean
pre-jump position, and the jump leaves x unchanged. The spatial exit
decoder consequently returns the correct tag independently of mark
size. Its interpolation with the bounded-velocity phase decoder is
also correct because both have that tag in the transition region.
A huge exit after another large mark is included in the close-pair
exception. Exit resets, small-mark limiting exits and pre/post-reset
states are covered by the same continuous bump safety regions.
The full receiver has not been clipped or replaced by a cemetery
feature value.

## 5. Probability powers, common-kernel construction, and spatial overlap

Substitution of r=Delta, eps=Delta^250, delta=Delta^20,
rho=Delta^200 and K=C_R/Delta gives exactly the six exponent bounds
in SJ18. They are all positive for the deliberately small fixed
0<sigma<1/1000. Constants depending on that fixed order are harmless.

The common kernel reads only the present sign of the smooth field and
the calendar time. Coupling it with its own labelled rounding law
until the first classifier failure is a finite induction, so the
complete path error is bounded by the established probability ledger.
The variance bound is intrinsic to the common kernel and does not
incorrectly transfer an expectation across a rare bad branch.

At ordinary live times the two-forecast formula and the preceding/current
stable maximal estimates place each color in its own spatial tube,
apart from mass C[Delta+Delta^(1-5sigma)]. The tube width is O(Delta^6),
whereas the irrational separation is bounded below by cL/K^2 of order
Delta^4. The two tube families are therefore disjoint at every retained
calendar time. The minimum-overlap bound and then the Brier bound
follow with their actual nonnegative masses. The small same-noise
reset martingale and a sufficiently large fixed velocity box give
a fixed positive surviving mass, with no renormalization by survival.

## 6. Stopped plateau resources and the exact exclusion

Before the first own-plateau loss, G_i=1 and smoothness gives YG_i=0.
Global G_i<=1 makes its complete positive paired curvature zero, and

    N_i=int [1-G_i(x,v+w)] nu(dw).

For the c-stable motion, c N_i is exactly the nonnegative jump-loss
compensator. A sampled reset from a plateau can only lose G_i as well.
Stopped Dynkin, retaining the actual final loss or physical-exit
receiver, therefore gives

    c E int N_i <=E[1-G_i(at stop)]<=epsilon_N.

A continuous first plateau departure has zero receiving decrement;
it does not invalidate this inequality. The full jump energy is no
larger than a structural multiple of the same loss integral, and a
reset feature square is bounded by its nonnegative reset loss. These
are only PRE-STOP resources; no expectation after a rare failure is
asserted.

Finally, a genuine positive-quadratic contact reset from G_i=1 would
have nonpositive mean feature change equal to W+(q/2)Var>=0, forcing
zero variance. The nontrivial forecast rounding in this construction
does not meet that identity. Nor is a global original native source
inequality verified. The written countertest accordingly invalidates
the stated generic resource-only communication implication, while
leaving the genuine-contact and full-source target problem open.
