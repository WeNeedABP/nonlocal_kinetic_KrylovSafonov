# Independent audit of the screened gray current and penalty extension

Date: 24 November 2026 UTC. Reviewer: /root/challenge.

CANDIDATE_VERSION:
- TGS38, notes/reserve_three_source_gray_screening.md,
  exact blob 5e38099592e61776813c04018f5bf7b1010478be.
- TGL38, notes/reserve_three_source_gray_screening_larger_penalty.md,
  exact blob 87669eee07f876bb636f735f71fdab5fa15af61a.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Independent agent reconstruction after reading both complete source files.
The reviewer proposed the three-source screening geometry and the larger
penalty extension, but did not author these two proofs. Thus this is
independent scrutiny of their derivation, not a fresh-context review or
formal certification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the exact gray source minimization, reflection symmetry, canonical
receiver, complete physical current, all common receiving marks, rare
source pairing, native tails, energy, positive GEL normalization, and
the extension from 0<alpha<1/2 to 0<alpha<1.
The additional gray Fisher estimate relying on FMF38 was not independently
re-audited here. It is unnecessary for the screened-current obstruction.
No evolving native history, original-color calculation, complete mixed
static counterexample, or kinetic target is certified by this audit.

VERDICT: NO_GAP_FOUND within the checked current/energy scope.

## Most fragile step reconstructed

The common physical sheet is unbounded, so source-local Gaussian
separation alone would not control its full stable receiving integral.
The proof instead derives a uniform estimate for every center (x,0).

Choose the common source (a,0) for x>=0 and (-a,0) for x<0, fixing
that choice before taking the Gaussian expectation. If Y has covariance
pI and mean (x,0), direct Gaussian exponential integration gives

    E sqrt(K_(0,b)(Y)/K_(sign(x)a,0)(Y))
       =exp[-(b^2-3a^2+4a|x|)/(8p)].

The numerator follows from
(K_0/K_j)^(1/2)=exp[(z_0-z_j).Y/(2p)
                         -(abs(z_0)^2-abs(z_j)^2)/(4p)]
and the Gaussian moment contribution abs(z_0-z_j)^2/(8p).
This checks the signs and the coefficient 3a^2 in the written formula.

Since the common mixture dominates that fixed source likelihood,
min(alpha,1)<=sqrt(alpha) gives the uniform exp(-c/p) bound,
with a harmless factor k^(-1/2). Reflection symmetry makes the
two common gray source amplitudes identical, so their output likelihood
can indeed be normalized by one common constant t^m. Without that
symmetry the asserted constant-output conclusion would not follow.

Source amplitudes lie in [d/c,1/c], hence their m-th power ratio
has logarithm O(delta^2/(pk)). Its adverse factor exp(C delta^2/(pk))
is absorbed by exp(-c/p), uniformly for fixed delta below delta_*,
because delta^2/k tends to zero. Fixed powers of k and m are only
polynomial in 1/p for the stated power choices.

Taking receiving-center derivatives on the outer Gaussian multiplies
the half-moment integrand by Hermite polynomials of the Gaussian noise.
The exponential tilt shifts that noise by (z_0-z_j)/(2sqrt(p)),
independent of x. Thus the first two derivative moments have only
polynomial losses uniformly in the entire line. This proves the
uniform normalized C^2 estimate actually needed for pairing.

The canonical receiver is then a root of an increasing scalar equation
with derivative at least one. Relative perturbations of B are multiplied
by (B/k)s^(m-1)=1-s, which is bounded; the potentially exponentially large
unscaled B is not used as a free derivative bound. The complete raw test
therefore differs from a constant in uniform C^2. Its paired current is
bounded by exp(-c/p)min(h^2,1) on the entire common receiving line.

## Other source and hypothesis checks

The source objective is strictly convex because of its positive
quadratic penalty, so the reflected optimizer is the same optimizer.
The positive-feature minimum and maximum bounds follow directly from
the source equation and the range of the output power mean. The same
bounds apply to canonical receivers because their native gray values
stay in [d,1] globally.

At the rare source a fixed physical neighborhood has a strict Gaussian
half-moment gap against both common sources. Pairing there supplies
the h^2 factor required for integration through the stable singularity.
The global raw estimate is used only away from that neighborhood.

The exact stationary expression is

    Psi=c[(1-eta)J+eta k s(b-s)+k(b-s)^2],
    pi=2c k(b-s).

Expanding about b=1,s=1/c gives
C[e+eta k e+k e^2] for the raw test and C(1+k e) for the price,
where e=1-d. The material subtraction is therefore also covered.
Multiplying by the actual rare source mass 1/k yields

    C[e/k+eta e+e^2],

which is the larger-penalty extension. When eta k<=1 the eta e
term is absorbed into e/k. This is exactly where the narrower
alpha<1/2 hypothesis was used; it is not needed in the all-common-sheet
screening argument.

The true rare native increment vanishes inside its physical collar
and is at most e outside. The full stable tail energy is
k*(1/k)*O(e^2 R^(-sigma)), establishing the written native bound.
No compact support was assumed for the gray coordinate. The positive
GEL normalization replaces delta^2 by delta^2/(1+epsilon), keeps the
common value exactly one, and preserves the same proof.

## Issues and review limits

No material gap was found in the checked statements. The useful
geometric hypothesis b^2>3a^2 is sufficient rather than claimed sharp.
For example, the separate exact fractional-moment calculation in SRO38
can improve the sufficient geometry, but such a sharpening is not
needed here.

This audit does not convert these static sources into a native kinetic
history. It also does not establish the original-color Fisher/current,
which is a separate source, or a whole-target Hölder conclusion.

