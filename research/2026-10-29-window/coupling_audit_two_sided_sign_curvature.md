# Independent audit of the two-sided sign-curvature reduction

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND at the explicitly new-law, one-field scope.**

## TCA1. Exact sources and what is being audited

Complete candidate read:
`binary_two_sided_sign_curvature_reduction.md`,
`1e1aabb824239c92006303a1ae982093520012d7` (TSC).
The complete exact MRP source was read in this window and its range,
moment, realization and clipping interfaces rechecked:
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
`24bf43568433987c8b6f000bae1ca60d227d8b25`.

The complete SMT source was fetched at the frozen inherited ref and
read for this audit:
`../2026-10-28-window/entropy_approximation_sharp_martingale_thinning.md`,
`cbf650921983414ad3e42c9a703d458b339f5169`.
The complete BRS source was read, in particular the inward-addition
extension BRS1--3:
`binary_bounded_reservoir_reset_source_cost.md`,
`3bf49b58db0d67a6d328049a7b42aff5c2bcff5f`.

DJC `bde5624368089bbfe6ccb7cc8af8fc031482a42b` and EBD
`de2d30dfb8d0cb24d6e3c2110d5c013fa37af877` were independently
reconstructed earlier; their audit is
`coupling_audit_signed_diagonal_response.md`,
`18f85d4d7eee205470f9f16be9573a9fff3bf408`.
OLU3 `dff516979027fa63cb85d0d789f7e5fd17514f06` was directly reread
for the controlled-law compactness used here.

## TCA2. The finite-annulus change and its sign

The multiplier change is even in the original mark, bounded in
absolute value by lambda/2, and supported on a finite annulus.
Its likelihood ratio is therefore bounded by 1/2 and has a finite
deterministic squared-compensator rate at every fixed annulus.
The square-exponential estimate gives a true likelihood; the finite
logarithm argument gives strict equivalence. Conditional expectation
preserves the entire initial tagged law. No uniform-in-annulus
likelihood bound is subsequently claimed or needed.

The changed row remains in [lambda/2,Lambda+lambda/2]. Its finite
annulus first moment vanishes by evenness, so it creates no velocity
truncation drift. The kinetic identity and absence of continuous
velocity covariance are preserved.

Apply the likelihood product rule to the exact unclipped original
martingale. Its continuous martingale part has zero covariation
with the jump likelihood. Pairing w and -w gives exactly

    e_I integral Delta_w U [-c0 e_I sign(D_w U)] nu(dw)
             = -(c0/2) integral |D_w U| nu(dw).

Thus the displayed negative drift of Y=I+e_I U and its factor 1/2
are correct. At fixed annulus the drift is integrable by the global
growth bound and the new-law stable moments, so the localized
identity is a true integrable identity.

## TCA3. Uniform estimates belong to the new laws themselves

The structural interval of every new row is fixed. The stable
maximal beta moment bound therefore holds under each Q_n with
uniform constants. Combined with MRP's deterministic overshoot
envelope and sufficiently small alpha, it gives the stated maximal
L2 overshoot C alpha. This estimate is derived under the new laws;
it is not transferred through a large density from the old law.

Taking expectations in the negative-drift identity and using the
lower overshoot gives E A_n<=C alpha. SMT/BRS's Tanaka argument
applies to this same supermartingale. It pays the clipped deficit,
continuous-BV clipping source, and clipped energy uniformly in the
annulus. The source convention and its sign do not depend on an
unpaid original-law occupation bound.

## TCA4. The fixed-alpha limit retains a compensator inequality

The limit is taken with alpha fixed, retaining the phase path, tag,
and compact predictable control measure. For a fixed smaller
annulus E_m, the absolute-curvature integrand is continuous in
time, phase, and mark. Compact localization and the spare maximal
moment pass its time integral with uniform integrability. Thus
its expectation is O(alpha) under the limiting actual stable law.
Monotone convergence in m pays the full absolute-curvature clock.

More is retained than a scalar expectation bound. For n>=m,
Y+C_m is a supermartingale. Its fixed-annulus uniform integrability
passes this property against bounded past tests. In particular Y
is a class-D cadlag supermartingale in the limiting actual-law
filtration, and has a Doob--Meyer decomposition Y=Y0+N-A.

