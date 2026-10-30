# Independent audit: finite-energy variations on all jump marks

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `geometry_full_mark_entropy_variations.md`, frozen Git blob
`f5d966a39e2d809928ad79313ae4b131972dcac1`.
The mathematical reconstruction below first audited predecessor
`a2f5ee5305a8290e0bd8f814356f793001481b3f`; the current source only
clarifies the separate signed-margin SMS refinement.
Status: **NO GAP FOUND in FME1--14 and the stated non-scalarization scope.**

## FMEA1. Positive full-mark likelihood and moments

Let r=1+epsilon f/q lie in [1/2,3/2]. The compensated log integrand
has square bounded by C epsilon^2 f^2/q^2, and its drift remainder is
bounded by the same order. Multiplication by q and the deterministic
pathwise energy bound make both terms well-defined on all marks. The
logarithm is finite almost surely, so its exponential is strictly positive.

For a>1 or a<0, the exact power factorization is

    Z^a=Ecal(integral(r^a-1)(N-q nu dt))
          exp(integral[r^a-1-a(r-1)]q nu dt).

Taylor's theorem bounds the second exponent by
C_a epsilon^2 K_2/l. The first factor is a positive local martingale,
so its expectation is at most one. On finite annuli the same estimate
proves that the likelihood is a true martingale. Uniform a>1 moments
and convergence of the compensated logarithms give E Z_T=1 in the
full-mark limit; Fatou supplies the negative-power bounds. The
martingale property implies E[Z_T|F_0]=1, so initial tagged laws are
preserved. No inverse-Novikov premise is being assumed.

Jump Girsanov changes the compensator to q+epsilon f. The small-mark
truncation correction is absolutely integrable by Cauchy--Schwarz:
integral |w f| over |w|<=1 is controlled by the finite stable second
moment and the f square energy. Evenness makes it zero. There is no
continuous velocity covariance, and X'=V is retained pathwise.

The reverse Lp formula E_Q Z^(-p)=E_P Z^(1-p) is correct. Forward
entropy equals E_Q integral q(r log r-r+1), and reverse entropy equals
E_P integral q(-log r+r-1); both are bounded by the same deterministic
quadratic budget. Thus both equivalence and uniform two-sided entropy
are proved, rather than inferred from finite forward entropy alone.

## FMEA2. Bounded-source perturbations and common-label passage

BSP supplies the uniform centered increment bound and full square
energy for f=D_w phi_g, independently of the source's derivatives.
The predictable composition uses X continuous and V_-; the increment
is even. Tag-dependent deterministic sources cause no change. For a
bounded Borel source, its convolution potential has a Borel phase-
continuous version, sufficient for this likelihood construction even
without invoking a classical generator identity.

Uniform Lp bounds transfer to physical-path projections by conditional
Jensen. If P_alpha converges to P_0 and Q_alpha to Q_0, Holder's
inequality for bounded nonnegative continuous path functions passes
to the limits. Density of continuous functions in L^(p') of a finite
Polish-space measure identifies an Lp Radon--Nikodym density. Applying
the reverse inequality gives equivalence, not just one-sided absolute
continuity. Hence the common Borel occupation-label event transfers
from P_0 to Q_0 even though it need not be a closed path event.

For a prelimit classifier loss in [0,1], Holder gives its Q error at
most A_p times the P error to power 1-1/p. The same deterministic
classifiers therefore remain usable. This does not give sharp
O(alpha) receiver or enriched costs; those are different expectations,
and the source explicitly retains BCL's obstruction.

## FMEA3. Scalar-target uniqueness and own-annulus approximation

For the canonical deterministic row m+epsilon D phi_g, the scalar
Levy law tilted by the full likelihood gives an actual solution. Any
other actual solution can be tilted inversely to the unique scalar
kinetic law with the same initial tag and phase distribution. Both
inverse and forward likelihoods are the same canonical limits of
annular jump formulas. Tilting the unique scalar law back therefore
recovers the same physical path law. Auxiliary randomness uniqueness
is neither required nor asserted. The argument only needs the Borel
predictable row and deterministic square-energy bound, not spatial
Lipschitz coefficients.

For a full perturbation and its OWN annular truncation from the same
reference, log-likelihood subtraction cancels every term on the
annulus. Under the full changed law the remaining entropy integrand
is q[(1+epsilon f/q)log(1+epsilon f/q)-epsilon f/q] on the complement.
It is bounded by C epsilon^2 f^2/l. BSP's square tails then give
C_T epsilon^2(delta^sigma+R^(-sigma)), in both directions. Pinsker
yields the claimed total variation bound with exponents sigma/2.
This applies also when the retained reference row depends on history,
since all likelihoods are defined on that same augmented path space.

It does not replace a baseline row by the scalar row on an annulus.
That different comparison leaves the order-zero coefficient q_ref-m,
so no square-tail gain is implied for it.

## FMEA4. Differentiability and the exact residual response

The smooth test identity gives

    F_g=M_g+B_g,
    B_g=(1/2)integral(q-m)D_w phi_g nu dt.

The first-increment square bound supplies E M_g^2<=C_T. Since F_g is
uniformly bounded, E B_g^2<=C_T follows. This controls only the signed
integrated drift, not its absolute jump integrand.

For completeness, an explicit L2 derivative proof avoids a random-
bracket Gronwall issue. Put H=integral(f/q)(N-q nu dt), so its
predictable bracket is bounded by K_2/l. FME3 and E Z=1 give

    E|Z_epsilon-1|^2=E Z_epsilon^2-1=O(epsilon^2).

Doob's inequality gives the same order for the expected squared
supremum. The stochastic-exponential identity then gives

    Z_epsilon-1-epsilon H
       =epsilon integral(Z_(epsilon,-)-1)dH,

whose squared L2 norm is at most

    epsilon^2 (K_2/l) E sup|Z_epsilon-1|^2=O(epsilon^4).

Thus the claimed L2 derivative follows under the stated integrated
pathwise bound, without needing a deterministic pointwise bracket rate.

Cross-isometry and evenness yield

    E[M_g H]=(1/2)E integral f^2 nu dt,

because averaging Delta_w phi against its reflected version replaces
it by f/2 when paired with the even f. All these integrals are justified
by the first- and second-increment square bounds. Therefore

    d E_(Q_epsilon)F_g/d epsilon at zero
       =(1/2)E integral f^2+E[B_g H].

The final covariance has no sign and its available Cauchy bound is
order square-root of the Gram energy, not the energy itself. At the
scalar reference B_g vanishes, and the exact changed-row test identity
gives FME14 with its correct one-half factor. The scalar Gram can
still degenerate along BSP's bounded-source examples.

## Scope

FME provides genuine full-mark changes with uniform two-sided
integrability, a common limiting bit, weak uniqueness of the scalar
perturbed targets, and uniform approximation by their own truncations.
It does not establish scalar closure of the baseline, remove the
absolute small-mark replacement debt, or discard the signed residual
law-response covariance. The original target remains unresolved.

## FMEA5. Reconciliation with the signed-margin refinement

The updated source now says precisely that likelihood integrability
ALONE does not transfer the sharp O(alpha) cost. SMS separately uses
the TRC baseline's actual pathwise signed margin and re-proves first
and second moments under each small-perturbation law. This distinction
is correct: it changes no FME calculation and does not contradict BCL.
The current FME scope text is audited at the updated hash above.
