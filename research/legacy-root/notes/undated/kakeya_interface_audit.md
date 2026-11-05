# Audit of the Kakeya occupation interface

CANDIDATE_VERSION: `kakeya_occupation_interface.md`, frozen Git blob
`627d99d54868463fab1635fdcebab11601acc0d1`.
The earlier blob `8d1f7636b0793cabcde2ef7a469f3683f2179410`
was read completely; the subsequent changes were read and checked.
Final observed audit clock: 2026-10-23T14:39:19Z.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written mathematical
review by `/root/conditional_bridge_audit/kakeya_source_check`.
The reviewer supplied the cited primary-source note before this audit
and therefore is not independent of that dependency. The candidate's
KI2–KI6 derivations were authored by another worker. Project materials,
the complete target, the research procedure, the frozen candidate and
the PH2 process assumptions/proof were read. This is neither blinded
expert review nor formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: KI1 source-statement match, KI2 weighted
duality and length normalization, KI3 conditional implication, KI4
conditional small-time approximation, KI5 the stated single-scale
coverage obstruction, and KI6 the zero-diffusion geometric example.
No positive-diffusion projected occupation theorem, process-existence
theorem, or Holder estimate is established or audited here.

VERDICT: **NO_GAP_FOUND within that scope and those explicit conditions.**

## Issues and repairs checked

The first version needed three precision clarifications: KI3's constants
must be uniform over the entire family of starting states, stopping
geometries and coefficients; its decomposition is into positive measures;
KI4's conditional estimate is on the event that its block start precedes
the stop. All are explicit in the revised version. KI5 now correctly
describes its choice of window size as sufficient for the displayed
upper-bound argument, rather than a necessity theorem for all processes.
These do not alter the underlying calculations.

The revised KI6 adds a finite-cover argument independently demonstrating
failure of uniform integrability, so its obstruction does not depend on
invoking a measurable-selection theorem without reconstruction.

## Most fragile steps reconstructed

### KI2: weights and short lengths

For nonnegative F, Tonelli and the directional supremum give

\[
 \int F\nu_\delta\leq
 \int b(\theta)K_\delta F(\theta)\,d\theta.
\]

