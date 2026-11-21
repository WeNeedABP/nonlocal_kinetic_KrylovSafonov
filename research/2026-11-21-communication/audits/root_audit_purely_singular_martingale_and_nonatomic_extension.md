# Independent root audit of PSM36 and NPS36

Date: 2026-11-21 UTC. Reviewer: `/root`.
Frozen sources:

* `../notes/particle_purely_singular_martingale_birth_chain_countertest.md`,
  `4796b48efbe9738e6e407789db92748c74118d2d`.
* `../notes/particle_nonatomic_extension_of_singular_martingale_birth.md`,
  `42b1313402a7cb8b157d7f906ba22b13f78a71ae`.

Result: **NO_GAP_FOUND in the stated finite atomic-birth calibration.**
This refutes the proposed ordinary singular-current chain rule, not
the authoritative stable-row regularity estimate.

## Independence and precise external checks

I proposed testing the entirely singular case after the earlier mixed
singular/AC example. I did not supply the Cantor encoding, projective
change of variables, or null-set translation argument. I read both
complete frozen sources and reconstructed these arguments below.

I opened the primary text of Tao, arXiv:0706.2646v2, and checked
Theorem 1.6 on printed page 2 and the Hausdorff/spherical comparison
on printed page 1. Its projection conclusion applies to the compact
finite-length purely unrectifiable set used here. I also opened
De Philippis--Rindler, arXiv:1601.06543v2, checked Corollary 1.13 on
printed page 5, and checked its divergence-symbol proof on printed
page 15. It requires a matrix-valued measure with measure divergence;
no density or additional regularity is needed.

Primary links:
<https://arxiv.org/pdf/0706.2646> and
<https://arxiv.org/pdf/1601.06543>.

## Cantor carrier and actual law

The digit sum map from C0 x C1 onto [0,1] has no carries. Its four
digit pairs are unique for a chosen base-4 representation; ambiguity
at the countable exceptional numbers is harmless once fixed Borelly.
The level-n covers give finite H1 measure, and the sum projection
gives positive H1 measure. On a rectifiable curve, the area formula
applied to each coordinate shows that its respective derivative
vanishes almost everywhere on the inverse image of the coordinate
Cantor set. At points of the product both coordinate derivatives
would vanish. Arclength parametrization then proves pure
unrectifiability, as claimed.

The range f in [4/3,7/3] makes the affine-plus-projective map and its
inverse Lipschitz on the relevant compact sets. Thus E' retains
finite length and pure unrectifiability. The angle of (t,-1) has
nonzero derivative on any bounded time interval. The exceptional
projection directions therefore pull back to a null set of times.
The sets N_plus and N_minus are compact continuous images of their
closed parameter domains; Fubini then gives one Borel planar null
carrier for all the paths. This avoids using a nonmeasurable union
of exceptional time-slice sets.

The sign is revealed only at the exponential birth. Its conditional
mean is zero even though u(t) is irregular, so the bounded cadlag
velocity is a true martingale with the displayed predictable two-atom
compensator. The birth time is not disclosed to the process in advance.
The position formula is exactly the integral of that velocity.
The source rate stops at time one and no further jumps occur after
the birth; both limitations are retained explicitly.

## Moment identities and the failed chain rule

Integration along each free flight, including the birth jump, gives
integral J_psi.grad phi + integral phi dS_psi=0. Therefore the
divergence sign in P12 is correct. The source is supported on the
waiting line, where the waiting mass is e^{-q min(t,1)}dt. The bound
by 2q ||psi||_infinity rho follows with no missing future mass.
For psi=1,v the source vanishes, whereas psi=v² gives exactly the
positive source in P15. Convex tests have nonnegative production.

The matrix [[rho,j],[j,p]] is positive semidefinite, has measure
divergence zero, and has total variation equivalent to rho because
its time-time entry is rho and velocities are bounded. Corollary
1.13 thus makes its density rank at most one on the entire singular
occupation. Dividing by rho gives zero conditional velocity variance.
This proves the bounded Borel monokinetic representation; it is not
an assumed graph trace. Consequently J1=b J0 and J2=b² J0 as whole
measures, and their stated divergences give the claimed counterexample.
In particular the defect survives without any AC variance-flux part.

## Nonatomic translation extension

At each induction step the finite translated carrier is compact and
null, so a sufficiently small neighborhood has area below 2^{-n}.
The geometric decrease of epsilon makes the entire later binary tail
smaller than that neighborhood radius. The full compact Minkowski
sum therefore has area zero. The binary coding is injective because
each term dominates its later tail, and the independent fair-digit
law is nonatomic. The superexponential cover also proves the stated
zero Hausdorff dimension, though the conclusion needs only nullness.

An independent initially revealed translation preserves the martingale
and every compensator identity. Convolution makes every time-slice
spatial law nonatomic. The waiting measure need only be a submeasure
of the translated occupation, which is sufficient for source
domination. The same singular matrix argument again supplies the
monokinetic representation. Thus NPS removes a spatial-atom loophole
without claiming any new receiving regularity.

## Material boundary of the result

The receiving law remains two atoms, finite rate, and inactive after
one birth. Quadratic production is strictly positive on a nonzero
waiting submeasure, not uniformly positive at every occupied state.
Neither stable comparability premise is satisfied. The construction
therefore cannot decide whether diffuse original receiving marks,
with continuing lower activity, force an AC component or supply the
missing near-birth uniform integrability. Those are precisely the
properties an affirmative native argument must still use.