The actual phase has no predictable jumps because its jump
compensator has a dt density. The field is continuous, so Y has
none either. At any predictable jump time of A, the martingale
jump has conditional mean zero while the predictable A jump is
known from the past. Since the Y jump is zero, that A jump vanishes.
The countable predictable jump enumeration shows A is continuous.

For every m, A-C_m is predictable finite variation, and the same
N is a martingale part of Y+C_m. Uniqueness of the predictable
finite-variation decomposition of this supermartingale makes
A-C_m increasing. Passing m on rational intervals, then using
continuity, gives the full pathwise interval domination in TSC3.2.
It does not require convergence of the discontinuous sign selector
and does not claim equality of A with the explicit curvature clock.
An additional limiting decreasing drift remains correctly allowed.

## TCA5. The source L2 bound and corrected martingale

The product calculation for A Y gives

    E A_T^2/2 = E integral Y dA - E(Y_T A_T)
              <= E A_T + 2 E(A_T O_*).

It is justified first with A stopped at bounded levels. At such
stops, N=Y-Y0+A has an L2 maximal bound from the L2 envelope of Y
and the bound on A, so the stochastic integral in the product rule
has zero expectation after the usual localization. Optional sampling
of Y gives the same uniform O(alpha) expectation bound on stopped A.
The quadratic inequality and ||O_*||_2<=C alpha yield
E A_T^2<=C alpha; Fatou removes the stop. Continuity of A means no
additional jump-product term is missing.

The process U+e_I A equals its initial value plus e_I N, and is a
true L2 martingale. Its jumps are exactly Delta U. The clipped
deficit has expectation O(alpha), and its square is bounded by
itself; adding the L2 overshoot and E A_T^2 therefore gives the
terminal near-bit L2 error O(alpha). Since I is initially measurable,
the martingale bracket is bounded by that terminal error. This
pays the full actual field jump energy and allows a continuous
martingale part in the corrected field, exactly as stated.

SMT's Tanaka calculation remains valid for the possibly singular
continuous increasing clock A: it uses Stieltjes integration, not
a physical-time density. The actual jump convexity compensators
are continuous, as are continuous local times and A. Hence the
claimed continuous predictable clipping source is paid on this
same law.

## TCA6. EBD pays the additional terminal source

DJC/EBD's readout score and risk estimates depend on the actual
prior, the sharp field modulus and the fixed stable bounds; they
do not require the old prior or the old coefficient. The marked
readout martingale under Q consequently has the stated exponential
moment at scale sqrt(alpha) and L2 size O(alpha^(-1/2)).

Pairing it with the corrected martingale produces the nonnegative
absolute jump cross, because their jumps use sign(Delta U) and
the same Delta U. The continuous martingale part has zero cross
with this purely discontinuous readout transform.

The additional source cannot be treated as a bounded rare event,
and TSC does not do so. For W=|F_T-I|+A_T, its first and second
moments are both O(alpha). Normalizing by d=E W and using
(W log W)_+<=W^2 gives the displayed O(alpha log(e/alpha)) entropy.
The exponential entropy pairing then costs O(sqrt(alpha)log(e/alpha)).
The remaining overshoot costs only O(sqrt(alpha)) by Cauchy--Schwarz.
Finally |Delta F|<=|Delta U| proves exactly the asserted clipped
cross estimate. Every term uses the new law's posterior and source.

## TCA7. The strengthened premise and its precise limit

The full absolute-curvature integral makes each even paired
operator on this one field absolutely defined at almost every
actual occupation point. Multiplying by any bounded even row
difference proves the O(alpha) scalar-action comparison in TSC6.

This is not equality, or closeness in total variation, of the
forward generators on arbitrary tests. It gives no field-defect
estimate along a different scalar law. The note expressly retains
that unpaid transfer, and the audit finds no hidden substitution
of a new scalar compensator for the constructed actual one.
The resulting actual sharp family has a stronger paid curvature
premise; excluding such families or proving the required scalar
comparison remains a substantive new obligation.
