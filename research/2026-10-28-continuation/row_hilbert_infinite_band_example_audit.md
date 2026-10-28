# Independent audit of the infinite-band coefficient example

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_hilbert_infinite_band_example.md`, blob
`24b8e26bcf13161d92a04be93a8bc119872fe8d7`.
The initial assigned version was `6e25594fbcde084c1db049b20a5accd156e83f23`.
The reviewed version explicitly fixes `s`, uses half-open bands and
specifies Rademacher values in `{−1,1}` on the dyadic exceptions.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent direct reconstruction
of the complete example, its alternative-factor obstruction and its
variance calculations. No formal proof assistant or numerical experiment
was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The coefficient's ellipticity, evenness,
bounded two-dimensional Hilbert baseline, local window remainder bound,
nonexistence of any alternative bounded Hilbert plus global small-increment
square-Dini representation, and asymptotic variance comparisons. The
assertion of solution regularity imports HSH and is conditional on that
theorem; this audit does not independently prove HSH. No irregular solution
or counterexample to the original target is constructed.

**VERDICT: NO_GAP_FOUND** in this scope.

## Coefficient and window membership

The normalized cube is a nonatomic probability space, so successive binary
digits give a countable orthonormal family of mean-zero Rademacher functions.
Their specified exceptional values preserve absolute bounds; all integral
orthogonality statements are unaffected. The radial bands are disjoint,
so the infinite sum has at most one nonzero summand at each nonzero
increment. It defines a Borel even bounded coefficient. Its range is

    [a0-2epsilon,a0+2epsilon]
       =[(3lambda+Lambda)/4,(lambda+3Lambda)/4],

which is contained in the original ellipticity interval.

The displayed two-dimensional factors have norms at most
`sqrt(a0+epsilon)=sqrt(R)` at every base and increment. Fix any finite
window length `L`, and take an integer `G>L+1`. Such a window cannot
meet two positive-length pieces of the separated bands. The logarithmic
measure of its overlap with the bands is at most `S`, so the squared
remainder in each row is at most `epsilon^2 S=B`.

This coefficient calculation is valid for every prescribed finite `L`.
Taking `L` to be an existential sufficient HSH length is therefore
legitimate, although it gives no numerical coefficient spacing. HSH's
regularity conclusion is a separate theorem input, not a consequence of
the example calculations alone.

## Most fragile step reconstructed: every alternate bounded factorization

Assume an arbitrary representation

    k(z,w)=<B(z),C(w)>_H+e(z,w)

with a real separable Hilbert space, strongly measurable bounded factors
of norms at most `M_B,M_C`, and finite essential supremum of the small-
increment logarithmic square remainder. The argument does not identify
these factors with the displayed two-dimensional ones and allows arbitrary
angular dependence in `C`.

Let `mu_C` be normalized measure on the phase cube. For the nth band,
whose logarithmic measure is exactly `S`, define

    C_n = (1/S) integral_(log|w| in E_n) C(w)dmu_log(w),
    u_n = integral_C r_n(z) B(z)dmu_C(z).

Both are Bochner integrals; boundedness and finite band/cube measure
justify Fubini. Pairing the band average with `r_n` gives

    epsilon = <u_n,C_n>+e_n.

Indeed `r_n` has zero mean, is orthogonal to `r_0`, and has square one
on the cube. Thus the constant and oscillatory baseline contributions
vanish after phase averaging, while the nth band contributes exactly
`epsilon`. This computation remains valid even without using the radial
mean-zero property of `c`.

For every finite `N`, Hilbert-valued orthogonal projection gives

    0 <= integral_C ||B-sum_(n=1)^N r_n u_n||^2 dmu_C
       = integral_C ||B||^2 dmu_C - sum_(n=1)^N ||u_n||^2.

Consequently `sum ||u_n||^2<=M_B^2`. Since `||C_n||<=M_C`,

    sum_n |<u_n,C_n>|^2 <= M_C^2 M_B^2 < infinity.

There is no requirement that the vectors `C_n` themselves be orthogonal.
Jensen on the probability product of normalized cube measure and normalized
nth-band logarithmic measure gives

    |e_n|^2 <= (1/S) integral_C integral_(log|w| in E_n)
                         |e(z,w)|^2 dmu_log(w)dmu_C(z).

All bands lie strictly inside `|w|<1` and are disjoint. Summing yields a
finite bound from the assumed global small-increment square-Dini remainder.
Thus both sequences on the right of the displayed coefficient identity
belong to `ell2`, while its left side is the nonzero constant sequence.
This is a contradiction.

The proof actually uses only finite phase-averaged remainder energy on
this cube; the stated uniform row energy is more than sufficient. If
the alternate factors depend on time with finite uniform bounds, Fubini
permits one good physical time at which the same complete argument applies.
Thus time dependence does not evade the obstruction. The separable feature
space may have any dimension, including infinite dimension.

## Optimized radial variance

For a base inside the cube, `r_0^2=1`. On a complete unit period free of
a rough band and for any fixed angular reference `A(theta)`,

    integral_m^(m+1) |a0+epsilon r_0 c(q)-A(theta)|^2 dq
       = epsilon^2+(a0-A(theta))^2.

This follows from the zero mean and unit square integral of `c` on that
period. It remains an extended-real lower bound if the angular reference
has infinite square integral. Integrating in angle gives at least
`epsilon^2 S` per good period, uniformly in the chosen reference.

An arbitrary logarithmic interval of length `L` contains at least `L-2`
complete half-open unit periods. At most `L/G+1` of them are designated
rough-band periods. Hence its number of good periods is at least

    (1-1/G)L-3,

with zero substituted if the right side is negative. This gives the
claimed linear lower bound with an origin-independent `O(1)` loss.
It is uniform over angular references, including references selected
after seeing the interval and base. In fact the same period calculation
also works on a rough band with its shifted constant center, but that
strengthening is not needed for the stated estimate.

## Deterministic increment baselines and exact scope

For an arbitrary deterministic increment baseline `a(w)`, expand the
squared error and average over the cube. Orthogonality of the Rademacher
functions cancels every cross term. Since at most one rough band is
active at an increment and `c^2=1` almost everywhere, the result is

    (a0-a(w))^2+epsilon^2
        +epsilon^2 sum_n 1_(E_n)(log|w|) >= epsilon^2.

Integrating over a length-`L` window and then using that essential supremum
over rows dominates their cube average gives the lower bound
`epsilon^2 S L`. The reference may be chosen separately for each window;
the bound is valid for every such choice.

These results exclude a fixed finite error budget uniform over window
lengths tending to infinity. They do not show nonmembership in RSH or
RWV at an arbitrary particular finite existential sufficient length,
especially when those theorems' budget parameters can also change.
The candidate explicitly preserves this distinction. Its no-alternative-
global-square-Dini conclusion is stronger and is proved independently
by the Bessel argument above.

## Issues and repairs

Only precision edits were requested: fixing the omitted `s` parameter,
using half-open bands for literal period counting, and specifying bounded
Rademacher exception values. They are present in the reviewed version.
No material gap was found. No numerical relation among the unknown
HSH, RSH and RWV thresholds is established or needed.