Holder in direction and KI1.1 yield the asserted dual L^(p') bound.
The total mass of the measure indexing tubes is carried by b; it is not
silently replaced by tube cardinality. Placement can depend arbitrarily
on direction.

For tubes of length ell, set z=ell*y. Their normalized mixture equals
ell^(-n) times the unit-length mixture at y, with unchanged direction
mass b. Its L^(p') norm is multiplied by
ell^(-n+n/p')=ell^(-n/p). Minkowski gives the sum over length classes.
If each of order 1/h blocks has mass h and normalized direction density
bounded in L^(q'), the sum is
(1/h)*h*h^(-n/p)=h^(-n/p), exactly as stated.
The Nikodym variant needs a density of base points, not a Dirac mass.

### KI3: optimization and actual measure domination

Positivity and measure domination give, for m=|B|,

\[
 \mu(B)\leq C\delta^\kappa+
 C_\varepsilon\delta^{-(a+\gamma+\varepsilon)}m^{1/p}.
\]

Set D=kappa+a+gamma+epsilon and delta=m^(1/(p*D)).
Both terms have exponent kappa/(p*D)>0. This is valid for sufficiently
small m, with larger m handled by the fixed total-occupation bound.
For m=0, send delta to zero directly. All constants must be uniform over
the family in question, as the revised text states.

This is a genuine conditional criterion, but it assumes a strong
measure-domination property. It is not obtained by locating each path
inside a thin tube. For each fixed delta the good part is absolutely
continuous; small exceptional mass as delta tends to zero is precisely
the information excluding a surviving singular projected component.

### KI4: conditional probability and bad occupation

On a live block, split the velocity jumps at a/2. The conditional
expected count of larger jumps is at most C*Lambda*h*a^(-sigma).
The remaining compensated martingale has conditional second-moment
budget at most C*Lambda*h*a^(2-sigma). Conditional Doob gives the same
C*Lambda*h*a^(-sigma) bound for its displacement exceeding a, after
adjusting constants. Zero continuous covariance and the even-annulus
cancellation are essential here; they are supplied by PH2.

Integrating velocity error gives spatial error at most h*a. Bounded
incoming velocity makes Euclidean segment length comparable to h.
No independence between different blocks is needed: their bad-time
expectations sum to at most (1/h)*h*C*h*a^(-sigma).
Choosing h=a^(sigma+kappa) gives C*a^kappa.

The warning about arbitrary Borel sets is valid. Proximity only controls
membership by a neighborhood of the set, whose volume is not bounded
by its original volume. Thus the path approximation proves neither the
density domination nor the directional coefficient budget in KI3.

### KI5: fresh-window coverage

The compensator bounds the expected number of jumps larger than r by
C*T*r^(-sigma). The union of their following h-windows has length at
most h times the number, regardless of overlaps. With
h=a^(sigma+kappa)*r^sigma, its expected coverage is at most
C*T*a^(sigma+kappa), while KI4's failure probability at tolerance a*r
is at most C*a^kappa. This shows the claimed limitation of this particular
single-scale scheme. It does not rule out other window sizes whose
success uses new estimates, or a multiscale construction.

The conditional fresh mark density may help control angular weights;
future dependence does not by itself invalidate KI2, which allows
correlated placement. The precise remaining defect is actual density
domination, not a blanket requirement of independence.

### KI6: common time and full-dimensional velocity law

Take compact null Besicovitch K and a compact positive-measure slope
set with uniformly positive time component. A unit geometric segment
in each direction contains a graph segment of a fixed positive time
length L, after shortening. Its time center lies in a fixed bounded
interval. A finite grid of intervals of length, for example, L/4 has
the property that every such time projection contains one grid
interval. Therefore some grid interval is shared by a positive-measure
set of slopes.

For the exact singular example, measurable selection follows directly
from the compact incidence relation: select nested closed rational
cubes meeting each nonempty compact fiber, resolving each finite choice
by first index. The sets where each choice is allowed are Borel,
because they are projections of compact incidence subsets. The cubes
shrink to a measurable selected center. This validates the direction
pigeonhole and the intercept a(v).

Alternatively, fix epsilon. A segment at v_0, written over fixed time
length L, remains in K_epsilon when its slope is sufficiently close
to v_0 and its center is unchanged. Compactness of the slope set gives
a finite cover; first-index assignment gives Borel cells. The same
finite time grid yields A_epsilon with measure at least the full slope
measure divided by the grid size, uniformly in epsilon. Pass to a
subsequence with one fixed grid interval I. The intercept assignment
is piecewise affine, and the velocity density
1_(A_epsilon)/|A_epsilon| is uniformly bounded.

For either version, differentiating a compactly supported test function
along x=a(v)+t*v verifies the transport equation on the interior of I.
Time-slice mass is one. The singular version gives projected mass |I|
to K; the finite-cover version gives mass |I| to K_epsilon while
|K_epsilon| tends to zero. Hence the asserted purely geometric uniform
integrability implication is false even with bounded full-dimensional
velocity densities. These laws have correlated random initial data
and zero diffusion. They do not satisfy the target's lower jump bound
and do not refute its projected occupation or Holder claims.

## Source and hypothesis checks

The source note `kakeya_source_interfaces.md` has blob
`a3fba794044f9531a716d99dd305490d17622d01`.
Actual primary text inspected: Xi, arXiv:1505.05426v2, Theorem 1,
(1.3)–(1.4); Guth–Wang–Zahl, arXiv:2601.14411v1, definitions (1)–(5),
Theorem 1.1 and Remark 1.2. The exponents, convex-set quantifier,
average shading threshold and order of beta/eta quantifiers match.
No application of the full-dimension theorem to the kinetic paths is
claimed. The standard existence of compact null Besicovitch sets is
used only for the explicitly zero-diffusion geometric warning.

PH2 dependency: `projected_hitting.md`, blob
`74d190becf40462d9a469b9a74a21972569cb871`, including its
initial pure-jump/zero-drift assumptions and PH2 cutoff proof. The
conditional extension uses only conditional compensator and martingale
inequalities; it needs neither independent increments nor a Markov
assumption beyond the existence of the stated semimartingale.

